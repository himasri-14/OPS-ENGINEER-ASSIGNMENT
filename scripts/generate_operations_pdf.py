from pathlib import Path

from reportlab.lib.colors import HexColor, white
from reportlab.lib.pagesizes import A3, landscape
from reportlab.pdfbase.pdfmetrics import stringWidth
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit


OUT = Path(__file__).resolve().parents[1] / "output" / "pdf" / "quickmove-operations-map.pdf"
PAGE_W, PAGE_H = landscape(A3)

INK = HexColor("#172029")
PAPER = HexColor("#F7F5F0")
CARD = HexColor("#FFFDF9")
LINE = HexColor("#D9DDDA")
MUTED = HexColor("#62706D")
CORAL = HexColor("#EF765D")
GOLD = HexColor("#D7A83B")
AQUA = HexColor("#2D9C9C")
VIOLET = HexColor("#7B6AB7")
LIME = HexColor("#7B9E5B")
COLORS = [CORAL, GOLD, AQUA, VIOLET, LIME]

WORKFLOWS = [
    {
        "number": "01", "phase": "DISCOVER", "title": "Apartment search", "accent": CORAL,
        "outcome": "A suitable, available home the customer can actually move into.",
        "steps": [
            ("Capture the real brief", "WhatsApp preferences become a comparable brief: budget, commute, household, furnishing, pets, accessibility and deal-breakers."),
            ("Source and compare inventory", "Partners confirm availability, restrictions, media, exact location and total cost; stale and duplicate options are removed."),
            ("Share a considered shortlist", "An email shortlist is compared and approved before viewings, negotiation or a reservation request."),
            ("Secure the home", "Coordinate viewing, offer, documents, deposit, lease, possession date and building move-in rules."),
            ("Hand over a move-ready address", "Confirm keys, condition evidence, meter details and access contacts for downstream work."),
        ],
        "stakeholders": "Customer | Relocation ops | Property partner | Landlord / building",
        "channels": "WhatsApp -> Google Sheets -> Email",
        "dependencies": "Customer profile, budget, deal-breakers, move-in window, landlord approval",
        "handoff": "Confirmed address unlocks utility setup and makes the moving plan real.",
        "risk": "Stale availability, unclear total cost, or a verbal hold treated as a confirmed home.",
        "opportunity": "Structured preference capture plus a live inventory and approval trail.",
    },
    {
        "number": "02", "phase": "COMMIT", "title": "Packers and movers", "accent": GOLD,
        "outcome": "Belongings arrive safely, on time, and within an approved scope and price.",
        "steps": [
            ("Scope the move", "Collect inventory, packing, special items, access constraints, insurance, storage and desired pickup / delivery windows through WhatsApp."),
            ("Test feasibility", "Check vehicle access, loading rules, elevators, permits, stairs, possession and building contacts before final quotes."),
            ("Compare vendors fairly", "Availability, service scope, insurance, exclusions, taxes, surcharges and cancellation terms are normalised in Sheets."),
            ("Approve and book", "Customer choice, deposit, crew, vehicle, time window, scope and escalation contact are confirmed by email."),
            ("Execute and close", "Pickup evidence, delivery, actual charges, damage / delay claims and completion are tracked to closure."),
        ],
        "stakeholders": "Customer | Relocation ops | Moving vendor | Building / security",
        "channels": "WhatsApp -> Google Sheets -> Email",
        "dependencies": "Move date, inventory / volume, destination access, elevator and parking rules",
        "handoff": "Possession, building access and utility readiness constrain pickup and delivery.",
        "risk": "A non-comparable quote hides charges, or building access makes a confirmed move impossible.",
        "opportunity": "Quote normalisation plus deadline-based confirmation and exception checks.",
    },
    {
        "number": "03", "phase": "MOVE", "title": "Utility setup", "accent": AQUA,
        "outcome": "Essential services work at the confirmed address with the right account holder.",
        "steps": [
            ("Identify the route", "Determine which utilities are required, who supplies the address and whether service is new, transferred or building-managed."),
            ("Collect prerequisites", "Gather only the necessary ID, tenancy proof, authorisation, meter / property details and consent by email."),
            ("Apply through the required channel", "Use a government or provider portal, website, email, phone, building office or in-person route as required."),
            ("Track the critical path", "Record application IDs, deposits, appointments, dependencies and promised activation date in Sheets."),
            ("Verify service and hand off", "Confirm service works, billing access is handed over safely and rejected or delayed requests have an owner."),
        ],
        "stakeholders": "Customer | Relocation ops | Provider | Landlord / building | Technician",
        "channels": "Email -> Google Sheets -> WhatsApp -> Portal / phone",
        "dependencies": "Confirmed address, tenancy proof, ID and consent, access appointment",
        "handoff": "Account creation and activation dates shape the customer’s move-day readiness.",
        "risk": "An application looks complete but is blocked by coverage, document mismatch or a missed technician visit.",
        "opportunity": "Requirements-by-route checklist plus a dependency-aware activation tracker.",
    },
    {
        "number": "04", "phase": "SETTLE", "title": "Address changes", "accent": VIOLET,
        "outcome": "Important records are updated accurately, with proof of completion and no unnecessary document exposure.",
        "steps": [
            ("Build the customer-specific inventory", "Identify priority records across ID, financial accounts, employer, insurance, subscriptions, vehicles and household members."),
            ("Set requirements and sequence", "Define accepted proof, authority, signatures, fees, deadlines and dependencies in a Sheets checklist."),
            ("Collect only what is needed", "Customer shares readable documents by email or WhatsApp; the case records consent and outstanding items."),
            ("Submit by the valid route", "Complete online, email, branch, mail, employer-led or phone processes and retain a confirmation reference."),
            ("Chase confirmation, not activity", "WhatsApp reminders continue until the change is verified, rejected with a next step, or customer-owned."),
        ],
        "stakeholders": "Customer | Relocation ops | Bank / agency / employer | Authorised co-holder",
        "channels": "Email -> Google Sheets -> WhatsApp -> Portal / branch",
        "dependencies": "Verified address, proof documents, authority / signatures, organisation route",
        "handoff": "A verified address and, in some cases, utility or tenancy evidence enable submissions.",
        "risk": "A request is mistaken for a completed change, or sensitive documents are over-collected and untracked.",
        "opportunity": "Prioritised requirements catalogue plus submission-to-confirmation state management.",
    },
    {
        "number": "05", "phase": "SETTLE", "title": "Post-move support", "accent": LIME,
        "outcome": "Residual issues are resolved with clear ownership, appropriate urgency and a useful learning loop.",
        "steps": [
            ("Capture the issue in context", "Receive the problem, evidence, location, affected service and desired outcome without losing relocation history."),
            ("Triage for urgency and ownership", "Separate safety, essential-service, housing access, damage, billing and orientation needs; assign an accountable owner."),
            ("Coordinate resolution", "Set a next update, resolution target and escalation path with the correct partner, provider or building contact."),
            ("Escalate with evidence", "Use formal email escalation or provider calls when a partner misses its commitment, supported by a clean case history."),
            ("Close and learn", "Confirm resolution with the customer and tag recurring partner or process failures for prevention."),
        ],
        "stakeholders": "Customer | Relocation ops | Partner / provider | Landlord / building | Local service",
        "channels": "WhatsApp -> Google Sheets -> Email -> Phone",
        "dependencies": "Case history, evidence, partner responsibility, SLA / urgency",
        "handoff": "Open issues feed partner quality and prevention back into the prior four workflows.",
        "risk": "Issues vanish in chat, lack a single owner, or receive the same response path regardless of urgency.",
        "opportunity": "Case triage plus owner, next-update and escalation discipline.",
    },
]


def text(c, value, x, y, font="Helvetica", size=10, color=INK, max_width=None, leading=None):
    c.setFillColor(color)
    c.setFont(font, size)
    if max_width:
        lines = simpleSplit(value, font, size, max_width)
        lead = leading or size * 1.35
        for index, line in enumerate(lines):
            c.drawString(x, y - index * lead, line)
        return y - len(lines) * lead
    c.drawString(x, y, value)
    return y - size * 1.35


def rounded(c, x, y, w, h, fill, radius=12, stroke=None):
    c.setFillColor(fill)
    c.setStrokeColor(stroke or fill)
    c.roundRect(x, y, w, h, radius, fill=1, stroke=bool(stroke))


def page_frame(c, page_number, label):
    c.setFillColor(PAPER)
    c.rect(0, 0, PAGE_W, PAGE_H, fill=1, stroke=0)
    c.setStrokeColor(LINE)
    c.line(42, 36, PAGE_W - 42, 36)
    text(c, "QUICKMOVE  /  OPERATIONS AS A SYSTEM", 44, 19, "Helvetica-Bold", 7, MUTED)
    text(c, label.upper(), PAGE_W - 250, 19, "Helvetica-Bold", 7, MUTED)
    text(c, str(page_number), PAGE_W - 52, 19, "Helvetica-Bold", 8, INK)


def draw_cover(c):
    page_frame(c, 1, "Static companion")
    c.setFillColor(HexColor("#EDEAE3"))
    c.circle(PAGE_W - 35, PAGE_H - 35, 180, fill=1, stroke=0)
    c.setFillColor(HexColor("#E88670"))
    c.circle(30, 38, 108, fill=1, stroke=0)
    text(c, "ONE RELOCATION  |  FIVE INTERLOCKING OPERATIONS", 74, PAGE_H - 102, "Helvetica-Bold", 10, MUTED)
    text(c, "Make the invisible", 72, PAGE_H - 178, "Times-Bold", 40, INK)
    text(c, "operation visible.", 72, PAGE_H - 225, "Times-Italic", 40, CORAL)
    text(c, "Static PDF companion to the interactive QuickMove Operations Map.", 76, PAGE_H - 271, "Helvetica", 14, MUTED)
    text(c, "A lean team coordinating 200+ relocations per month needs one clear view of the work,", 76, PAGE_H - 299, "Helvetica", 10.5, MUTED)
    text(c, "the handoffs, the dependency gates and the signals that deserve deeper investigation.", 76, PAGE_H - 315, "Helvetica", 10.5, MUTED)

    line_y = 160
    left, right = 110, PAGE_W - 110
    gap = (right - left) / 4
    c.setStrokeColor(HexColor("#BFC8C2"))
    c.setLineWidth(1.2)
    c.line(left, line_y, right, line_y)
    for index, workflow in enumerate(WORKFLOWS):
        x = left + index * gap
        c.setFillColor(workflow["accent"])
        c.circle(x, line_y, 26, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Times-Bold", 18)
        c.drawCentredString(x, line_y - 6, workflow["number"][-1])
        c.setFillColor(MUTED)
        c.setFont("Helvetica-Bold", 7)
        c.drawCentredString(x, line_y - 50, workflow["phase"])
        c.setFillColor(INK)
        c.setFont("Times-Bold", 15)
        c.drawCentredString(x, line_y - 68, workflow["title"])
    rounded(c, 74, 50, PAGE_W - 148, 28, CARD, 10, LINE)
    text(c, "READ THE PDF  |  Pages 2-6 show every workflow. Run the local interactive map for click-through exploration and a live signals toggle.", 91, 60, "Helvetica", 8.2, INK)
    c.showPage()


def draw_workflow_page(c, workflow, page_number):
    page_frame(c, page_number, workflow["title"])
    accent = workflow["accent"]
    text(c, workflow["number"] + "  /  " + workflow["phase"], 60, PAGE_H - 80, "Helvetica-Bold", 8, MUTED)
    c.setFillColor(accent)
    c.circle(84, PAGE_H - 137, 26, fill=1, stroke=0)
    c.setFillColor(white)
    c.setFont("Times-Bold", 19)
    c.drawCentredString(84, PAGE_H - 144, workflow["number"][-1])
    text(c, workflow["title"], 122, PAGE_H - 130, "Times-Bold", 33, INK)
    text(c, workflow["outcome"], 122, PAGE_H - 153, "Helvetica", 10.5, MUTED, max_width=610)

    # Workflow sequence
    x, y, w, h = 60, 130, 660, PAGE_H - 335
    rounded(c, x, y, w, h, CARD, 15, LINE)
    text(c, "WORKFLOW SEQUENCE", x + 24, y + h - 29, "Helvetica-Bold", 8, MUTED)
    step_y = y + h - 66
    for index, (label, detail) in enumerate(workflow["steps"]):
        marker_y = step_y - index * 80
        c.setFillColor(accent)
        c.circle(x + 36, marker_y + 6, 13, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 8)
        c.drawCentredString(x + 36, marker_y + 3, str(index + 1))
        if index < len(workflow["steps"]) - 1:
            c.setStrokeColor(LINE)
            c.line(x + 36, marker_y - 7, x + 36, marker_y - 53)
        text(c, label, x + 64, marker_y + 9, "Helvetica-Bold", 11, INK)
        text(c, detail, x + 64, marker_y - 8, "Helvetica", 9, MUTED, max_width=w - 95, leading=12)

    # Context
    side_x, side_w = 748, PAGE_W - 808
    blocks = [
        ("STAKEHOLDERS", workflow["stakeholders"], INK),
        ("CURRENT CHANNELS", workflow["channels"], accent),
        ("DEPENDENCY GATE", workflow["dependencies"], INK),
        ("DOWNSTREAM HANDOFF", workflow["handoff"], INK),
    ]
    cursor = PAGE_H - 204
    for label, value, color in blocks:
        lines = simpleSplit(value, "Helvetica", 9, side_w - 36)
        block_h = 42 + 12 * len(lines)
        rounded(c, side_x, cursor - block_h, side_w, block_h, CARD, 12, LINE)
        text(c, label, side_x + 18, cursor - 19, "Helvetica-Bold", 7.5, color if label == "CURRENT CHANNELS" else MUTED)
        text(c, value, side_x + 18, cursor - 35, "Helvetica", 9, INK, max_width=side_w - 36, leading=12)
        cursor -= block_h + 12

    # Signals band
    band_y, band_h = 70, 98
    rounded(c, 60, band_y, PAGE_W - 120, band_h, INK, 15)
    text(c, "SIGNALS TO INVESTIGATE", 84, band_y + band_h - 24, "Helvetica-Bold", 8, HexColor("#B7C3BC"))
    c.setFillColor(HexColor("#F39A87"))
    c.circle(90, band_y + 42, 11, fill=1, stroke=0)
    text(c, "!", 87.5, band_y + 38, "Helvetica-Bold", 10, INK)
    text(c, "HIDDEN FAILURE MODE", 110, band_y + 50, "Helvetica-Bold", 7.5, HexColor("#F0B8AC"))
    text(c, workflow["risk"], 110, band_y + 34, "Helvetica", 8.8, white, max_width=440, leading=11)
    c.setFillColor(HexColor("#7FD8C9"))
    c.circle(597, band_y + 42, 11, fill=1, stroke=0)
    text(c, "+", 594, band_y + 38, "Helvetica-Bold", 10, INK)
    text(c, "AUTOMATION OPPORTUNITY", 617, band_y + 50, "Helvetica-Bold", 7.5, HexColor("#A8E4DA"))
    text(c, workflow["opportunity"], 617, band_y + 34, "Helvetica", 8.8, white, max_width=420, leading=11)
    c.showPage()


def draw_control_layer(c):
    page_frame(c, 7, "Shared control layer")
    text(c, "THE SHARED CONTROL LAYER", 60, PAGE_H - 84, "Helvetica-Bold", 9, MUTED)
    text(c, "The work between", 60, PAGE_H - 138, "Times-Bold", 35, INK)
    text(c, "the workflows.", 60, PAGE_H - 180, "Times-Italic", 35, AQUA)
    text(c, "The five services are distinct. These cross-cutting controls prevent them from becoming five disconnected operations.", 62, PAGE_H - 210, "Helvetica", 11, MUTED)
    cards = [
        ("01", "One case state", "One accountable owner, current status, next action and customer decision across all channels."),
        ("02", "Dependency logic", "Show what must be true before the next service can safely proceed, and what can happen in parallel."),
        ("03", "Exception discipline", "Make delay, non-response, document gaps and partner risk visible before the customer has to chase."),
        ("04", "Local rules, reusable frame", "Allow different routes, providers and requirements without rebuilding the operating model for every market."),
    ]
    start_x, start_y, card_w, card_h, gap = 60, 252, 245, 190, 18
    for i, (number, title, body) in enumerate(cards):
        x = start_x + i * (card_w + gap)
        rounded(c, x, start_y, card_w, card_h, CARD, 14, LINE)
        text(c, number, x + 22, start_y + card_h - 30, "Helvetica-Bold", 9, MUTED)
        text(c, title, x + 22, start_y + card_h - 72, "Times-Bold", 18, INK, max_width=card_w - 44, leading=19)
        text(c, body, x + 22, start_y + 55, "Helvetica", 9.4, MUTED, max_width=card_w - 44, leading=13)
    rounded(c, 60, 92, PAGE_W - 120, 100, HexColor("#EBEEE8"), 14, LINE)
    text(c, "CURRENT OPERATING FABRIC", 84, 165, "Helvetica-Bold", 8, MUTED)
    lanes = [
        ("W", "WhatsApp", "Fast intake, partner coordination, reminders and customer updates"),
        ("S", "Google Sheets", "Case status, comparisons, dependencies, ownership and deadlines"),
        ("@", "Email", "Formal approvals, document collection, booking confirmations and escalation"),
    ]
    x_positions = [86, 405, 732]
    for (glyph, name, body), x in zip(lanes, x_positions):
        c.setFillColor(INK)
        c.roundRect(x, 116, 28, 28, 7, fill=1, stroke=0)
        c.setFillColor(white)
        c.setFont("Helvetica-Bold", 10)
        c.drawCentredString(x + 14, 125, glyph)
        text(c, name, x + 40, 136, "Helvetica-Bold", 10, INK)
        text(c, body, x + 40, 120, "Helvetica", 8.5, MUTED, max_width=220, leading=10)
    c.showPage()


def build_pdf():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    c = Canvas(str(OUT), pagesize=(PAGE_W, PAGE_H), pageCompression=1)
    c.setTitle("QuickMove Operations Map")
    c.setAuthor("QuickMove AI Ops Engineer Assignment")
    c.setSubject("Static companion to the interactive relocation operations map")
    draw_cover(c)
    for page_number, workflow in enumerate(WORKFLOWS, start=2):
        draw_workflow_page(c, workflow, page_number)
    draw_control_layer(c)
    c.save()
    print(OUT)


if __name__ == "__main__":
    build_pdf()
