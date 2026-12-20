# CareerMatch 🎯

**Resume and Job Description Matching Web Application**

CareerMatch is a web application built with Python and Flask that analyzes a resume against a job description.

It helps users evaluate how closely their resume matches a job opportunity by identifying relevant skills, missing qualifications, and areas for improvement.

## ✨ Features

- **PDF Resume Upload:** Upload a resume in PDF format.
- **Job Description Analysis:** Analyze a resume against a specific job description.
- **Match Score:** Calculate an estimated compatibility score.
- **Skills Analysis:** Identify matched, missing, and additional skills.
- **Personalized Recommendations:** Get suggestions to improve your resume.
- **Privacy-focused:** Uploaded resumes are processed in memory and are not permanently stored by the application.

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Flask | Web framework and API |
| PyMuPDF | PDF text extraction |
| Scikit-learn | TF-IDF and cosine similarity |
| HTML | Frontend structure |
| CSS | Styling and responsive design |
| JavaScript | Frontend interactions |

## ⚙️ How It Works

1. The user uploads a PDF resume.
2. The application extracts text from the PDF.
3. The user enters a job description.
4. TF-IDF and cosine similarity measure textual similarity.
5. A rule-based skill extractor identifies relevant technical skills.
6. A weighted score is calculated and improvement recommendations are generated.

### Matching Score

The final score combines two components:

- Text similarity: 60%
- Skill coverage: 40%

The score is a heuristic estimate and does not represent the probability of getting hired.

## 📁 Project Structure

```text
CareerMatch/
│
├── analyzer/
│   ├── analyzer.py
│   ├──