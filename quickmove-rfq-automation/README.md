# QuickMove RFQ Autopilot

An exception-first RFQ automation for QuickMove's movers workflow. One move brief
goes in; vendor quote requests, follow-ups and escalations come out, with every
step mirrored into a shared Google Sheet.

The app runs in two places from one codebase: **locally** for development and
testing, and on **Vercel** for the deployed demo. Both use the same Next.js
build and the same libSQL database driver — only the connection string differs.

## Run locally

```bash
npm install
cp .env.example .env.local   # then fill in the Google values
npm run dev
```

Open http://localhost:3000. `DATABASE_URL=file:./local.db` creates a SQLite file
on first use, so no database needs provisioning for local work. Tables are
created on demand by `ensureSchema()`.

```bash
npm test    # domain, workflow and idempotency tests (no credentials needed)
npm run build
```

## Configuration

All settings are read from `process.env` — see `.env.example` for the full list.

| Variable | Local | Vercel |
| --- | --- | --- |
| `DATABASE_URL` | `file:./local.db` | `libsql://<db>-<org>.turso.io` |
| `DATABASE_AUTH_TOKEN` | empty | Turso token |
| `GOOGLE_CLIENT_ID` / `GOOGLE_CLIENT_SECRET` | from OAuth client | same |
| `GOOGLE_REDIRECT_URI` | `http://localhost:3000/api/oauth/google/callback` | `https://YOUR-APP.vercel.app/api/oauth/google/callback` |
| `TOKEN_ENCRYPTION_KEY_BASE64` | `openssl rand -base64 32` | same value or a separate one |
| `SCHEDULER_SECRET` | `openssl rand -hex 32` | same |
| `CRON_SECRET` | not needed | set so Vercel Cron can authenticate |

## Database

Persistence goes through `lib/db.ts`, a small adapter exposing the
`prepare().bind().run()/first()/all()` surface over `@libsql/client`. Local runs
point it at a SQLite file; the deployment points it at Turso. The schema in
`db/schema.ts` is plain SQLite DDL and is identical in both.

## Google Cloud setup

1. Create a Google Cloud project, enable the **Gmail API** and **Google Sheets
   API**, and configure the OAuth consent screen as External (add the assignment
   email as a test user while the app is in testing).
2. Create a Web application OAuth client. Add **both** redirect URIs:
   `http://localhost:3000/api/oauth/google/callback` and
   `https://YOUR-APP.vercel.app/api/oauth/google/callback`.
3. Put the client ID/secret and the generated secrets in `.env.local` locally,
   and in Vercel's Environment Variables for the deployment. Never commit them.
4. Select **Connect Google**, approve the Gmail send/read and Sheets scopes,
   create the tracker, then follow the review and confirmation flow.

## Deploying to Vercel

1. Push this directory to GitHub and import it as a Vercel project. Framework
   detection picks up Next.js; no build overrides are needed.
2. Create a Turso database and set `DATABASE_URL` and `DATABASE_AUTH_TOKEN`.
3. Set the remaining variables from the table above, marking secrets as
   Sensitive.
4. Add the deployed callback URL to the Google OAuth client before connecting.

## Scheduler

`vercel.json` registers a cron for `/api/cron/follow-up`. Vercel Cron sends a
`GET` carrying `Authorization: Bearer $CRON_SECRET`, and the route also accepts
`POST` with `SCHEDULER_SECRET` for any external scheduler:

```bash
curl -X POST https://YOUR-APP.vercel.app/api/cron/follow-up \
  -H "Authorization: Bearer $SCHEDULER_SECRET"
```

Note: **Vercel's Hobby plan runs cron jobs once per day**, so `vercel.json` uses
a daily schedule. The follow-up logic is deadline-driven rather than
tick-driven, so a sweep at any cadence is correct — it just detects breaches
later. To demonstrate follow-ups on demand, call the endpoint manually with the
command above, or move to a plan supporting frequent crons.

## Live Google workflow

The connection validates OAuth state and PKCE, exchanges the code server-side,
encrypts the refresh token before storing it, and refreshes access before Gmail
or Sheets work. The protected follow-up route loads only the relevant saved
RFQs, checks replies by correlation token, sender and sent time, then makes one
follow-up or records an escalation.

Credential-dependent verification remains outstanding in this repository until a
Google test account is connected. The mocked Google-boundary tests verify
request shape and recovery contracts; before operating on customer data,
complete a real connection / send / reply / Sheet verification in a separate
test account.
