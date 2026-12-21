import json
import re
from pathlib import Path

TAXONOMY_PATH = Path(__file__).resolve().parents[3] / "data" / "taxonomy.json"

def load_taxonomy():
    with open(TAXONOMY_PATH) as f:
        return json.load(f)

def extract_skills(text: str) -> dict:
    if not text:
        return {
            "canonical_skills": [],
            "matched_aliases": []
        }
    taxonomy = load_taxonomy()
    found = {}
    matched = []
    pairs = []
    for canonical, aliases in taxonomy.items():
        for alias in aliases:
            pairs.append((canonical, alias))
    pairs.sort(key=lambda x: len(x[1]), reverse=True)
    for canonical, alias in pairs:
        pattern = (
            r"(?<![A-Za-z0-9_+#.])"
            + re.escape(alias.lower())
            + r"(?![A-Za-z0-9_+#.])"
        )
        if re.search(pattern, text.lower()):
            found[canonical] = True
            matched.append(alias)
    return {
        "canonical_skills": sorted(found.keys()),
        "matched_aliases": sorted(set(matched))
    }
