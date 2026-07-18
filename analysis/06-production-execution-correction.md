# Production Execution Correction

## Problem

The prior implementation had production adapters and OAuth primitives, but the user interface and key workflow actions did not use durable server state. A local React flag could look connected, locally composed data could look sent, and no persisted RFQ record existed for the follow-up runner. That is not a working automation.

## Decision

Make `/` the production-only workspace backed by server routes and an HttpOnly session. Move the safe evaluator experience to `/sample`. The production dashboard will read only `/api/workspace` and `/api/requests`; tracker creation, move creation, preview generation, sending, retries, and follow-up work will load authoritative D1 records and real Google adapters server-side. Sample implementations must be isolated from production imports.

## Verification boundary

Automated contract tests can validate the server workflow and mocked Google boundary. A real OAuth connection, real Sheet, Gmail send, and reply detection require deployer-provided Google OAuth credentials and a test account; that remains an external verification step until supplied.
