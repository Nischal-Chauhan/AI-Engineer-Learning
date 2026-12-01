
from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)


NAVY = colors.HexColor("#172B4D")
BLUE = colors.HexColor("#2864E8")
LIGHT_BLUE = colors.HexColor("#EEF4FF")
LIGHT_GREY = colors.HexColor("#F5F7FB")
GREY = colors.HexColor("#718096")
GREEN = colors.HexColor("#16834A")
RED = colors.HexColor("#D94848")


def generate_pdf_report(resume_filename, analysis, job_description=""):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=20 * mm,
        leftMargin=20 * mm,
        topMargin=20 * mm,
        bottomMargin=20 * mm,
        title="AI Resume Analysis Report",
        author="AI Resume Reviewer"
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=23,
        textColor=NAVY,
        alignment=TA_CENTER,
        spaceAfter=8
    )

    subtitle_style = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=GREY,
        alignment=TA_CENTER,
        spaceAfter=20
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=13,
        textColor=NAVY,
        spaceBefore=14,
        spaceAfter=8
    )

    body_style = ParagraphStyle(
        "ReportBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=14,
        textColor=NAVY,
        spaceAfter=5
    )

    small_style = ParagraphStyle(
        "SmallText",
        parent=styles["Normal"],
        fontSize=9,
        textColor=GREY,
        leading=13
    )

    story = []

    # Header
    story.append(Paragraph("AI RESUME REVIEWER", title_style))
    story.append(
        Paragraph(
            "Professional Resume Analysis Report",
            subtitle_style
        )
    )

    story.append(
        HRFlowable(
            width="100%",
            thickness=1,
            color=BLUE,
            spaceAfter=15
        )
    )

    # Resume information
    story.append(Paragraph("REPORT INFORMATION", heading_style))

    safe_filename = escape(str(resume_filename))

    info_data = [
        [
            Paragraph("<b>Resume File</b>", body_style),
            Paragraph(safe_filename, body_style)
        ],
        [
            Paragraph("<b>Job Title</b>", body_style),
            Paragraph(
                escape(str(analysis.get("job_title") or "Not specified")),
                body_style
            )
        ]
    ]

    info_table = Table(
        info_data,
        colWidths=[45 * mm, 115 * mm]
    )

    info_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_GREY),
            ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#E7ECF4")),
            ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E7ECF4")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 9),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 9),
        ])
    )

    story.append(info_table)
    story.append(Spacer(1, 15))

    # Match score
    score = analysis.get("match_score", 0)

    score_data = [[
        Paragraph(
            f"<b>{score}/100</b>",
            ParagraphStyle(
                "Score",
                parent=styles["Normal"],
                fontSize=25,
                textColor=BLUE,
                alignment=TA_CENTER
            )
        ),
        Paragraph(
            "<b>Resume Match Score</b><br/>"
            "Compatibility with the target job description",
            body_style
        )
    ]]

    score_table = Table(
        score_data,
        colWidths=[45 * mm, 115 * mm]
    )

    score_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), LIGHT_BLUE),
            ("BOX", (0, 0), (-1, -1), 0.8, BLUE),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 12),
            ("RIGHTPADDING", (0, 0), (-1, -1), 12),
            ("TOPPADDING", (0, 0), (-1, -1), 12),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 12),
        ])
    )

    story.append(score_table)

    # Helper to display result sections
    def add_section(title, items, bullet_color=BLUE):

        story.append(Paragraph(title, heading_style))

        if isinstance(items, str):
            items = [items]

        if not items:
            story.append(
                Paragraph("No information available.", small_style)
            )
            return

        for item in items:

            safe_item = escape(str(item))

            bullet = Paragraph(
                f'<font color="{bullet_color.hexval()}">●</font> '
                f'{safe_item}',
                body_style
            )

            story.append(bullet)

    # Analysis sections
    add_section(
        "MATCHED SKILLS",
        analysis.get("matched_skills", []),
        GREEN
    )

    add_section(
        "MISSING SKILLS",
        analysis.get("missing_skills", []),
        RED
    )

    add_section(
        "STRENGTHS",
        analysis.get("strengths", []),
        GREEN
    )

    add_section(
        "WEAKNESSES",
        analysis.get("weaknesses", []),
        RED
    )

    add_section(
        "RECOMMENDATIONS",
        analysis.get("recommendations", []),
        BLUE
    )

    # Footer
    story.append(Spacer(1, 20))

    story.append(
        HRFlowable(
            width="100%",
            thickness=0.5,
            color=colors.HexColor("#D5DDEB")
        )
    )

    story.append(Spacer(1, 8))

    story.append(
        Paragraph(
            "Generated by AI Resume Reviewer | "
            "Powered by Python, Streamlit and Gemini AI",
            ParagraphStyle(
                "Footer",
                parent=styles["Normal"],
                fontSize=8,
                textColor=GREY,
                alignment=TA_CENTER
            )
        )
    )

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()
