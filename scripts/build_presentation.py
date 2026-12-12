from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Image, PageBreak, Table, TableStyle, KeepTogether
from reportlab.lib.units import mm

ROOT = Path(".")
IMG = ROOT / "evidence" / "screenshots"
PPT = ROOT / "AUTO-003-LeadFlow-Presentation.pptx"
PDF = ROOT / "AUTO-003-LeadFlow-Presentation.pdf"

# Student submission content: plain language, actual scope and limitations.
slides = [
("Lead Qualification Draft Prototype", [
"ASSESSMENT AUTO-003 | INDIVIDUAL ASSIGNMENT",
"Prepared by: Joseph Ombati",
"Date: 12 December 2026",
""
]),
("1. Aim of the assignment", [
"The task was to prepare a draft workflow that qualifies incoming leads using clear business rules and places selected leads in a review queue.",
"The prototype is a standalone simulation. It uses sample records and a mock connector. It does not connect to a real company CRM, email account or external service.",
""
]),
("2. Workflow used", [
"1. Trigger: a user enters a lead or loads one of the sample events.",
"2. Validation: required fields, email format, budget, employee count and purchase intent are checked.",
"3. Transformation: text is trimmed, email is converted to lowercase and numeric fields are converted to numbers.",
"4. Decision: the scoring rules are applied and the lead is assigned to a category.",
"5. Review: a person can approve or reject leads that require a decision.",
"6. Output: the result and actions are added to the execution log."
]),
("3. Validation and invalid records", [
"The workflow checks that the lead has the required information before scoring it.",
"An invalid email, missing required value or invalid numeric value prevents normal qualification.",
"Invalid records are kept out of the review queue and recorded with the reason for rejection. This makes it possible to see why a record did not continue."
]),
("4. Lead scoring rules", [
"Available score: 100 points.",
"Budget of USD 5,000 or more: 30 points.",
"High purchase intent: 30 points.",
"Business email address and company name: 20 points.",
"At least 10 employees: 20 points.",
"Scores from 70 to 100 are Qualified; 40 to 69 are Needs review; 0 to 39 are Not qualified."
]),
("5. Review queue and approval", [
"Leads that reach the review stage are shown in a queue with their score and qualification details.",
"The reviewer can approve or reject a lead. The selected decision is recorded in the local execution log.",
"Approval in this prototype does not send an email, create a CRM record or contact a lead. It only changes the local demonstration status."
]),
("6. Error handling and repeated events", [
"The connector is simulated. A failed attempt can be retried, with a maximum of three attempts.",
"If all attempts fail, the workflow records the failure and leaves the event available for a later retry.",
"Event IDs are used to identify repeated events. Completed event IDs are not processed again; the duplicate is recorded in the log."
]),
("7. Screenshots: application and review queue", [
"The screenshots below show the main application view and the queue used for human review.",
""
]),
("8. Screenshots: rules and execution log", [
"These screenshots show the qualification rules and the local record of workflow events.",
""
]),
("9. Result and limitations", [
"The prototype demonstrates the requested workflow: trigger, validation, transformation, decision, human review and logged output.",
"It uses synthetic data, browser local storage and a mock connector. The information is local to the browser and is not shared between users.",
"This is an assignment prototype, not a production lead-management system. A real deployment would need secure storage, user authentication, access controls and real integration testing."
])
]

# PowerPoint: simple classroom presentation style, not a marketing pitch.
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]
NAVY = RGBColor(31, 48, 71)
GREY = RGBColor(75, 85, 99)
LIGHT = RGBColor(235, 239, 244)
BLUE = RGBColor(48, 91, 145)

def add_text(slide, text, x, y, w, h, size=20, bold=False, color=NAVY):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_left = Inches(0.04)
    tf.margin_right = Inches(0.04)
    tf.margin_top = Inches(0.03)
    tf.margin_bottom = Inches(0.03)
    p = tf.paragraphs[0]
    p.text = text
    p.font.name = "Arial"
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color
    p.space_after = Pt(10)
    return box

for idx, (heading, body) in enumerate(slides, start=1):
    slide = prs.slides.add_slide(blank)
    bg = slide.background.fill
    bg.solid()
    bg.fore_color.rgb = RGBColor(255, 255, 255)
    if idx == 1:
        add_text(slide, heading, 0.9, 1.65, 11.5, 0.9, 30, True)
        y = 3.0
        for line in body:
            if line:
                add_text(slide, line, 1.0, y, 10.8, 0.42, 17, line.startswith("ASSESSMENT"))
                y += 0.55
    else:
        add_text(slide, heading, 0.75, 0.45, 11.8, 0.55, 25, True)
        y = 1.35
        for line in body:
            if line:
                add_text(slide, line, 0.95, y, 11.4, 0.75 if len(line) > 115 else 0.48,
                         16, False, GREY)
                y += 0.82 if len(line) > 115 else 0.58
        if idx in (8, 9):
            names = ["overview.png", "review-queue.png"] if idx == 8 else ["business-rules.png", "execution-logs.png"]
            for name, x in zip(names, [0.95, 6.95]):
                p = IMG / name
                if p.exists():
                    slide.shapes.add_picture(str(p), Inches(x), Inches(2.35), width=Inches(5.35))
        # Page number and restrained footer
        add_text(slide, f"AUTO-003 | Joseph Ombati | {idx}", 0.78, 7.12, 11.5, 0.18, 9, False, GREY)

prs.core_properties.title = "Lead Qualification Draft Prototype - AUTO-003"
prs.core_properties.author = "Joseph Ombati"
prs.core_properties.subject = "Individual assignment submission"
prs.save(PPT)

# Matching PDF version, with the same written content and actual screenshots.
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", parent=styles["Title"], fontName="Helvetica-Bold",
                          fontSize=24, leading=30, alignment=TA_CENTER, textColor=colors.HexColor("#1f3047")))
styles.add(ParagraphStyle(name="SectionHead", parent=styles["Heading1"], fontName="Helvetica-Bold",
                          fontSize=17, leading=22, textColor=colors.HexColor("#1f3047"), spaceAfter=8))
styles.add(ParagraphStyle(name="BodyText2", parent=styles["BodyText"], fontName="Helvetica",
                          fontSize=10.5, leading=15, textColor=colors.HexColor("#4b5563"), spaceAfter=8))
doc = SimpleDocTemplate(str(PDF), pagesize=landscape(A4), rightMargin=18*mm, leftMargin=18*mm,
                        topMargin=16*mm, bottomMargin=16*mm)
story = []
for idx, (heading, body) in enumerate(slides, start=1):
    if idx == 1:
        story += [Spacer(1, 35*mm), Paragraph(heading, styles["CoverTitle"]), Spacer(1, 12*mm)]
        for line in body:
            if line:
                story.append(Paragraph(line, ParagraphStyle("coverline", parent=styles["BodyText2"], alignment=TA_CENTER)))
        story.append(PageBreak())
        continue
    story.append(Paragraph(heading, styles["SectionHead"]))
    for line in body:
        if line:
            story.append(Paragraph(line.replace("&", "&amp;"), styles["BodyText2"]))
    if idx in (8, 9):
        cells = []
        names = ["overview.png", "review-queue.png"] if idx == 8 else ["business-rules.png", "execution-logs.png"]
        for name in names:
            p = IMG / name
            if p.exists():
                im = Image(str(p), width=125*mm, height=67*mm)
                cells.append(im)
        if cells:
            rows = [cells[:2]]
            t = Table(rows, colWidths=[128*mm, 128*mm], rowHeights=[70*mm])
            t.setStyle(TableStyle([("VALIGN",(0,0),(-1,-1),"MIDDLE"),("ALIGN",(0,0),(-1,-1),"CENTER"),
                                   ("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4)]))
            story.append(Spacer(1, 3*mm))
            story.append(t)
    if idx < len(slides):
        story.append(PageBreak())
doc.build(story)
print(f"Created {PPT} ({PPT.stat().st_size:,} bytes) and {PDF} ({PDF.stat().st_size:,} bytes)")

# Rebuild trigger: final screenshot layout and matching PDF pages.
