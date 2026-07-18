export const schemaStatements = [
  `CREATE TABLE IF NOT EXISTS google_connections (id TEXT PRIMARY KEY, owner_email TEXT NOT NULL, encrypted_refresh_token TEXT NOT NULL, tracker_id TEXT, created_at TEXT NOT NULL, updated_at TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS oauth_states (state TEXT PRIMARY KEY, code_verifier TEXT NOT NULL, return_to TEXT NOT NULL, expires_at TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS moves (id TEXT PRIMARY KEY, connection_id TEXT NOT NULL, brief_json TEXT NOT NULL, selected_vendor_ids TEXT NOT NULL, created_at TEXT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS rfq_automation_metadata (rfq_id TEXT PRIMARY KEY, connection_id TEXT NOT NULL, idempotency_key TEXT NOT NULL UNIQUE, state TEXT NOT NULL, vendor_email TEXT NOT NULL, token TEXT NOT NULL, sent_at TEXT, response_deadline TEXT NOT NULL, final_deadline TEXT NOT NULL, gmail_thread_id TEXT, sheet_row_key TEXT, follow_up_sent_at TEXT, sheet_sync_pending INTEGER NOT NULL DEFAULT 0, updated_at TEXT NOT NULL)`
];
