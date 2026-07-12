from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(content):

    pdf_file = "generated_resume.pdf"

    doc = SimpleDocTemplate(pdf_file)

    styles = getSampleStyleSheet()

    story = []

    for line in content.split("\n"):

        story.append(
            Paragraph(line, styles["Normal"])
        )

    doc.build(story)

    return pdf_file