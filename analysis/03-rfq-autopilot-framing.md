# Submission 2 - QuickMove RFQ Autopilot: Framing and Decision

## Problem framing

The highest-leverage moving workflow is not quote comparison by itself. It is the repeated coordination loop around each request for quote (RFQ): translate a move brief into vendor-specific requests, preserve the evidence of who was contacted, detect vendor silence against a deadline, follow up exactly once, and escalate without losing the case in Gmail, WhatsApp, or a spreadsheet.

At 200+ relocations per month, that loop creates a multiplicative operational burden: each move may involve several vendors, each vendor needs different facts to quote accurately, and a missed response creates downstream risk for the move date. A five-person execution-focused team needs a system that performs the routine coordination after the ops person has left the screen, while still making exceptions obvious and controllable.

## Implementation decision

Build `quickmove-rfq-automation/` as a standalone, production-oriented application with two adapter modes behind the same RFQ workflow:

1. **Production Google mode** uses server-side OAuth 2.0 and the Gmail and Google Sheets APIs. OAuth credentials and refresh tokens remain server-side; refresh tokens are encrypted before durable storage.
2. **Demo mode** uses in-memory Gmail and Sheets adapters with realistic fixtures, but invokes the same eligibility, state-transition, idempotency, reply-detection, deadline, and Sheet-synchronisation logic. This makes the assignment demonstrable without credentials.

The Google Sheet is the operational ledger. A minimal D1 store holds only encrypted connection credentials and automation metadata needed to make sends, Sheet writes, and scheduler executions idempotent. It is not a second CRM.

## Architecture boundaries

- **UI:** brief creation, explainable vendor review, send confirmation, and exception-first home view.
- **Domain:** move validation, deterministic vendor matching, RFQ composition, state transitions, and IST display helpers.
- **Workflow service:** confirmation gate, safe send / retry, Sheet activity logging, reply reconciliation, single follow-up, and final escalation.
- **Adapters:** Gmail, Sheets, secure token store, clock, and demo fixtures.
- **Server routes:** OAuth initiation / callback, tracker creation, RFQ workflow actions, protected scheduler endpoint, and demo-only sweep.

## Key product and safety choices

- An RFQ cannot send from a draft: explicit review and confirmation are required.
- Each RFQ gets a stable correlation token. Send and Sheet-write results are persisted before retries, preventing duplicate requests and duplicate rows.
- Reply detection is scoped to the intended vendor, correlation token / thread, and sent time; unrelated emails do not count.
- Scheduler runs use injected UTC clocks, are idempotent, and display deadlines in India Standard Time.
- The demo view is visibly labelled. It supports lifecycle cases including reply, failed initial send, overdue follow-up, and escalation without pretending to be live Gmail.

## Acceptance evidence

The handoff must include a working demo, production adapter boundaries, a setup guide, an environment-variable template, a protected scheduler route, and automated domain / workflow / adapter tests that run without Google credentials or network access.
