from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.lib import colors
from datetime import datetime

# Use current date/time and login
current_date = datetime.strptime("2025-08-27 11:25:25", "%Y-%m-%d %H:%M:%S")
current_user = "clayniklas7725"
file_path = f"Intel_Report_{current_date.strftime('%b%d_%Y')}.pdf"

def add_watermark(canvas, doc):
    canvas.saveState()
    canvas.setFont('Helvetica-Bold', 40)
    canvas.setFillGray(0.85, 0.5)
    canvas.rotate(45)
    canvas.drawCentredString(300, 100, "UNCLASSIFIED // FOUO")
    canvas.restoreState()
    canvas.setFont("Helvetica-Bold", 9)
    canvas.setFillColor(colors.black)
    canvas.drawCentredString(A4[0] / 2.0, 20, "UNCLASSIFIED // FOUO")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CenterTitle", fontSize=24, leading=28, alignment=TA_CENTER, spaceAfter=20))
styles.add(ParagraphStyle(name="SubTitle", fontSize=14, leading=18, alignment=TA_CENTER, spaceAfter=10))
styles.add(ParagraphStyle(name="BodyTextCustom", fontSize=11, leading=14, alignment=TA_JUSTIFY))

doc = SimpleDocTemplate(file_path, pagesize=A4)
story = []

# Cover page with updated author
story.append(Spacer(1, 150))
story.append(Paragraph("Intelligence Report", styles["CenterTitle"]))
story.append(Paragraph("Balanced OSINT-Forward Summary", styles["SubTitle"]))
story.append(Paragraph(current_date.strftime("%b %d, %Y %H:%M:%S UTC"), styles["SubTitle"]))
story.append(Paragraph("Timezone: UTC", styles["SubTitle"]))
story.append(Spacer(1, 200))
story.append(Paragraph(f"<b>Prepared by:</b> {current_user}", styles["SubTitle"]))
story.append(Paragraph("<i>For situational awareness and strategic context</i>", styles["SubTitle"]))
story.append(Spacer(1, 100))
story.append(Paragraph("<b>UNCLASSIFIED // FOR OFFICIAL USE ONLY</b>", styles["SubTitle"]))
story.append(PageBreak())

sections = {
    "Executive Summary": """This report synthesizes mainstream, unorthodox left/right perspectives, and open-source intelligence (OSINT).
    The "Rule of Five" framework identifies five major signals shaping today's global security environment.""",

    "The Rule of Five (Top Signals)": """1. Gaza City Escalation – Israel intensifies operations while ceasefire talks flicker; famine narrative reframes global perception.<br/>
    2. Ukraine Front – ISW notes Russia applying pressure across axes; Ukraine absorbs but struggles under attrition.<br/>
    3. Taiwan Strait – PLA sorties normalize incursions, a creeping coercion strategy.<br/>
    4. Red Sea Threat – Houthi maritime strikes show non-state actors disrupting global trade.<br/>
    5. Cyber Pulse – Telecom ransomware hits infrastructure; corporations now frontline in national security.""",

    "Mainstream Reporting": """<b>Reuters:</b> Israel weighs 60-day ceasefire; "victory" definition remains elusive.<br/>
    <b>Al Jazeera:</b> Gaza framed as humanitarian catastrophe.<br/>
    <b>Guardian:</b> US seeks influence without troop entanglement, a contradiction with limits.""",

    "OSINT Core": """<b>ISW:</b> Battlefield maps chart resilience but reveal human attrition.<br/>
    <b>Bellingcat:</b> Open-source methods democratize intelligence and challenge state monopolies.""",

    "Unorthodox Perspectives (Left)": """<b>Jacobin:</b> Gaza framed as indictment of Western liberalism's double standards.<br/>
    <i>Editorial Note:</i> Highlights ideological fractures within the global left.""",

    "Unorthodox Perspectives (Right)": """<b>National Review:</b> Warns Israeli takeover could drain military/moral capital.<br/>
    <b>NY Post:</b> Urges decisive action, portraying hesitation as weakness.<br/>
    <i>Editorial Note:</i> Right split mirrors Israel's internal strategic debate.""",

    "Regional Watch": """<b>Indo-Pacific:</b> PLA sorties are psychological warfare — normalizing violation of Taiwan's ADIZ.""",

    "Cyber / InfoSec": """Industrial ransomware targeting telecoms highlights the private sector as a strategic choke point. Damage is measured in downtime, not destruction.""",

    "Economy & Energy": """Oil prices continue to track geopolitical instability. Energy markets remain a global fulcrum.""",

    "The Number Five Lens — Editorial Closer": """1. Attrition as destiny — endurance defines conflicts more than breakthroughs.<br/>
    2. Negotiations as theater — ceasefires are often performance, not promise.<br/>
    3. Maritime insecurity — chokepoints dictate stability more than capitals.<br/>
    4. Normalization of pressure — gray-zone tactics shift norms without headlines.<br/>
    5. Private sector as frontline — corporations now share burden of state security."""
}

if __name__ == "__main__":
    for title, text in sections.items():
        story.append(Paragraph(title, styles["Heading2"]))
        story.append(Paragraph(text, styles["BodyTextCustom"]))
        story.append(Spacer(1, 12))

    doc.build(story, onLaterPages=add_watermark, onFirstPage=add_watermark)
    print(f"PDF generated: {file_path}")
