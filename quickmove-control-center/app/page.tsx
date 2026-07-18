"use client";

import { useState, type CSSProperties } from "react";

type Workflow = {
  id: string;
  short: string;
  title: string;
  phase: string;
  accent: string;
  icon: string;
  outcome: string;
  trigger: string;
  stakeholders: string[];
  channels: string[];
  dependencies: string[];
  handoff: string;
  risk: string;
  opportunity: string;
  coverage: string[];
  steps: { label: string; detail: string; channel: string }[];
};

const workflows: Workflow[] = [
  {
    id: "home",
    short: "01",
    title: "Apartment search",
    phase: "Discover",
    accent: "coral",
    icon: "⌂",
    outcome: "A suitable, available home the customer can actually move into.",
    trigger: "Customer shares destination, move window and preferences.",
    stakeholders: ["Customer", "Relocation ops", "Property partner", "Landlord / building"],
    channels: ["WhatsApp", "Google Sheets", "Email"],
    dependencies: ["Customer profile", "Budget & deal-breakers", "Move-in window", "Landlord approval"],
    handoff: "Confirmed address unlocks utility setup and makes the moving plan real.",
    risk: "Stale availability, unclear total cost, or treating a verbal hold as a confirmed home.",
    opportunity: "Structured preference capture + a live inventory and approval trail.",
    coverage: ["fit", "listing freshness", "viewings", "offer", "lease & handover"],
    steps: [
      { label: "Capture the real brief", detail: "Budget, commute, household, furnishing, pets, accessibility and deal-breakers are turned into a comparable search brief.", channel: "WhatsApp → Sheets" },
      { label: "Source & compare inventory", detail: "Partners confirm availability, restrictions, media, exact location and total cost; duplicates and stale options are removed.", channel: "WhatsApp → Sheets" },
      { label: "Share a considered shortlist", detail: "A clear, comparable shortlist is approved with the customer before viewings, negotiation or a reservation request.", channel: "Email + WhatsApp" },
      { label: "Secure the home", detail: "Coordinate viewings, offer, documents, deposit, lease, possession date and building move-in rules.", channel: "Email + partner follow-up" },
      { label: "Hand over a move-ready address", detail: "Confirm keys, condition evidence, meter details, access contacts and the exact address for downstream work.", channel: "Sheets → case handoff" },
    ],
  },
  {
    id: "move",
    short: "02",
    title: "Packers & movers",
    phase: "Commit",
    accent: "gold",
    icon: "↗",
    outcome: "Belongings arrive safely, on time, and within an approved scope and price.",
    trigger: "A feasible move date and origin / destination details are available.",
    stakeholders: ["Customer", "Relocation ops", "Moving vendor", "Building / security"],
    channels: ["WhatsApp", "Google Sheets", "Email"],
    dependencies: ["Move date", "Inventory / volume", "Destination access", "Elevator / parking rules"],
    handoff: "Possession, building access and utility readiness constrain pickup and delivery.",
    risk: "A non-comparable quote hides charges, or building access makes a confirmed move impossible.",
    opportunity: "Quote normalisation + deadline-based confirmation and exception checks.",
    coverage: ["scope", "survey", "quotes", "booking", "pickup & delivery"],
    steps: [
      { label: "Scope the move", detail: "Collect inventory, packing, special items, access constraints, insurance, storage and desired collection / delivery windows.", channel: "WhatsApp" },
      { label: "Test feasibility", detail: "Check vehicle access, loading rules, elevators, permits, stairs, possession and building contacts before asking for final quotes.", channel: "WhatsApp + calls" },
      { label: "Compare vendors fairly", detail: "Availability, service scope, insurance, exclusions, taxes, surcharges and cancellation terms are normalised in one view.", channel: "WhatsApp → Sheets" },
      { label: "Approve & book", detail: "Customer chooses; deposit, crew, vehicle, time window, scope and escalation contact are formally confirmed.", channel: "Email + Sheets" },
      { label: "Execute & close", detail: "Pickup evidence, delivery, actual charges, damage / delay claims and completion are tracked to closure.", channel: "WhatsApp + Email" },
    ],
  },
  {
    id: "utilities",
    short: "03",
    title: "Utility setup",
    phase: "Move",
    accent: "aqua",
    icon: "✦",
    outcome: "Essential services work at the confirmed address with the right account holder.",
    trigger: "Confirmed address, tenancy proof and possession timing are known.",
    stakeholders: ["Customer", "Relocation ops", "Provider", "Landlord / building", "Technician"],
    channels: ["Email", "Google Sheets", "WhatsApp", "Portal / phone"],
    dependencies: ["Confirmed address", "Tenancy proof", "ID & consent", "Access appointment"],
    handoff: "Account creation and activation dates shape the customer’s move-day readiness.",
    risk: "An application looks complete but is blocked by coverage, document mismatch or a missed technician visit.",
    opportunity: "Requirements-by-route checklist + dependency-aware activation tracker.",
    coverage: ["coverage", "documentation", "application", "appointment", "activation"],
    steps: [
      { label: "Identify the route", detail: "Determine which utilities are required, who supplies the exact address and whether the service is new, transferred or building-managed.", channel: "Sheets + provider lookup" },
      { label: "Collect prerequisites", detail: "Gather the least necessary ID, tenancy proof, authorisation, meter / property details and consent; resolve name or address mismatches.", channel: "Email" },
      { label: "Apply through the required channel", detail: "Use government or provider portal, website, email, phone, building office or an in-person route as the case requires.", channel: "Portal / phone / email" },
      { label: "Track the critical path", detail: "Record application IDs, deposits, installation appointment, dependencies and promised activation date in the shared tracker.", channel: "Sheets" },
      { label: "Verify service and hand off", detail: "Confirm the service works, billing access is handed over safely and any rejected or delayed request has an owner.", channel: "WhatsApp + Email" },
    ],
  },
  {
    id: "address",
    short: "04",
    title: "Address changes",
    phase: "Settle",
    accent: "violet",
    icon: "⌘",
    outcome: "Important records are updated accurately, with proof of completion and no unnecessary document exposure.",
    trigger: "The customer has a verified new address and suitable proof of address.",
    stakeholders: ["Customer", "Relocation ops", "Bank / agency / employer", "Authorised co-holder"],
    channels: ["Email", "Google Sheets", "WhatsApp", "Portal / branch"],
    dependencies: ["Verified address", "Proof documents", "Authority / signatures", "Organisation route"],
    handoff: "A verified address and, in some cases, utility or tenancy evidence enable submissions.",
    risk: "A request is mistaken for a completed change, or sensitive documents are over-collected and untracked.",
    opportunity: "Prioritised requirements catalogue + submission-to-confirmation state machine.",
    coverage: ["inventory", "checklist", "documents", "submission", "confirmation"],
    steps: [
      { label: "Build the customer-specific inventory", detail: "Identify priority records across ID, financial accounts, employer, insurance, subscriptions, vehicles and household members.", channel: "Sheets" },
      { label: "Set requirements & sequence", detail: "Define accepted proof, authority, signatures, fees, deadlines and dependencies for each organisation or category.", channel: "Sheets" },
      { label: "Collect only what is needed", detail: "Customer shares readable documents through the approved channel; the case records consent and outstanding items.", channel: "Email / WhatsApp" },
      { label: "Submit by the valid route", detail: "Complete online, email, branch, mail, employer-led or phone processes and retain a reference number or copy.", channel: "Portal / email / branch" },
      { label: "Chase confirmation, not activity", detail: "WhatsApp reminders continue until the record is verified as updated, rejected with a next step, or explicitly customer-owned.", channel: "WhatsApp → Sheets" },
    ],
  },
  {
    id: "support",
    short: "05",
    title: "Post-move support",
    phase: "Settle",
    accent: "lime",
    icon: "◌",
    outcome: "Residual issues are resolved with clear ownership, appropriate urgency and a useful learning loop.",
    trigger: "The customer raises an issue or a post-move follow-up identifies one.",
    stakeholders: ["Customer", "Relocation ops", "Partner / provider", "Landlord / building", "Local service"],
    channels: ["WhatsApp", "Google Sheets", "Email", "Phone"],
    dependencies: ["Case history", "Evidence", "Partner responsibility", "SLA / urgency"],
    handoff: "Open issues feed partner quality and prevention back into the prior four workflows.",
    risk: "Issues vanish in chat, lack a single owner, or receive the same response path regardless of urgency.",
    opportunity: "Case triage + owner, next-update and escalation discipline.",
    coverage: ["intake", "triage", "ownership", "resolution", "learning loop"],
    steps: [
      { label: "Capture the issue in context", detail: "Receive the problem, evidence, location, affected service and desired outcome without losing the relocation history.", channel: "WhatsApp / email / phone" },
      { label: "Triage for urgency & ownership", detail: "Separate safety, essential-service, housing access, damage, billing and local-orientation needs; assign a clear accountable owner.", channel: "Sheets" },
      { label: "Coordinate resolution", detail: "Set a next update, resolution target and escalation path while coordinating the correct partner, provider or building contact.", channel: "WhatsApp + Email" },
      { label: "Escalate with evidence", detail: "Use formal email escalation or provider calls when a partner misses its commitment, supported by a clean case history.", channel: "Email + phone" },
      { label: "Close & learn", detail: "Confirm resolution with the customer, record residual work and tag recurring partner or process failures for prevention.", channel: "Sheets" },
    ],
  },
];

const channels = [
  { name: "WhatsApp", glyph: "W", purpose: "Fast intake, partner coordination, reminders and customer updates" },
  { name: "Google Sheets", glyph: "S", purpose: "Case status, comparisons, dependencies, ownership and deadlines" },
  { name: "Email", glyph: "@", purpose: "Formal approvals, document collection, booking confirmations and escalation" },
];

export default function Home() {
  const [selectedId, setSelectedId] = useState("home");
  const [showSignals, setShowSignals] = useState(true);
  const selected = workflows.find((workflow) => workflow.id === selectedId) ?? workflows[0];

  return (
    <main>
      <header className="topbar">
        <div className="brand"><span className="brand-mark">Q</span><span>QuickMove <em>Operations map</em></span></div>
        <div className="topbar-status"><span className="pulse-dot" />System view <span className="divider" /> 200+ relocations / month</div>
        <button className="signal-toggle" onClick={() => setShowSignals((value) => !value)} aria-pressed={showSignals}>
          <span>{showSignals ? "◉" : "○"}</span> {showSignals ? "Signals on" : "Signals off"}
        </button>
      </header>

      <section className="hero">
        <div className="hero-copy">
          <p className="eyebrow">One relocation · five interlocking operations</p>
          <h1>Make the invisible <span>operation</span> visible.</h1>
          <p className="hero-text">A systems map for a lean team coordinating high-variation relocations through conversations, checklists and trusted partners.</p>
        </div>
        <div className="hero-orbit" aria-label="Control system summary">
          <div className="orbit-ring ring-one" /><div className="orbit-ring ring-two" />
          <div className="orbit-core"><strong>1</strong><span>customer<br />journey</span></div>
          <div className="orbit-chip chip-a">5 services</div><div className="orbit-chip chip-b">3 channels</div><div className="orbit-chip chip-c">1 shared case</div>
        </div>
      </section>

      <section className="journey-section" aria-labelledby="journey-heading">
        <div className="section-heading"><div><p className="eyebrow">Customer journey</p><h2 id="journey-heading">From intent to settled-in</h2></div><p>Every service is distinct; the customer only experiences one move.</p></div>
        <div className="journey-map">
          <div className="journey-line" />
          {workflows.map((workflow, index) => (
            <button key={workflow.id} className={`workflow-node ${workflow.accent} ${selected.id === workflow.id ? "selected" : ""}`} onClick={() => setSelectedId(workflow.id)}>
              <span className="node-number">{workflow.short}</span><span className="node-icon">{workflow.icon}</span>
              <span className="node-phase">{workflow.phase}</span><strong>{workflow.title}</strong>
              <span className="node-caption">{index === 0 ? "Find a viable home" : index === 1 ? "Move with confidence" : index === 2 ? "Turn on essentials" : index === 3 ? "Update the record" : "Resolve the loose ends"}</span>
            </button>
          ))}
        </div>
      </section>

      <section className="detail-shell" aria-live="polite">
        <article className={`workflow-detail ${selected.accent}`}>
          <div className="detail-topline"><span className="detail-index">{selected.short}</span><span>{selected.phase}</span><span className="detail-rule" /></div>
          <div className="detail-title"><div className="detail-icon">{selected.icon}</div><div><h2>{selected.title}</h2><p>{selected.outcome}</p></div></div>
          <div className="detail-grid">
            <div className="flow-column"><p className="micro-label">Workflow sequence</p><ol className="step-list">{selected.steps.map((step, index) => <li key={step.label}><span className="step-number">{String(index + 1).padStart(2, "0")}</span><div><strong>{step.label}</strong><p>{step.detail}</p><span className="step-channel">{step.channel}</span></div></li>)}</ol></div>
            <aside className="context-column">
              <div className="context-card"><p className="micro-label">Stakeholders</p><div className="person-stack">{selected.stakeholders.map((stakeholder, index) => <span key={stakeholder} style={{ "--stack-index": index } as CSSProperties}>{stakeholder.slice(0, 1)}</span>)}</div><p>{selected.stakeholders.join(" · ")}</p></div>
              <div className="context-card"><p className="micro-label">Dependency gate</p><ul>{selected.dependencies.map((dependency) => <li key={dependency}>↳ {dependency}</li>)}</ul></div>
              <div className="context-card handoff"><p className="micro-label">Downstream handoff</p><p>{selected.handoff}</p></div>
            </aside>
          </div>
        </article>
        <aside className="signals-panel">
          <div className="signal-heading"><p className="eyebrow">What deserves attention</p><h2>Signals, not noise.</h2></div>
          <div className={`signal-card risk-card ${showSignals ? "active" : ""}`}><span className="signal-icon">!</span><div><p className="micro-label">Hidden failure mode</p><p>{selected.risk}</p></div></div>
          <div className={`signal-card opportunity-card ${showSignals ? "active" : ""}`}><span className="signal-icon">↗</span><div><p className="micro-label">Automation opportunity</p><p>{selected.opportunity}</p></div></div>
          <div className="coverage-card"><p className="micro-label">Problem coverage</p><div>{selected.coverage.map((item) => <span key={item}>{item}</span>)}</div></div>
          <p className="signal-footnote">Signals flag areas to investigate. They are not a premature automation ranking.</p>
        </aside>
      </section>

      <section className="control-layer" aria-labelledby="control-heading">
        <div className="section-heading"><div><p className="eyebrow">The shared control layer</p><h2 id="control-heading">The work between the workflows</h2></div><p>These are the levers that prevent five services becoming five disconnected operations.</p></div>
        <div className="control-grid">
          <div className="control-card"><span>01</span><h3>One case state</h3><p>One accountable owner, current status, next action and customer decision across all channels.</p></div>
          <div className="control-card"><span>02</span><h3>Dependency logic</h3><p>Expose what must be true before the next service can safely proceed—and what can happen in parallel.</p></div>
          <div className="control-card"><span>03</span><h3>Exception discipline</h3><p>Make delay, non-response, document gaps and partner risk visible before the customer has to chase.</p></div>
          <div className="control-card"><span>04</span><h3>Local rules, reusable frame</h3><p>Allow different routes, providers and requirements without rebuilding the operating model for every market.</p></div>
        </div>
      </section>

      <section className="channels-section" aria-labelledby="channels-heading">
        <div><p className="eyebrow">Current operating fabric</p><h2 id="channels-heading">Three channels. One source of truth to earn.</h2></div>
        <div className="channel-lanes">{channels.map((channel) => <article key={channel.name} className="channel-lane"><span className="channel-glyph">{channel.glyph}</span><div><h3>{channel.name}</h3><p>{channel.purpose}</p></div><span className="lane-arrow">→</span></article>)}</div>
      </section>

      <footer><span>QuickMove · Operations as a system</span><span>Click a workflow to explore its actual work, handoffs and risk.</span></footer>
    </main>
  );
}
