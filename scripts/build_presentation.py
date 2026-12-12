from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_THEME_COLOR
from pathlib import Path

OUT = Path("AUTO-003-LeadFlow-Presentation.pptx")
IMG = Path("evidence/screenshots")
NAVY = RGBColor(16, 26, 44)
NAVY2 = RGBColor(29, 43, 68)
BLUE = RGBColor(83, 109, 254)
INK = RGBColor(26, 38, 58)
MUTED = RGBColor(105, 119, 143)
PALE = RGBColor(244, 247, 251)
WHITE = RGBColor(255, 255, 255)
GREEN = RGBColor(21, 155, 114)
AMBER = RGBColor(200, 135, 38)
RED = RGBColor(220, 89, 100)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank = prs.slide_layouts[6]

def rect(slide, x, y, w, h, fill, radius=False, line=None):
    shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                                   Inches(x), Inches(y), Inches(w), Inches(h))
    shape.fill.solid(); shape.fill.fore_color.rgb = fill
    shape.line.fill.background() if line is None else None
    if line:
        shape.line.color.rgb = line
    if radius:
        shape.adjustments[0] = 0.12
    return shape

def txt(slide, text, x, y, w, h, size=16, color=INK, bold=False, font="Aptos",
        align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, margin=0.03):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = Inches(margin); tf.margin_right = Inches(margin)
    tf.margin_top = Inches(margin); tf.margin_bottom = Inches(margin)
    tf.vertical_anchor = valign
    p = tf.paragraphs[0]; p.alignment = align
    run = p.add_run(); run.text = text
    run.font.name = font; run.font.size = Pt(size); run.font.bold = bold; run.font.color.rgb = color
    return box

def rich_lines(slide, lines, x, y, w, h, size=14, color=INK, spacing=8):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame; tf.clear(); tf.word_wrap = True
    tf.margin_left = Inches(0.08); tf.margin_right = Inches(0.08)
    tf.margin_top = Inches(0.06); tf.margin_bottom = Inches(0.04)
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = line; p.font.name = "Aptos"; p.font.size = Pt(size); p.font.color.rgb = color
        p.space_after = Pt(spacing)
    return box

def header(slide, kicker, title, subtitle=None, dark=False):
    fg = WHITE if dark else INK
    sub = RGBColor(191, 202, 221) if dark else MUTED
    txt(slide, kicker.upper(), 0.72, 0.42, 11.9, 0.28, 10, BLUE, True)
    txt(slide, title, 0.72, 0.82, 11.9, 0.55, 27, fg, True)
    if subtitle:
        txt(slide, subtitle, 0.74, 1.43, 11.7, 0.42, 12, sub)

def footer(slide, n, dark=False):
    c = RGBColor(174, 187, 207) if dark else RGBColor(145, 156, 174)
    txt(slide, "LEADFLOW  /  AUTO-003", 0.72, 7.14, 5.5, 0.18, 8, c, True)
    txt(slide, f"{n:02d}", 12.0, 7.12, 0.55, 0.2, 8, c, True, align=PP_ALIGN.RIGHT)

def card(slide, x, y, w, h, title, body, accent=BLUE):
    rect(slide, x, y, w, h, WHITE, True)
    rect(slide, x, y, 0.07, h, accent)
    txt(slide, title, x+0.22, y+0.2, w-0.4, 0.35, 15, INK, True)
    txt(slide, body, x+0.22, y+0.66, w-0.42, h-0.82, 11, MUTED)

def add_img(slide, name, x, y, w, h):
    p = IMG / name
    if not p.exists():
        raise FileNotFoundError(p)
    pic = slide.shapes.add_picture(str(p), Inches(x), Inches(y), width=Inches(w), height=Inches(h))
    # Screenshot is already 16:10; use contained picture, preserving actual captured proportions.
    return pic

# 1 — Cover
s = prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,NAVY)
rect(s,0.72,0.82,0.12,5.55,BLUE)
txt(s,"LEADFLOW",1.15,0.9,4.2,0.45,18,WHITE,True)
txt(s,"Lead qualification,\nmade explainable.",1.12,1.78,8.0,1.7,34,WHITE,True)
txt(s,"A transparent lead-scoring workflow with a human review gate and an auditable event trail.",1.16,3.75,7.2,0.75,17,RGBColor(195,205,222))
rect(s,9.15,1.62,3.2,3.2,NAVY2,True)
txt(s,"7 / 7",9.42,2.08,2.65,0.8,36,WHITE,True,align=PP_ALIGN.CENTER)
txt(s,"acceptance checks\npassed in browser test run",9.4,3.0,2.7,0.75,12,RGBColor(201,212,230),False,align=PP_ALIGN.CENTER)
txt(s,"AUTO-003  •  Individual assignment  •  12 December 2026",1.16,6.35,9.2,0.35,11,RGBColor(177,190,211))
footer(s,1,True)

# 2 — Executive summary
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,PALE); header(s,"01 / Project summary","A small workflow with clear controls","A standalone simulation for a fictional client. No CRM, email or external system is connected.")
card(s,0.72,2.18,3.82,2.05,"Consistent qualification","Each lead is scored using visible, deterministic rules. The same input always produces the same score.",BLUE)
card(s,4.75,2.18,3.82,2.05,"Human decision gate","Qualified and review-band leads wait in a queue. A reviewer must approve or reject.",GREEN)
card(s,8.78,2.18,3.82,2.05,"Auditable outputs","Events, decisions, validation failures and reviewer actions are written to a local execution log.",AMBER)
rect(s,0.72,4.72,11.88,1.25,WHITE,True)
txt(s,"DELIVERY SCOPE",0.98,4.96,2.0,0.25,10,BLUE,True)
txt(s,"Responsive browser prototype  •  Synthetic sample leads  •  CSV / JSON exports  •  Local browser persistence",0.98,5.32,11.1,0.36,13,INK,True)
footer(s,2)

# 3 — Workflow map
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,WHITE); header(s,"02 / Workflow design","Six explicit stages, with safe exception paths","Trigger → validation → transformation → decision → human review → logged output.")
steps=[
 ("01","TRIGGER","Manual lead form or seeded synthetic event"),
 ("02","VALIDATE","Required fields, email, budget, employee count and intent"),
 ("03","NORMALIZE","Trim strings, lowercase email, coerce numeric fields"),
 ("04","SCORE","Apply four published rules and route by score band"),
 ("05","REVIEW","Human approve / reject for qualified and review leads"),
 ("06","LOG","Append event outcome, rule evidence and reviewer action")
]
for i,(n,t,b) in enumerate(steps):
    x=0.72+(i%3)*4.03; y=2.15+(i//3)*1.62
    rect(s,x,y,3.72,1.25,PALE,True)
    rect(s,x+0.16,y+0.2,0.48,0.48,BLUE,True)
    txt(s,n,x+0.17,y+0.28,0.46,0.2,10,WHITE,True,align=PP_ALIGN.CENTER)
    txt(s,t,x+0.78,y+0.17,2.65,0.25,12,INK,True)
    txt(s,b,x+0.78,y+0.5,2.7,0.56,10,MUTED)
rect(s,0.72,5.65,5.75,0.78,RGBColor(255,245,231),True)
txt(s,"INVALID INPUT  →  QUARANTINE + REJECTION LOG",0.95,5.88,5.2,0.25,11,AMBER,True)
rect(s,6.78,5.65,5.82,0.78,RGBColor(255,239,240),True)
txt(s,"MOCK CONNECTOR FAILURE  →  MAX 3 ATTEMPTS + LOG",7.0,5.88,5.35,0.25,11,RED,True)
footer(s,3)

# 4 — Scoring policy
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,PALE); header(s,"03 / Decision policy","A transparent 100-point score","The score is additive, explainable and capped at 100. Free email domains do not receive business-email points.")
rect(s,0.72,2.1,7.15,3.95,WHITE,True)
rules=[("Budget ≥ USD 5,000","+30"),("High purchase intent","+30"),("Business email + company","+20"),("10 or more employees","+20")]
for i,(a,b) in enumerate(rules):
    y=2.48+i*0.76
    txt(s,a,1.05,y,5.1,0.32,14,INK,True)
    txt(s,b,6.45,y,0.95,0.32,14,BLUE,True,align=PP_ALIGN.RIGHT)
    if i<3: rect(s,1.02,y+0.49,6.2,0.012,PALE)
rect(s,8.18,2.1,4.42,3.95,NAVY,True)
txt(s,"ROUTING BANDS",8.5,2.42,3.7,0.32,12,RGBColor(190,204,229),True)
for i,(band,score,col) in enumerate([("Qualified","70–100",GREEN),("Needs review","40–69",AMBER),("Not qualified","0–39",RED)]):
    y=3.05+i*0.83
    txt(s,band,8.5,y,2.5,0.3,14,WHITE,True)
    txt(s,score,11.0,y,1.15,0.3,14,col,True,align=PP_ALIGN.RIGHT)
txt(s,"Example: $9,000 budget + High intent + business email + 12 employees = 100 points.",1.02,6.35,11.1,0.35,11,MUTED)
footer(s,4)

# 5 — Product overview + review queue
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,WHITE); header(s,"04 / Product walkthrough","The dashboard makes the pipeline visible","Screens captured from the browser-rendered prototype using synthetic sample data.")
add_img(s,"overview.png",0.72,2.08,7.0,4.38)
add_img(s,"review-queue.png",7.98,2.08,4.62,4.38)
txt(s,"OVERVIEW",0.78,6.58,3.0,0.22,9,BLUE,True)
txt(s,"REVIEW QUEUE",8.03,6.58,3.0,0.22,9,BLUE,True)
footer(s,5)

# 6 — Rules + test evidence
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,PALE); header(s,"05 / Quality assurance","Rules and tests are inspectable","The Test Lab executes the actual workflow functions against isolated test state, then restores the sample workspace.")
add_img(s,"business-rules.png",0.72,2.08,6.0,3.75)
add_img(s,"test-lab-7-of-7.png",6.98,2.08,5.62,3.75)
rect(s,0.72,6.08,11.88,0.62,WHITE,True)
txt(s,"BROWSER ACCEPTANCE RESULT",0.95,6.27,3.1,0.2,9,BLUE,True)
txt(s,"7 / 7 passed",9.8,6.22,2.3,0.28,14,GREEN,True,align=PP_ALIGN.RIGHT)
footer(s,6)

# 7 — Failure and recovery
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,WHITE); header(s,"06 / Reliability","Failures are visible, bounded and recoverable","The mock connector never calls a real external service.")
card(s,0.72,2.12,3.78,1.82,"Invalid payload","Reject safely, preserve the validation reasons in quarantine, and write a REJECTED log.",RED)
card(s,4.77,2.12,3.78,1.82,"Connector failure","Stop after three attempts. Write CONNECTOR_FAILED with the attempt count.",AMBER)
card(s,8.82,2.12,3.78,1.82,"Recovery","The failed event is not marked complete; retrying the same event ID can succeed.",GREEN)
rect(s,0.72,4.55,11.88,1.38,PALE,True)
txt(s,"IDEMPOTENCY",0.98,4.82,1.8,0.25,10,BLUE,True)
txt(s,"A successfully processed or rejected event ID is recorded. Repeated completed IDs are ignored and logged as DUPLICATE.",0.98,5.2,10.9,0.48,13,INK)
footer(s,7)

# 8 — Safety and limitations
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,PALE); header(s,"07 / Safety boundaries","Human approval is a gate — not a hidden outbound action","The assignment asks for a simulated environment, so the prototype deliberately avoids real integrations.")
items=[
 ("No external actions","Approving or rejecting only changes local review state and writes an audit log."),
 ("Synthetic data only","The included sample contacts and companies are fictional demonstration records."),
 ("Local persistence","Browser localStorage is single-browser and single-user; it is not a shared database."),
 ("Prototype boundary","Not a production CRM, multi-tenant SaaS platform or secure customer-data store.")
]
for i,(t,b) in enumerate(items):
    x=0.72+(i%2)*6.05; y=2.18+(i//2)*1.72
    rect(s,x,y,5.72,1.38,WHITE,True)
    txt(s,"✓",x+0.22,y+0.22,0.35,0.35,18,GREEN,True)
    txt(s,t,x+0.72,y+0.2,4.6,0.28,14,INK,True)
    txt(s,b,x+0.72,y+0.62,4.65,0.55,11,MUTED)
footer(s,8)

# 9 — Handover
s=prs.slides.add_slide(blank); rect(s,0,0,13.333,7.5,NAVY); header(s,"08 / Handover","Ready to inspect, run and review","The repository contains the standalone implementation, documentation and repeatable acceptance checks.",True)
rect(s,0.72,2.15,11.88,2.65,NAVY2,True)
txt(s,"LIVE DEMO",1.0,2.47,2.0,0.25,10,BLUE,True)
txt(s,"https://leadflow-auto003-app.vercel.app",1.0,2.83,10.7,0.38,17,WHITE,True)
txt(s,"SOURCE REPOSITORY",1.0,3.58,2.7,0.25,10,BLUE,True)
txt(s,"https://github.com/Josephy1714/leadflow-auto003",1.0,3.93,10.7,0.38,15,WHITE,True)
txt(s,"LOCAL RUN",0.82,5.35,1.7,0.25,10,BLUE,True)
txt(s,"Clone the repository and open index.html in a modern browser. No build step, API key or backend is required.",0.82,5.72,11.5,0.55,13,RGBColor(210,220,237))
txt(s,"Exports: lead records as CSV • execution logs and quarantine as JSON",0.82,6.45,11.5,0.28,11,RGBColor(177,190,211))
footer(s,9,True)

prs.core_properties.title = "LeadFlow — AUTO-003 Lead Qualification"
prs.core_properties.subject = "Standalone lead qualification automation prototype"
prs.core_properties.author = "AUTO-003 Assessment"
prs.core_properties.keywords = "Lead qualification, workflow automation, human review, audit log"
prs.save(OUT)
print(f"Created {OUT} ({OUT.stat().st_size:,} bytes)")
