import re
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def clean_text(text: str) -> str:
    """Normalize whitespace and remove noisy punctuation while retaining tech symbols."""
    text = text.lower()
    text = re.sub(r"[\r\n\t]+", " ", text)
    text = re.sub(r"[^a-z0-9+#.\-/ ]", " ", text)
    return re.sub(r"\s+", " ", text).strip()


def calculate_similarity(resume_text: str, job_text: str) -> float:
    """Return cosine similarity (0-100) between the two text documents."""
    documents = [clean_text(resume_text), clean_text(job_text)]
    if not all(documents):
        return 0.0

    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    try:
        matrix = vectorizer.fit_transform(documents)
        score = cosine_similarity(matrix[0:1], matrix[1:2])[0][0]
        return round(float(score) * 100, 1)
    except ValueError:
        return 0.0
