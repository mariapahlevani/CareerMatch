# CareerMatch

CareerMatch is a small, locally run web application that compares a PDF resume with a job description.

It demonstrates:
- PDF text extraction with PyMuPDF
- Text normalization and TF-IDF vectorization
- Cosine similarity with scikit-learn
- Rule-based skill extraction using a transparent vocabulary
- A weighted compatibility heuristic
- A responsive HTML/CSS/JavaScript dashboard backed by Flask

## Important limitations

- The score is an experimental matching indicator, **not** a probability of being hired.
- The skill vocabulary is intentionally small and rule-based. It can miss skills and context.
- TF-IDF measures lexical similarity; it does not understand meaning like a modern language model.
- Scanned/image-only PDFs are not supported because this version does not include OCR.
- The app does not save uploaded resumes. The PDF is read in memory for the request.
- Google Fonts are loaded from the internet; the app's core functionality does not depend on them.

## Requirements

- Python 3.10 or newer
- Windows, macOS, or Linux

## Run on Windows (PowerShell)

```powershell
cd CareerMatch
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

If PowerShell blocks activation, run this once in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

Then open http://127.0.0.1:5000

## Run on macOS / Linux

```bash
cd CareerMatch
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000

## How the score works

1. **Text similarity:** The resume and job description are cleaned, vectorized with TF-IDF (unigrams and bigrams), then compared with cosine similarity.
2. **Skill coverage:** The app checks which skills from its built-in vocabulary appear in the job description and resume.
3. **Overall score:** `0.60 × text similarity + 0.40 × skill coverage`.

If no supported skills are found in the job description, skill coverage is zero. Interpret all scores carefully.

## Project structure

```text
CareerMatch/
├── app.py
├── analyzer/
│   ├── analyzer.py
│   ├── pdf_reader.py
│   ├── similarity.py
│   └── skill_extractor.py
├── templates/index.html
├── static/css/style.css
├── static/js/main.js
├── tests/
├── examples/
├── requirements.txt
└── README.md
```

## Suggested manual test

1. Run the server.
2. Upload a text-based PDF resume.
3. Paste a job description with at least 40 characters.
4. Click **Analyze compatibility**.
5. Review the score, detected skills, and recommendations.

You can use `examples/sample_job_description.txt` as a sample job description. For the resume input, use your own test PDF or create a short PDF containing sample skills.

## Future improvements

- Expand the skill taxonomy and support aliases by domain.
- Add unit tests and integration tests.
- Add OCR for scanned resumes.
- Add semantic embeddings to capture related concepts and paraphrases.
- Add optional local history with explicit user consent.
- Add downloadable reports and explainable skill evidence.

## Privacy and security note

This is a local demo intended for development. Do not expose the Flask development server to the public internet. Before production use, add authentication, CSRF protection, stronger file-content validation, rate limiting, secure deployment configuration, and a privacy policy.
