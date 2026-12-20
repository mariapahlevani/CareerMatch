from analyzer.analyzer import analyze_resume
from analyzer.skill_extractor import extract_skills


def test_skill_extraction():
    skills = extract_skills("I use Python, SQL, Pandas and scikit-learn.")
    assert "python" in skills
    assert "sql" in skills
    assert "pandas" in skills
    assert "scikit-learn" in skills


def test_analysis_returns_expected_fields():
    result = analyze_resume(
        "Python developer with SQL and Pandas experience.",
        "We need Python, SQL, Pandas and machine learning skills."
    )
    assert 0 <= result["match_score"] <= 100
    assert "python" in result["matched_skills"]
    assert "machine learning" in result["missing_skills"]
