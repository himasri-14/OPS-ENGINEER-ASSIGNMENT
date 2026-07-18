import { schemaStatements } from "../db/schema";
import { database, type Database } from "./db";

type Runtime = { DB: Database; GOOGLE_CLIENT_ID: string; GOOGLE_CLIENT_SECRET: string; GOOGLE_REDIRECT_URI: string; TOKEN_ENCRYPTION_KEY_BASE64: string; SCHEDULER_SECRET: string };
// Worker bindings and env vars arrived as one object under Cloudflare; on
// Vercel the database is a module import and the rest comes from process.env.
const runtime = () => ({ ...process.env, DB: database }) as unknown as Runtime;
export async function ensureSchema() { const db=runtime().DB; await db.batch(schemaStatements.map(sql=>db.prepare(sql))); }
export async function saveOAuthState(state:string, verifier:string, returnTo:string) { await ensureSchema(); await runtime().DB.prepare("INSERT INTO oauth_states(state, code_verifier, return_to, expires_at) VALUES(?,?,?,?)").bind(state,verifier,returnTo,new Date(Date.now()+600000).toISOString()).run(); }
export async function consumeOAuthState(state:string) { await ensureSchema(); const db=runtime().DB; const row=await db.prepare("SELECT code_verifier, return_to, expires_at FROM oauth_states WHERE state=?").bind(state).first<{code_verifier:string;return_to:string;expires_at:string}>(); await db.prepare("DELETE FROM oauth_states WHERE state=?").bind(state).run(); if(!row || row.expires_at < new Date().toISOString()) throw new Error("Google connection link expired. Start again."); return row; }
export async function saveConnection(id:string,email:string,encrypted:string) { await ensureSchema(); const now=new Date().toISOString(); await runtime().DB.prepare("INSERT INTO google_connections(id,owner_email,encrypted_refresh_token,created_at,updated_at) VALUES(?,?,?,?,?) ON CONFLICT(id) DO UPDATE SET owner_email=excluded.owner_email, encrypted_refresh_token=excluded.encrypted_refresh_token, updated_at=excluded.updated_at").bind(id,email,encrypted,now,now).run(); }
// Reconnecting must not orphan the tracker: the same Google account has to land
// back on its existing connection row rather than a fresh one with a null tracker_id.
// Rows created before this fix may already be duplicated for one account, so the
// lookup prefers a connection that owns a tracker and falls back to the earliest.
export async function connectionByEmail(email:string) { await ensureSchema(); return runtime().DB.prepare("SELECT id FROM google_connections WHERE owner_email=? ORDER BY tracker_id IS NULL, created_at LIMIT 1").bind(email).first<{id:string}>(); }
export async function connection(id:string) { await ensureSchema(); return runtime().DB.prepare("SELECT id,owner_email,encrypted_refresh_token,tracker_id FROM google_connections WHERE id=?").bind(id).first<{id:string;owner_email:string;encrypted_refresh_token:string;tracker_id:string|null}>(); }
export async function setTracker(id:string,tracker:string) { await runtime().DB.prepare("UPDATE google_connections SET tracker_id=?,updated_at=? WHERE id=?").bind(tracker,new Date().toISOString(),id).run(); }
export async function dueRfqs() { await ensureSchema(); return runtime().DB.prepare("SELECT * FROM rfq_automation_metadata WHERE state IN ('Sent','Follow-up sent')").all(); }
export { runtime };
