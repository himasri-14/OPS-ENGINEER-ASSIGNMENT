# Build Log - Submission 2: QuickMove RFQ Autopilot

## Decision rationale

The moving-vendor RFQ loop was selected because it concentrates repeated coordination work in one deadline-sensitive flow: collect a move scope, select eligible vendors, ask comparable questions, maintain a shared operational ledger, identify silence, follow up once, and escalate. It directly addresses the problem inventory's quote-normalisation, partner-capacity, non-response, handoff, deadline, and evidence gaps.

## Product and architecture

`quickmove-rfq-automation/` is isolated from the existing visual map. It is an exception-first operations product, not a generic CRM:

- The home surface shows failed sends and escalation needs before any aggregate metric.
- The move brief leads to explainable vendor selection. Every included vendor has qualification evidence; every excluded vendor has an exact failure reason.
- A review state shows individual, tailored RFQ previews and requires an explicit confirmation before any send.
- A stable `[QM-RFQ-<move>-<vendor>]` token ties a vendor, Gmail thread, Sheet row and scheduler decision together.
- The Google Sheet is the shared ledger. The intended tabs are `Moves`, `RFQs`, `Vendors`, and `Activity`; RFQ writes include the required operational fields.
- The domain workflow is separated from Gmail, Sheets, time and storage adapters. Demo and production adapters invoke the same matching, send, retry, reply, follow-up and escalation rules.

## Security and operational boundaries

- Production Google mode uses server-side OAuth 2.0 with Gmail send/read and Sheets scopes only.
- OAuth client credentials are server environment variables. The production helper encrypts refresh tokens with AES-GCM before durable storage; secrets and tokens are not part of client data, Sheet rows or source control.
- D1 is reserved for encrypted connection credentials and idempotency / automation metadata, not as a competing operational database.
- The scheduler endpoint rejects requests without the `SCHEDULER_SECRET`. Deadline logic uses injected UTC clocks and display helpers use `Asia/Kolkata`.
- Demo mode uses fictional providers, a fake tracker and a clearly labelled manual sweep. It exercises the same workflow service rather than being a static mock.

## Demo coverage

The seeded Bengaluru-to-Pune 2BHK move includes packing, insurance, fragile items, lift restrictions and a narrow pickup window. The directory yields three eligible vendors and exclusions for local-only coverage, lack of insurance, and missing special-item capability. The demo adapter also includes a vendor reply, a safe initial send failure, an overdue follow-up and escalation logic.

## Verification performed

The local test suite runs without credentials or network calls and covers:

- deterministic vendor matching, corridor, insurance, special-item and no-match cases;
- required fields, past dates, draft / confirmation gate;
- tailored content and correlation token, one RFQ per vendor, malformed recipient, partial send failure and safe retry;
- tracker adapter contract and RFQ row write path;
- valid reply suppression, deadline follow-up, repeated-sweep idempotency, final escalation and independent vendors on one move.

`npm test`, `npm run lint`, and `npm run build` all pass.

## Known live-integration limits and exact handoff

The repository contains the OAuth URL builder, AES-GCM token helper, official Gmail and Sheets REST adapters, D1 schema statements and protected scheduler route. A deployer must still connect the OAuth callback to the D1 connection store, exchange / refresh access tokens server-side, and invoke the durable scheduler runner with hydrated Google adapters; this is intentionally called out rather than simulated as a completed live connection.

To demonstrate the assignment now: open the app in Demo mode, click **Connect Google**, **Create tracker**, prepare the seeded vendor previews, confirm the RFQs, retry the single failed send, and run the Demo-only follow-up sweep. Then open the tracker and Activity view to explain the evidence and idempotency decisions. For live setup, follow `quickmove-rfq-automation/README.md` and `.env.example`.

## UX correction and live-workflow completion

The original hero-led view was replaced with a compact operations workspace. The first viewport now contains the workspace state, create-request action, four action-backed counts, a human-readable attention queue, and the active-request list. The safe evaluation path is named **Sample workspace** and explains that it cannot affect real email or Google files. The sample Sheet is visible in-app and the controls exercise the existing workflow states.

The live path now persists OAuth state plus PKCE verifier, validates and consumes that state, exchanges the authorisation code, encrypts refresh tokens before D1 storage, refreshes access server-side, and uses real Gmail and Sheets adapters from the protected follow-up runner. The runner checks only saved, due quote requests and uses correlation token, vendor sender and sent time to suppress follow-ups, send one threaded follow-up, or record escalation.

Automated verification after this change: 12 tests passed; lint passed; production build passed. No real Google OAuth client, Google test user, or production secrets were available, so live Gmail/Sheets verification remains outstanding. The implementation is present and contract-safe, but no live email or Sheet operation is claimed as verified.

## Live Google verification — 2026-07-11

A dedicated Google Cloud project and external OAuth test app were configured for local verification. Gmail API and Google Sheets API are enabled; the app requests `gmail.send`, `gmail.readonly`, and `spreadsheets`; the designated Google account is registered as a test user. The web client accepts callbacks on both localhost ports used in this workspace. Client credentials and generated encryption/scheduler secrets live only in the Git-ignored, permission-restricted `.env.local` file.

The live OAuth flow initially completed at Google and saved the encrypted refresh token, but the callback then displayed a false failure because it attempted to append a cookie to the immutable headers returned by `Response.redirect()`. The callback now constructs the redirect and session cookie together in a mutable response. A second missing connection was also corrected: the visible **Create shared Google Sheet** button now calls the tracker endpoint, reports progress and failure in plain language, and replaces itself with **Open Google Sheet** after success.

End-to-end verification succeeded: the app connected to Google, persisted the session, created a real spreadsheet in the connected account, and exposed the expected `Moves`, `RFQs`, `Vendors`, and `Activity` tabs. After the fixes, 13 automated tests, lint, and the production build passed. No test RFQ email was sent during configuration verification.
