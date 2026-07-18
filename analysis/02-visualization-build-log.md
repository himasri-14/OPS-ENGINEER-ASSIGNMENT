# Build Log — QuickMove Operations Map

## Objective

Create an interactive, single-screen control-center visualization that lets a reader understand the full relocation operation before selecting a high-leverage automation opportunity.

## Design decisions

1. **Use a journey map, not a conventional dashboard.** The primary visual is a five-node customer journey—from apartment search through post-move support—so the reader sees the operation as one connected move rather than five independent service lines.
2. **Make the map progressive.** Selecting a workflow reveals its execution sequence, stakeholder group, channels, dependency gates, downstream handoff, hidden failure mode, and automation opportunity. This allows comprehensive detail without making the first view dense.
3. **Keep the current operating reality visible.** WhatsApp, Google Sheets, email, and the sometimes-required portal / phone route are shown within each workflow and as a shared operating fabric.
4. **Show leverage signals without ranking prematurely.** Every workflow exposes one risk and one automation opportunity, but the visual explicitly states that these are investigation signals rather than a top-three decision. Ranking comes only after the full map and dependencies are evaluated.
5. **Use a premium editorial visual language.** The design uses a paper-like off-white surface, ink typography, restrained service colours, thin system lines, soft motion, and a deliberately non-generic control-center layout.

## Coverage check

The interactive map includes the five functions required by the assignment and expands the example flows supplied in the prompt:

- Apartment search: WhatsApp preference capture, Sheets comparison, shortlist delivery and approval, partner / landlord confirmation, lease and handover.
- Packers and movers: WhatsApp scope collection and vendor coordination, Sheets quote comparison, email confirmation, access constraints, execution and claims.
- Utility setup: email information collection, Sheets dependency and activation tracking, WhatsApp updates, and portal, provider website, phone, building-office, or in-person routes.
- Address changes: Sheets requirements checklist, email or WhatsApp document collection, WhatsApp reminders, submission routes, and verified completion.
- Post-move support: WhatsApp intake, Sheets ownership and resolution deadlines, email escalation / confirmation, triage, closure, and a learning loop.

It also visualises cross-functional case ownership, dependency logic, exception discipline, and configurable local variation—the shared control layer that stops location-specific practices from becoming five disconnected processes.

## Implementation and validation

- Built as a responsive interactive site in `quickmove-control-center/`.
- Added keyboard-accessible workflow controls and a signal visibility toggle.
- Added a bespoke operations-map social image consistent with the interface’s visual language.
- Validated the production build successfully.
- Published a private version for review.

## Build-path note

The repository already contained documentation and the assignment artifact, so the site was created in a dedicated subdirectory rather than replacing the root workspace. An initial dependency installation could not resolve the package registry in the restricted environment; after permission was granted, the dependencies installed and the build completed normally. This was a setup issue, not a product-design change.

## Static PDF companion

To make the map accessible without Node.js or a local server, a seven-page static PDF companion was generated in `output/pdf/`. It preserves the visual language of the interactive map while making the full system reviewable in any PDF reader:

1. A cover page with the five-service customer journey.
2. One detailed page for each service, including sequence, stakeholders, channels, dependency gate, downstream handoff, hidden failure mode, and automation opportunity.
3. A final page for the shared control layer and the current communication fabric.

The PDF overview and a representative detailed workflow page were rendered and visually checked. An initial overview-note overlap was found during that check and corrected before the final artifact was retained.
