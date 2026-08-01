import streamlit as st

from resume_parser import extract_text_from_pdf, extract_text_from_docx
from preprocessing import preprocess_text
from skill_match import extract_skills, compare_skills
from score_calculator import calculate_score
from candidate_details import extract_name, extract_email, extract_phone
from report_generator import generate_report
from ai_suggestions import generate_suggestions

# -------------------- Page Configuration --------------------

st.set_page_config(
    page_title="AI Resume Screening Agent",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Screening Agent")
st.write("Upload your resume and compare it with a job description.")

# -------------------- Upload Resume --------------------

uploaded_file = st.file_uploader(
    "Upload Resume (PDF or DOCX)",
    type=["pdf", "docx"]
)

# -------------------- Job Description --------------------

job_description = st.text_area(
    "Enter Job Description"
)

# -------------------- Analyze --------------------

if st.button("Analyze Resume"):

    if uploaded_file is not None and job_description.strip() != "":

        # Read Resume

        if uploaded_file.name.endswith(".pdf"):
            resume_text = extract_text_from_pdf(uploaded_file)
        else:
            resume_text = extract_text_from_docx(uploaded_file)

        st.success("✅ Resume uploaded successfully!")

        # ---------------- Candidate Details ----------------

        name = extract_name(resume_text)
        email = extract_email(resume_text)
        phone = extract_phone(resume_text)

        st.subheader("👤 Candidate Details")

        st.write("**Name:**", name)
        st.write("**Email:**", email)
        st.write("**Phone:**", phone)

        # ---------------- Resume Text ----------------

        st.subheader("📄 Extracted Resume Text")
        st.write(resume_text)

        # ---------------- Clean Text ----------------

        clean_text = preprocess_text(resume_text)

        st.subheader("🧹 Cleaned Resume Text")
        st.write(clean_text)

        # ---------------- Skill Extraction ----------------

        resume_skills = extract_skills(clean_text)

        st.subheader("💻 Skills Found in Resume")
        st.write(resume_skills)

        # ---------------- Skill Matching ----------------

        matched, missing = compare_skills(
            resume_skills,
            job_description
        )

        st.subheader("✅ Matched Skills")
        st.write(matched)

        st.subheader("❌ Missing Skills")
        st.write(missing)

        # ---------------- Score ----------------

        score = calculate_score(
            matched,
            missing
        )

        st.subheader("🎯 Resume Match Score")

        st.progress(score / 100)

        st.write(f"## {score}%")

        # ---------------- Recommendation ----------------

        st.subheader("📋 Recommendation")

        if score >= 80:
            st.success("Excellent Match! Candidate is highly recommended.")

        elif score >= 60:
            st.info("Good Match. Candidate can be considered.")

        else:
            st.warning("Low Match. Candidate needs improvement.")

        # ---------------- Shortlisting ----------------

        if score >= 70:
            st.success("🎉 Candidate Shortlisted")
        else:
            st.error("❌ Candidate Not Shortlisted")

        # ---------------- AI Suggestions ----------------

        st.subheader("🤖 AI Resume Suggestions")

        suggestions = generate_suggestions(
            missing,
            score
        )

        for suggestion in suggestions:
            st.write("✅", suggestion)

        # ---------------- PDF Report ----------------

        st.subheader("📄 Resume Analysis Report")

        if st.button("Generate PDF Report"):

            generate_report(
                name,
                email,
                phone,
                matched,
                missing,
                score
            )

            st.success("✅ PDF Report Generated Successfully!")

            with open("Resume_Analysis_Report.pdf", "rb") as pdf_file:

                st.download_button(
                    label="⬇ Download PDF Report",
                    data=pdf_file,
                    file_name="Resume_Analysis_Report.pdf",
                    mime="application/pdf"
                )

    else:
        st.error("⚠ Please upload a resume and enter the job description.")