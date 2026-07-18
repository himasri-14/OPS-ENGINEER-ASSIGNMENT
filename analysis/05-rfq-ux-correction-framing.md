# RFQ Autopilot UX Correction - Framing

## Observed problem

The existing app has sound core domain logic but presents it as a marketing page. At desktop height, its oversized hero takes precedence over the work queue; the visible attention summary is hard-coded and does not agree with workflow state; and the copy exposes implementation details rather than telling an ops user what happened, what was affected, and what to do next.

## Implementation decision

Retain the existing vendor matching, RFQ composition, safe-send retry and sweep workflow. Replace the page shell with a compact operations workspace:

- a header that names the workspace and clearly separates Sample workspace from a Google-connected workspace;
- a first viewport capped to a compact introduction, action-backed status filters, an attention queue, and visible active requests;
- guided request creation and review in the same screen, with complete email previews and explicit confirmation;
- a sample-only control panel that advances the same RFQ state machine and a built-in sample Sheet view;
- human operational copy for every error / recovery path.

Live Google work will be completed at the server boundary: OAuth state and PKCE validation, code exchange, encrypted credential persistence, refresh handling, actual Sheet setup and Gmail dispatch, and a protected durable runner. Credentials are unavailable here, so the outcome will be contract-tested but live verification will be reported as outstanding rather than claimed.
