from src.matcher.taxonomy.normalizer import extract_skills

def test_python_alias():
    r = extract_skills("I know Python3 and py")
    assert "python" in r["canonical_skills"]

def test_nodejs():
    r = extract_skills("NodeJS, Vue 3, C++")
    assert "nodejs" in r["canonical_skills"]

def test_sklearn():
    r = extract_skills("sklearn is great")
    assert "scikit-learn" in r["canonical_skills"]

def test_cpp():
    r = extract_skills("I know C++ and cpp")
    assert "cpp" in r["canonical_skills"]

def test_csharp():
    r = extract_skills("I know C# and .NET")
    assert "csharp" in r["canonical_skills"]
    assert "dotnet" in r["canonical_skills"]

def test_go_not_google():
    r = extract_skills("Google Sheets & good leadership")
    assert "go" not in r["canonical_skills"]

def test_go_real():
    r = extract_skills("I know Go programming")
    assert "go" in r["canonical_skills"]

def test_r_not_react():
    r = extract_skills("I know React")
    assert "r" not in r["canonical_skills"]

def test_r_real():
    r = extract_skills("I know R language")
    assert "r" in r["canonical_skills"]

def test_c_not_cpp():
    r = extract_skills("I know C++")
    assert "c" not in r["canonical_skills"]

def test_duplicates():
    r = extract_skills("Python, python, PYTHON")
    assert r["canonical_skills"].count("python") == 1

def test_empty():
    r = extract_skills("")
    assert r["canonical_skills"] == []

def test_sorted():
    r = extract_skills("Go, Python, Java")
    assert r["canonical_skills"] == sorted(r["canonical_skills"])

def test_dotnet():
    r = extract_skills("Worked on .NET")
    assert "dotnet" in r["canonical_skills"]

def test_case_insensitive():
    r = extract_skills("PYTHON and DJANGO")
    assert "python" in r["canonical_skills"]
    assert "django" in r["canonical_skills"]

def test_punctuation():
    r = extract_skills("Skills: Python, C++, Node.js.")
    assert "python" in r["canonical_skills"]
    assert "cpp" in r["canonical_skills"]
    assert "nodejs" in r["canonical_skills"]
