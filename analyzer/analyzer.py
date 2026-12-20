from analyzer.skill_extractor import extract_skills
from analyzer.similarity import calculate_similarity


def analyze_resume(resume_text: str, job_description: str) -> dict:
    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    matched = sorted(set(resume_skills) & set(job_skills))
    missing = sorted(set(job_skills) - set(resume_skills))
    additional = sorted(set(resume_skills) - set(job_skills))

    text_similarity = calculate_similarity(resume_text, job_description)

    if job_skills:
        skill_coverage = round((len(matched) / len(job_skills)) * 100, 1)
    else:
        skill_coverage = 0.0

    # A transparent heuristic, not a probability of getting hired.
    match_score = round((0.60 * text_similarity) + (0.40 * skill_coverage), 1)

    recommendations = []
    if missing:
        recommendations.append(
            "If you genuinely have experience with " + ", ".join(missing[:5]) +
            ", make that experience easier to find in your resume."
        )
    if text_similarity < 35:
        recommendations.append(
            "Tailor your experience and project descriptions to the responsibilities in the job description."
        )
    if not resume_skills:
        recommendations.append(
            "Add a clearly labeled Skills section using specific tools and technologies you have actually used."
        )
    if not recommendations:
        recommendations.append(
            "Your listed skills cover the detected requirements. Add measurable project outcomes to provide stronger evidence."
        )

    return {
        "match_score": match_score,
        "text_similarity": text_similarity,
        "skill_coverage": skill_coverage,
        "matched_skills": matched,
        "missing_skills": missing,
        "additional_skills": additional,
        "resume_skill_count": len(resume_skills),
        "job_skill_count": len(job_skills),
        "recommendations": recommendations,
        "disclaimer": "This is an experimental text-and-skill matching estimate, not a hiring probability or an assessment of your overall qualifications."
    }
