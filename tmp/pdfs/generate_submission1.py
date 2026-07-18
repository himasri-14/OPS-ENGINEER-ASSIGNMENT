from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


OUT = Path.home() / "Downloads" / "QuickMove_Submission_1_Operations_Map.pdf"

INK = colors.HexColor("#17262E")
TEAL = colors.HexColor("#248F7B")
MINT = colors.HexColor("#DFF4EC")
SOFT = colors.HexColor("#F2F6F4")
WARM = colors.HexColor("#FFF0DA")
MUTED = colors.HexColor("#5D6B70")
LINE = colors.HexColor("#D4DDDA")
WHITE = colors.white


def styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("title", parent=base["Title"], fontName="Helvetica-Bold", fontSize=29, leading=34, textColor=INK, spaceAfter=12),
        "subtitle": ParagraphStyle("subtitle", parent=base["BodyText"], fontName="Helvetica", fontSize=13, leading=19, textColor=MUTED, spaceAfter=15),
        "h1": ParagraphStyle("h1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=19, leading=23, textColor=INK, spaceBefore=6, spaceAfter=10),
        "h2": ParagraphStyle("h2", parent=base["Heading2"], fontName="Helvetica-Bold", fontSize=12, leading=16, textColor=TEAL, spaceBefore=8, spaceAfter=5),
        "body": ParagraphStyle("body", parent=base["BodyText"], fontName="Helvetica", fontSize=9.2, leading=13.8, textColor=INK, spaceAfter=7),
        "small": ParagraphStyle("small", parent=base["BodyText"], fontName="Helvetica", fontSize=8, leading=11, textColor=MUTED, spaceAfter=4),
        "bullet": ParagraphStyle("bullet", parent=base["BodyText"], fontName="Helvetica", fontSize=9, leading=13, leftIndent=12, firstLineIndent=-8, textColor=INK, spaceAfter=4),
        "table": ParagraphStyle("table", parent=base["BodyText"], fontName="Helvetica", fontSize=7.15, leading=9.1, textColor=INK),
        "tablehead": ParagraphStyle("tablehead", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=7.1, leading=9, textColor=WHITE),
        "coverlabel": ParagraphStyle("coverlabel", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=9, leading=12, textColor=TEAL, tracking=1.2, spaceAfter=8),
        "center": ParagraphStyle("center", parent=base["BodyText"], fontName="Helvetica", fontSize=9, leading=13, textColor=MUTED, alignment=TA_CENTER),
    }


def P(text, style):
    return Paragraph(text, style)


def B(text, style):
    return Paragraph(f"<bullet>&bull;</bullet>{text}", style)


def page_chrome(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(LINE)
    canvas.line(doc.leftMargin, A4[1] - 16 * mm, A4[0] - doc.rightMargin, A4[1] - 16 * mm)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.setFillColor(TEAL)
    canvas.drawString(doc.leftMargin, A4[1] - 11 * mm, "QUICKMOVE  /  SUBMISSION 1 - THE MAP")
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawRightString(A4[0] - doc.rightMargin, 11 * mm, f"Page {doc.page}")
    canvas.restoreState()


def table(rows, widths, s, header=True):
    data = []
    for i, row in enumerate(rows):
        cell_style = s["tablehead"] if header and i == 0 else s["table"]
        data.append([P(str(value), cell_style) for value in row])
    t = Table(data, colWidths=widths, repeatRows=1 if header else 0, hAlign="LEFT")
    commands = [
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]
    if header:
        commands += [("BACKGROUND", (0, 0), (-1, 0), INK), ("TEXTCOLOR", (0, 0), (-1, 0), WHITE)]
    for i in range(1 if header else 0, len(data)):
        if i % 2 == 0:
            commands.append(("BACKGROUND", (0, i), (-1, i), SOFT))
    t.setStyle(TableStyle(commands))
    return t


def callout(text, s, colour=MINT):
    t = Table([[P(text, s["body"])]], colWidths=[170 * mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colour),
        ("BOX", (0, 0), (-1, -1), 0.5, LINE),
        ("LEFTPADDING", (0, 0), (-1, -1), 10),
        ("RIGHTPADDING", (0, 0), (-1, -1), 10),
        ("TOPPADDING", (0, 0), (-1, -1), 8),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
    ]))
    return t


def service_page(story, s, number, title, outcome, steps, stakeholders, dependencies, handoff, failures):
    story += [P(f"{number}. {title}", s["h1"]), P(outcome, s["subtitle"]), P("Workflow", s["h2"])]
    rows = [["Step", "Operational work", "Primary evidence"]]
    rows += [[str(i + 1), step[0], step[1]] for i, step in enumerate(steps)]
    story.append(table(rows, [11 * mm, 102 * mm, 57 * mm], s))
    story += [Spacer(1, 7), P("Stakeholders", s["h2"]), P(stakeholders, s["body"]), P("Dependency gates", s["h2"])]
    story += [B(item, s["bullet"]) for item in dependencies]
    story += [P("Downstream handoff", s["h2"]), P(handoff, s["body"]), P("Hidden failure modes", s["h2"])]
    story += [B(item, s["bullet"]) for item in failures]
    story.append(PageBreak())


def build_story(s):
    story = [
        Spacer(1, 38 * mm),
        P("AI OPS ENGINEER ASSIGNMENT", s["coverlabel"]),
        P("QuickMove Operations System", s["title"]),
        P("Submission 1 - The Map", s["title"]),
        P("A complete view of workflows, stakeholders, handoffs, dependencies, leverage opportunities, health metrics, and failure modes.", s["subtitle"]),
        Spacer(1, 8 * mm),
        callout("QuickMove is not five independent services. It is one relocation case moving through five service lines, coordinated through a shared control layer for ownership, dependencies, customer decisions, exceptions, and verified closure.", s),
        Spacer(1, 16 * mm),
        P("Scale: 200+ relocations per month, growing 20% quarter over quarter", s["body"]),
        P("Operating team: 5 execution-focused operations staff", s["body"]),
        P("Current channels: WhatsApp, Google Sheets, email, provider portals, phone, and in-person routes", s["body"]),
        Spacer(1, 13 * mm),
        P("Actual work window: ____________________ to ____________________", s["small"]),
        PageBreak(),
    ]

    story += [P("System map - 15 operational workflows", s["h1"]), P("The shared case record is the connective tissue. Each service workflow creates evidence or constraints for the next one.", s["body"])]
    workflow_rows = [
        ["#", "Workflow", "Primary handoff", "Critical control"],
        ["1", "Intake and qualification", "Customer -> case owner", "Complete scope, consent, missing information"],
        ["2", "Case planning and ownership", "Case owner -> service owners", "Owner, next action, due date, escalation"],
        ["3", "Apartment preference capture", "Customer -> property coordinator", "Budget, location, dates, deal-breakers"],
        ["4", "Listing sourcing and comparison", "Partners -> property coordinator", "Fresh availability and total-cost comparison"],
        ["5", "Viewing, offer, and selection", "Customer / landlord -> coordinator", "Approval, acceptance, time-bound hold"],
        ["6", "Lease, possession, readiness", "Landlord / building -> service owners", "Keys, address, lift, access, parking"],
        ["7", "Move scoping and feasibility", "Customer -> moving coordinator", "Inventory, access, special items, insurance"],
        ["8", "Vendor RFQ, comparison, booking", "Movers -> coordinator -> customer", "Eligible capacity, comparable quote, approval"],
        ["9", "Pickup, transit, delivery, claims", "Vendor crew -> moving coordinator", "Custody evidence, delivery access, incident route"],
        ["10", "Utility discovery and prerequisites", "Building / provider -> utilities owner", "Coverage, account route, documents"],
        ["11", "Utility application and activation", "Provider -> utilities owner -> customer", "Appointment, activation, working-service check"],
        ["12", "Address-change scope", "Customer -> paperwork owner", "Authority, deadlines, accepted evidence"],
        ["13", "Address-change submission", "Institution / portal -> paperwork owner", "Receipt, verified update, exception"],
        ["14", "Post-move triage and resolution", "Customer / partner -> issue owner", "Severity, next update, resolution SLA"],
        ["15", "Closure and learning", "Service owners -> operations lead", "Verified result, failure reason, partner learning"],
    ]
    story.append(table(workflow_rows, [9 * mm, 50 * mm, 52 * mm, 59 * mm], s))
    story += [Spacer(1, 8), callout("Shared control layer: one case ID, one accountable owner, current state, next action, dependency state, customer decision history, deadline, exception reason, and closure evidence.", s, WARM), PageBreak()]

    service_page(story, s, 1, "Rental apartment shortlisting", "Secure a suitable, available, lawful, and move-ready home within the customer's real constraints.", [
        ("Capture requirements beyond budget and location: household, pets, accessibility, furnishing, commute, dates, parking, and deal-breakers.", "Structured preference brief"),
        ("Translate partner inventory into comparable options and verify freshness, restrictions, total cost, and exact unit.", "Comparable shortlist"),
        ("Coordinate viewings, remote inspection, feedback, negotiation, holds, and time-bound decisions.", "Viewing and decision trail"),
        ("Confirm landlord acceptance, lease terms, deposit evidence, possession date, keys, and move-in rules.", "Executed agreement and readiness record"),
    ], "Customer, household decision-makers, case owner, property coordinator, property partners, broker, landlord, building management, finance or employer approver where relevant.", [
        "A complete preference brief exists before sourcing.",
        "Availability and commercial terms are refreshed before recommendation.",
        "The property is not treated as confirmed until acceptance, payment, and agreement evidence exist.",
    ], "A verified address, possession date, building access rules, and contacts unlock moving, utilities, and address-change work.", [
        "A stale or duplicate listing is presented as available.",
        "The shown unit differs from the unit being leased.",
        "Mandatory costs, restrictions, or landlord conditions appear after approval.",
        "The landlord withdraws after downstream bookings have started.",
    ])

    service_page(story, s, 2, "Packers and movers", "Move belongings safely, on the agreed date and scope, with accountable evidence and a recoverable exception path.", [
        ("Capture route, date, inventory, volume, packing, insurance, special items, stairs, lifts, parking, permits, and storage needs.", "Quote-ready move brief"),
        ("Select capable vendors and request comparable capacity, price, scope, exclusions, insurance, and delivery commitments.", "RFQ record and response deadline"),
        ("Normalise quotes, expose trade-offs, record customer approval, and secure booking evidence.", "Approved comparison and confirmation"),
        ("Coordinate crew, vehicle, pickup, custody evidence, transit, delivery, charges, completion, and claims.", "Execution and closure evidence"),
    ], "Customer, case owner, moving coordinator, moving vendors, surveyor, crew lead, driver, origin and destination building managers, insurer, payment owner, and escalation contact.", [
        "Possession and building access are confirmed at both ends.",
        "Vendor eligibility matches corridor, capacity, insurance, and special-item requirements.",
        "No email is sent before explicit review and confirmation.",
    ], "Confirmed delivery and condition evidence feed post-move support; incidents and vendor performance feed future vendor selection.", [
        "The quote assumes access, volume, or packing conditions that are false.",
        "A vendor acknowledges the lead but does not accept the exact scope.",
        "The email succeeds but the Sheet write fails; retry must not duplicate the send.",
        "No-show, delay, damage, loss, unapproved charges, partial delivery, or denied claim.",
    ])

    service_page(story, s, 3, "Utility setup", "Establish required services at the confirmed address, under the correct account holder, and verify that each service actually works.", [
        ("Identify which services are needed and whether they are provider-led, government-led, landlord-held, or building-managed.", "Service and provider matrix"),
        ("Validate address coverage, meter or property identifiers, account-holder rules, documents, consent, fees, and dependencies.", "Prerequisite checklist"),
        ("Submit through the correct portal, email, phone, appointment, office, or in-person route and record the reference.", "Application evidence"),
        ("Coordinate access and appointments, verify activation and quality, then transfer billing access and support contacts.", "Verified activation"),
    ], "Customer, utilities owner, landlord, building management, electricity, water, gas and internet providers, government portal, technician, payment owner, and support contact.", [
        "The address and possession date are confirmed.",
        "Provider coverage and the correct service route are validated before promising a date.",
        "Dependencies such as electricity before internet installation are sequenced.",
    ], "Working utilities and account evidence support move-day readiness, address updates, billing, and post-move issue resolution.", [
        "Wrong address, meter, tariff, account holder, or billing start date.",
        "Technician cannot gain access or a prerequisite service is missing.",
        "Portal outage, payment failure, failed inspection, missed visit, or capacity waitlist.",
        "Application marked complete even though the service does not work.",
    ])

    service_page(story, s, 4, "Address change paperwork", "Update relevant records accurately and on time while protecting sensitive documents and verifying completion.", [
        ("Build a customer-specific inventory of mandatory, deadline-bound, high-risk, optional, and deferred updates.", "Prioritised checklist"),
        ("Identify accepted evidence, authority, signatures, fees, and the required submission route for each institution.", "Requirements matrix"),
        ("Collect only necessary documents, submit accurately, and preserve references, copies, appointments, and expected dates.", "Submission evidence"),
        ("Track rejection, pending verification, completion, and customer-owned actions; close only after the official record changes.", "Verified closure report"),
    ], "Customer and household members, paperwork owner, banks, insurers, employer, government bodies, subscriptions, healthcare and education providers, authorised representatives, and branch staff.", [
        "The new address and accepted proof are available.",
        "The correct person has authority for each update.",
        "Sensitive data access, consent, retention, and deletion are controlled.",
    ], "A final completed, pending, blocked, and customer-owned report prevents silent gaps and supports overall relocation closure.", [
        "Name or address-format mismatch causes rejection.",
        "A document is repeatedly requested or exposed to unnecessary recipients.",
        "An old address must remain temporarily or the customer has multiple residences.",
        "A request is treated as completion without verifying the official record.",
    ])

    service_page(story, s, 5, "Post-move support", "Resolve relocation issues quickly, distinguish urgent risks from routine orientation, and convert incidents into prevention.", [
        ("Capture the issue, evidence, service, urgency, affected person, desired result, and correct relocation context.", "Structured issue record"),
        ("Triage safety, access, essential-service outage, damage, financial dispute, and orientation differently.", "Severity and ownership decision"),
        ("Assign an owner, next update, resolution deadline, partner action, and escalation criteria.", "Resolution plan"),
        ("Verify resolution with the customer, document residual actions, and feed recurring patterns into partner and process changes.", "Closure and learning record"),
    ], "Customer, issue owner, case owner, property partner, moving vendor, landlord, building management, utility provider, insurer, local service provider, finance owner, and external emergency route where required.", [
        "Every issue has a severity, owner, next update, and deadline.",
        "QuickMove's responsibility and the external provider's responsibility are explicit.",
        "Closure requires customer-confirmed outcome rather than a sent escalation.",
    ], "Incident patterns update checklists, partner eligibility, customer expectation-setting, and pre-move prevention across the first four services.", [
        "A safety or essential-service issue is treated like a normal ticket.",
        "Duplicate tickets or staff handoffs fragment the case history.",
        "A partner disputes responsibility and the customer receives no meaningful update.",
        "The case closes without resolution evidence and later reopens.",
    ])

    story += [P("Shared control layer and operating model", s["h1"]), P("Local service flexibility should sit inside one reusable control frame. This avoids building a separate operating model for every city while preserving genuinely different provider routes, rules, and timings.", s["body"])]
    control_rows = [
        ["Control", "Required state", "Risk prevented"],
        ["Case identity", "One relocation ID and current source of truth", "Lost or duplicated work across chat, email, and Sheets"],
        ["Ownership", "Accountable case owner plus service owner", "Unowned exceptions and ambiguous customer communication"],
        ["Next action", "Action, responsible party, due date, evidence required", "Cases that look active but are actually stalled"],
        ["Dependency", "Blocked, ready, in progress, verified", "Downstream work proceeding on an unconfirmed prerequisite"],
        ["Decision", "Customer approval, rejection, change, or no response", "Conflicting instructions and unsupported assumptions"],
        ["Partner commitment", "Scope, date, price, contact, SLA, evidence", "Acknowledgement mistaken for confirmation"],
        ["Exception", "Reason, impact, owner, recovery path, escalation", "Silent failures and generic status updates"],
        ["Closure", "Verified outcome, residual action, customer confirmation", "A sent message being treated as completion"],
        ["Learning", "Failure reason, provider performance, local rule", "Repeated mistakes remaining in individual memory"],
    ]
    story.append(table(control_rows, [35 * mm, 73 * mm, 62 * mm], s))
    story += [Spacer(1, 8), P("Core dependency sequence", s["h2"]), P("Complete intake -> confirmed plan -> property decision and possession -> mover and utility readiness -> execution -> verified utilities and paperwork -> post-move resolution -> case closure. Parallel work is allowed only when its prerequisites are explicit.", s["body"]), PageBreak()]

    story += [P("Highest-leverage automation opportunities", s["h1"]), P("Ranked by frequency, operational risk, implementation feasibility, observability, and ability to reduce coordination without removing necessary human judgement.", s["body"])]
    opportunities = [
        ["Rank", "Opportunity", "Why this order", "Automation boundary"],
        ["1", "Movers RFQ and response autopilot", "Repeated on nearly every move and multiplied by vendors. Time-sensitive, structured, measurable, and feasible with Gmail and Sheets.", "Structure the brief, select eligible vendors, send comparable RFQs, log evidence, detect replies, follow up once, escalate. Keep customer choice and exceptions human-owned."],
        ["2", "Cross-service dependency and exception control layer", "Largest system-wide prevention value: stops downstream work proceeding on missing addresses, access, documents, approvals, or provider commitments.", "Maintain owner, next action, due date, dependency state, exception queue, and closure evidence. Introduce after operating definitions are agreed."],
        ["3", "Evidence-led address-change checklist assistant", "High repetition and closure risk, but provider variation, authority, and document sensitivity make full autonomy unsafe.", "Generate a customer-specific checklist, track evidence and deadlines, and surface blocks. Require human review for submissions and sensitive data."],
    ]
    story.append(table(opportunities, [14 * mm, 43 * mm, 59 * mm, 54 * mm], s))
    story += [Spacer(1, 10), callout("Selected build: Movers RFQ and response autopilot. It complements Google Sheets as the shared ledger; it does not create a second CRM or automate customer approval.", s), PageBreak()]

    story += [P("Workflow health metrics", s["h1"]), P("Metrics should come from operational events that staff already need to record. The system should not create a separate reporting burden.", s["body"])]
    metric_rows = [
        ["Workflow", "Primary health metric", "Quality / early-warning metric"],
        ["1. Intake", "% actionable within one business day", "Missing-information reopen rate"],
        ["2. Planning", "% with owner, next action, due date", "Unowned or overdue active cases"],
        ["3. Preference capture", "First-pass requirement completeness", "Preference changes after shortlist"],
        ["4. Listing sourcing", "Fresh eligible options per case", "Stale, duplicate, or misrepresented listing rate"],
        ["5. Viewing and selection", "Time from shortlist to decision", "Expired hold or lost-property rate"],
        ["6. Lease and readiness", "% ready before operational cutoff", "Possession or access failure rate"],
        ["7. Move scoping", "Quote-ready brief rate", "Scope changes after vendor response"],
        ["8. RFQ and booking", "Vendor response within SLA; booking lead time", "Silent vendor, quote gap, duplicate-send rate"],
        ["9. Move execution", "On-time pickup and delivery", "No-show, damage, loss, unapproved-charge rate"],
        ["10. Utility discovery", "Feasibility confirmed before promise", "Coverage or address mismatch rate"],
        ["11. Utility activation", "Activation by required date", "Rejection, missed visit, wrong-account rate"],
        ["12. Paperwork scope", "% priority records identified", "Late-discovered mandatory records"],
        ["13. Paperwork submission", "Verified completion rate", "Rejection, repeated document, unconfirmed update"],
        ["14. Post-move support", "First response and resolution time", "Reopen, escalation, partner-caused issue rate"],
        ["15. Closure and learning", "Verified case closure rate", "Failure-reason and partner-score coverage"],
    ]
    story.append(table(metric_rows, [47 * mm, 61 * mm, 62 * mm], s))
    story.append(PageBreak())

    story += [P("Edge cases and failure modes most likely to be missed", s["h1"])]
    edge_groups = [
        ("Cross-service and ownership", [
            "Two operators contact the same partner with different facts or both mark the work complete.",
            "A date change updates one service but not utility appointments, vendor capacity, or building bookings.",
            "A dependency remains hidden in a chat until the next service fails.",
            "An absent staff member, unavailable partner, or channel outage has no continuity path.",
        ]),
        ("Customer decisions and evidence", [
            "Silence is mistaken for approval, or an old approval remains active after the scope changes.",
            "A payment, cancellation, price change, or dispute is resolved without durable evidence.",
            "Completion is recorded when a request is sent rather than when the outcome is verified.",
        ]),
        ("Partner and provider behaviour", [
            "Acknowledgement is mistaken for capacity or exact-scope confirmation.",
            "A partner's quote uses incompatible assumptions, hidden charges, or unclear insurance.",
            "A vendor reply comes from an unexpected address or unrelated thread and is incorrectly matched.",
            "A portal, provider, landlord, or vendor goes silent near a hard deadline.",
        ]),
        ("Data, security, and local variation", [
            "Sensitive identity documents are shared with unnecessary recipients or retained too long.",
            "A city-level exception is copied into a universal rule, creating brittle workflows.",
            "An incorrect address format, account holder, meter, tariff, or name creates a downstream rejection.",
            "A local-language, in-person, phone-only, or original-document route has no tracked evidence path.",
        ]),
        ("Safety and recovery", [
            "An urgent safety, essential-service, housing-access, or vulnerable-customer issue is treated like a normal task.",
            "Move damage, partial delivery, vehicle failure, no-show, or inaccessible premises has no fallback owner.",
            "A failed Sheet write after a successful email leads to a duplicate send on retry.",
            "A failed provider appointment is rescheduled without checking the prerequisite that caused the failure.",
        ]),
    ]
    for title, items in edge_groups:
        story += [P(title, s["h2"])] + [B(item, s["bullet"]) for item in items]
    story.append(PageBreak())

    story += [P("Decision summary", s["h1"]), P("The highest-value operating improvement is not replacing WhatsApp, Sheets, or email wholesale. It is creating reliable coordination around them: structured intake, explicit dependencies, accountable next actions, evidence-backed partner commitments, exception visibility, and verified closure.", s["body"]), P("The RFQ automation is the right first build because it proves that model in a bounded, frequent, high-pressure workflow. The cross-service control layer should follow once real usage has established stable definitions for state, ownership, deadlines, and exceptions.", s["body"]), Spacer(1, 8), callout("Recommended sequence: 1) deploy the RFQ coordination loop; 2) observe real exceptions and operating definitions; 3) extend the shared control layer across services; 4) add guided document coordination where evidence and authority are clear.", s), Spacer(1, 14), P("Submission 1 coverage", s["h2"]), B("15 operational workflows across the complete relocation lifecycle.", s["bullet"]), B("Stakeholders, handoffs, dependency gates, and shared control logic.", s["bullet"]), B("Ranked top-three automation opportunities with ordering rationale.", s["bullet"]), B("Health metrics for every workflow.", s["bullet"]), B("Hidden edge cases and failure modes across services, data, partners, and safety.", s["bullet"])]
    return story


def main():
    OUT.parent.mkdir(parents=True, exist_ok=True)
    s = styles()
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=A4,
        leftMargin=20 * mm,
        rightMargin=20 * mm,
        topMargin=25 * mm,
        bottomMargin=20 * mm,
        title="QuickMove Operations System - Submission 1",
        author="AI Ops Engineer Assignment",
        subject="System map, automation opportunities, metrics, and failure modes",
    )
    doc.build(build_story(s), onFirstPage=page_chrome, onLaterPages=page_chrome)
    print(OUT)


if __name__ == "__main__":
    main()
