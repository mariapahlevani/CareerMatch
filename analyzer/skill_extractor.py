import re

# A small, transparent vocabulary for the first version.
# Add or edit skills here as the project grows.
SKILL_ALIASES = {
    "python": ["python"],
    "sql": ["sql", "structured query language"],
    "machine learning": ["machine learning", "ml"],
    "deep learning": ["deep learning"],
    "scikit-learn": ["scikit-learn", "sklearn"],
    "pandas": ["pandas"],
    "numpy": ["numpy"],
    "data analysis": ["data analysis", "data analytics"],
    "data visualization": ["data visualization", "data viz"],
    "flask": ["flask"],
    "django": ["django"],
    "fastapi": ["fastapi"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript", "js"],
    "react": ["react", "react.js"],
    "git": ["git", "github"],
    "docker": ["docker"],
    "linux": ["linux"],
    "nlp": ["natural language processing", "nlp"],
    "tensorflow": ["tensorflow"],
    "pytorch": ["pytorch"],
    "excel": ["excel", "microsoft excel"],
    "statistics": ["statistics", "statistical analysis"],
    "postgresql": ["postgresql", "postgres"],
    "mysql": ["mysql"],
    "api development": ["api development", "rest api", "restful api"],
    "data structures": ["data structures"],
    "algorithms": ["algorithms", "algorithm design"],
}


def _contains_term(text: str, term: str) -> bool:
    """Match a phrase without accidentally matching it inside another word."""
    pattern = r"(?<![a-z0-9+#.])" + re.escape(term.lower()) + r"(?![a-z0-9+#.])"
    return re.search(pattern, text.lower()) is not None


def extract_skills(text: str) -> list[str]:
    found = []
    for skill, aliases in SKILL_ALIASES.items():
        if any(_contains_term(text, alias) for alias in aliases):
            found.append(skill)
    return sorted(found)
