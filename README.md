CareerMatch 🎯

Resume and Job Description Matching Web Application

CareerMatch is a web application built with Python and Flask that analyzes a resume against a job description.

It helps users evaluate how closely their resume matches a job opportunity by identifying relevant skills, missing qualifications, and areas for improvement.

✨ Features

PDF Resume Upload: Upload a resume in PDF format.

Job Description Analysis: Analyze a resume against a specific job description.

Match Score: Calculate an estimated compatibility score.

Skills Analysis: Identify matched, missing, and additional skills.

Personalized Recommendations: Get suggestions to improve your resume.

Privacy-focused: Uploaded resumes are processed in memory and are not permanently stored by the application.

🛠️ Technologies

Technology

Purpose

Python

Backend development

Flask

Web framework and API

PyMuPDF

PDF text extraction

Scikit-learn

TF-IDF and cosine similarity

HTML

Frontend structure

CSS

Styling and responsive design

JavaScript

Frontend interactions

⚙️ How It Works

The user uploads a PDF resume.

The application extracts text from the PDF.

The user enters a job description.

TF-IDF and cosine similarity measure textual similarity.

A rule-based skill extractor identifies relevant technical skills.

A weighted score is calculated and improvement recommendations are generated.

Matching Score

The final score combines two components:

Text similarity: 60%

Skill coverage: 40%

The score is a heuristic estimate and does not represent the probability of getting hired.

📁 Project Structure

CareerMatch/
│
├── analyzer/
│   ├── analyzer.py
│   ├── pdf_reader.py
│   ├── similarity.py
│   └── skill_extractor.py
│
├── static/
│   ├── css/
│   └── js/
│
├── templates/
│   └── index.html
│
├── tests/
├── examples/
├── uploads/
├── database/
│
├── app.py
├── requirements.txt
├── README.md
└── .gitignore

🚀 Installation and Setup

1. Clone the repository

git clone https://github.com/mariapahlevani/CareerMatch.git
cd CareerMatch

2. Create a virtual environment

python -m venv venv

3. Activate the environment

On Windows:

.\venv\Scripts\Activate.ps1

4. Install dependencies

pip install -r requirements.txt

5. Run the application

python app.py

Open your browser and visit:

http://127.0.0.1:5000

🔮 Future Improvements

Support for additional resume formats.

More advanced skill extraction using NLP.

Improved resume-job matching algorithms.

More detailed resume improvement suggestions.

Support for comparing resumes against multiple job descriptions.

⚠️ Disclaimer

CareerMatch is an educational portfolio project. Its matching score is based on text similarity and predefined skill extraction rules. It should not be considered a definitive evaluation of a candidate's qualifications or hiring probability.