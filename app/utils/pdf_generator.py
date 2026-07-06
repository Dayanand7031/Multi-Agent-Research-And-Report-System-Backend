from pathlib import Path

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)


def create_pdf(
    report: str,
    report_id: str
):
    """
    Generate a PDF for a research report.

    Returns:
        str: Path to the generated PDF.
    """

    # Create directory if it doesn't exist
    output_dir = Path("generated_reports")
    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    pdf_path = output_dir / f"{report_id}.pdf"

    doc = SimpleDocTemplate(
        str(pdf_path)
    )

    styles = getSampleStyleSheet()

    story = []

    for line in report.split("\n"):

        if line.strip():

            story.append(
                Paragraph(
                    line,
                    styles["Normal"]
                )
            )

            story.append(
                Spacer(1, 12)
            )

    doc.build(story)

    return str(pdf_path)