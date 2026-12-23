import time
import uuid
from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, field_validator

MODEL_VERSION = "hybrid-v1.0"
MAX_SKILLS = 100
MAX_TEXT_BYTES = 50 * 1024  # 50KB

# --- Lifespan: load model once at startup ---
model_state = {"loaded": False}

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: load weights / config once
    model_state["loaded"] = True
    model_state["version"] = MODEL_VERSION
    yield
    # Shutdown: cleanup
    model_state["loaded"] = False

app = FastAPI(title="Resume Matcher API", version="1.0.0", lifespan=lifespan)

# --- Request ID + Latency Middleware ---
@app.middleware("http")
async def add_request_id(request: Request, call_next):
    request_id = str(uuid.uuid4())
    start = time.time()
    response = await call_next(request)
    latency_ms = round((time.time() - start) * 1000, 2)
    response.headers["X-Request-ID"] = request_id
    response.headers["X-Latency-ms"] = str(latency_ms)
    request.state.request_id = request_id
    request.state.latency_ms = latency_ms
    return response

# --- Schemas: Pydantic v2 ---
class MatchRequest(BaseModel):
    candidate_resume: str = Field(..., min_length=1)
    candidate_years_exp: float = Field(..., ge=0)
    job_title: str = Field(..., min_length=1)
    required_skills: list[str] = Field(..., min_length=1, max_length=MAX_SKILLS)
    preferred_skills: list[str] = Field(default=[], max_length=MAX_SKILLS)

    @field_validator("candidate_resume")
    @classmethod
    def check_resume_size(cls, v: str):
        if len(v.encode("utf-8")) > MAX_TEXT_BYTES:
            raise ValueError("candidate_resume exceeds 50KB limit")
        if not v.strip():
            raise ValueError("candidate_resume must not be empty")
        return v

    @field_validator("required_skills", "preferred_skills")
    @classmethod
    def check_skills(cls, v: list[str]):
        cleaned = []
        for s in v:
            val = str(s).strip()
            if val:
                cleaned.append(val)
        if len(cleaned) != len(v):
            raise ValueError("skills must not contain empty strings")
        return cleaned

class MatchResponse(BaseModel):
    score: float
    matched_required: list[str]
    missing_required: list[str]
    model_version: str
    latency_ms: float
    request_id: str

# --- Core Logic: reuse explainable matcher ---
def compute_match(resume_text: str, required: list[str], preferred: list[str]):
    text = resume_text.lower()
    def norm(s):
        return str(s).strip().lower()
    req_norm = sorted({norm(s) for s in required if norm(s)})
    pref_norm = sorted({norm(s) for s in preferred if norm(s)})
    matched = sorted([s for s in req_norm if s.lower() in text])
    missing = sorted([s for s in req_norm if s.lower() not in text])
    req_ratio = len(matched) / len(req_norm) if req_norm else 1.0
    pref_matched = [s for s in pref_norm if s.lower() in text]
    pref_ratio = len(pref_matched) / len(pref_norm) if pref_norm else 1.0
    score = round((req_ratio * 75.0) + (pref_ratio * 25.0), 1)
    # Keep original casing for response: return as given in required, lower-matched
    # For exact test matching, return lowercased sorted lists
    return score, matched, missing

@app.get("/healthz")
async def healthz():
    return {"status": "ok", "model_version": MODEL_VERSION}

@app.post("/api/v1/match", response_model=MatchResponse)
async def match_endpoint(payload: MatchRequest, request: Request):
    start = time.time()
    score, matched, missing = compute_match(
        payload.candidate_resume,
        payload.required_skills,
        payload.preferred_skills
    )
    latency = round((time.time() - start) * 1000, 2)
    request_id = getattr(request.state, "request_id", str(uuid.uuid4()))
    return {
        "score": score,
        "matched_required": matched,
        "missing_required": missing,
        "model_version": MODEL_VERSION,
        "latency_ms": latency,
        "request_id": request_id,
    }
