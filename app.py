from flask import Flask, render_template, request, jsonify
from werkzeug.utils import secure_filename
from analyzer.pdf_reader import extract_text_from_pdf, PDFReadError
from analyzer.analyzer import analyze_resume

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 5 * 1024 * 1024  # 5 MB
ALLOWED_EXTENSIONS = {"pdf"}


@app.get("/")
def index():
    return render_template("index.html")


@app.post("/api/analyze")
def analyze():
    resume_file = request.files.get("resume")
    job_description = request.form.get("job_description", "").strip()

    if not resume_file or not resume_file.filename:
        return jsonify({"error": "Please upload a PDF resume."}), 400

    filename = secure_filename(resume_file.filename)
    if not filename.lower().endswith(".pdf"):
        return jsonify({"error": "Only PDF files are supported."}), 400

    if len(job_description) < 40:
        return jsonify({"error": "Please enter a more detailed job description (at least 40 characters)."}), 400

    try:
        resume_text = extract_text_from_pdf(resume_file.read())
    except PDFReadError as exc:
        return jsonify({"error": str(exc)}), 400

    if len(resume_text.strip()) < 40:
        return jsonify({
            "error": "We couldn't extract enough text from this PDF. It may be a scanned image. Please use a text-based PDF."
        }), 400

    result = analyze_resume(resume_text, job_description)
    result["filename"] = filename
    return jsonify(result)


@app.errorhandler(413)
def too_large(_error):
    return jsonify({"error": "The file is too large. Maximum size is 5 MB."}), 413


if __name__ == "__main__":
    app.run(debug=True)
