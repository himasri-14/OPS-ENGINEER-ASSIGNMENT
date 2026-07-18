import { createClient, type Client, type InValue } from "@libsql/client";

/**
 * libSQL-backed replacement for the Cloudflare D1 binding.
 *
 * The rest of the app was written against D1's prepare/bind/run/first/all
 * surface, so this exposes the same shape. Keeping the shim means the schema in
 * db/schema.ts and every query in lib/ and app/api/ stay byte-for-byte the same
 * across local SQLite files and hosted Turso.
 */

let client: Client | undefined;

function connect(): Client {
  if (client) return client;
  const url = process.env.DATABASE_URL;
  if (!url) throw new Error("DATABASE_URL is not configured");
  // A file: URL needs no token; Turso rejects the request without one.
  client = createClient({ url, authToken: process.env.DATABASE_AUTH_TOKEN });
  return client;
}

// D1 accepts undefined for unset columns; libSQL only accepts null.
const toArgs = (args: unknown[]): InValue[] =>
  args.map((value) => (value === undefined ? null : (value as InValue)));

// libSQL rows are array-like and carry numeric keys alongside column names,
// which would leak into any JSON response. Rebuild them as plain objects.
const toPlain = <T>(columns: string[], row: unknown[]): T =>
  Object.fromEntries(columns.map((column, index) => [column, row[index]])) as T;

class Statement {
  constructor(
    readonly sql: string,
    readonly args: InValue[] = [],
  ) {}

  bind(...args: unknown[]) {
    return new Statement(this.sql, toArgs(args));
  }

  async run() {
    const result = await connect().execute({ sql: this.sql, args: this.args });
    return { success: true, meta: { changes: result.rowsAffected } };
  }

  async first<T = Record<string, unknown>>(): Promise<T | null> {
    const result = await connect().execute({ sql: this.sql, args: this.args });
    const row = result.rows[0];
    return row ? toPlain<T>(result.columns, row as unknown as unknown[]) : null;
  }

  async all<T = Record<string, unknown>>() {
    const result = await connect().execute({ sql: this.sql, args: this.args });
    return {
      success: true,
      results: result.rows.map((row) =>
        toPlain<T>(result.columns, row as unknown as unknown[]),
      ),
    };
  }
}

export const database = {
  prepare: (sql: string) => new Statement(sql),
  batch: (statements: Statement[]) =>
    connect().batch(
      statements.map(({ sql, args }) => ({ sql, args })),
      "write",
    ),
};

export type Database = typeof database;
