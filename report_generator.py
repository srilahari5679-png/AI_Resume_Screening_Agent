from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph

def generate_report(name, email, phone, matched, missing, score):

    doc = SimpleDocTemplate("Resume_Analysis_Report.pdf")

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Resume Screening Report</b>", styles["Title"]))
    story.append(Paragraph(f"<b>Name:</b> {name}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Email:</b> {email}", styles["BodyText"]))
    story.append(Paragraph(f"<b>Phone:</b> {phone}", styles["BodyText"]))

    story.append(Paragraph("<br/><b>Matched Skills:</b>", styles["Heading2"]))
    story.append(Paragraph(", ".join(matched), styles["BodyText"]))

    story.append(Paragraph("<br/><b>Missing Skills:</b>", styles["Heading2"]))
    story.append(Paragraph(", ".join(missing), styles["BodyText"]))

    story.append(Paragraph(f"<br/><b>Resume Match Score:</b> {score}%", styles["Heading2"]))

    if score >= 70:
        result = "Candidate Shortlisted"
    else:
        result = "Candidate Not Shortlisted"

    story.append(Paragraph(f"<b>Status:</b> {result}", styles["Heading2"]))

    doc.build(story)