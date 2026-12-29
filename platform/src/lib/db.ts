// Persistence layer. Uses PostgreSQL (e.g. Supabase) when DATABASE_URL is set, otherwise a local SQLite file.
// Both are real databases; nothing is stored only in the browser.
import path from 'node:path';
import fs from 'node:fs';

type Row = Record<string, any>;
interface Driver { all(sql: string, p?: any[]): Promise<Row[]>; run(sql: string, p?: any[]): Promise<void>; }

const SCHEMA = [
  `CREATE TABLE IF NOT EXISTS attempts (id INTEGER PRIMARY KEY, qid TEXT NOT NULL, topic INTEGER NOT NULL, qtype TEXT NOT NULL,
     ts BIGINT NOT NULL, given TEXT, correct INTEGER NOT NULL, seconds REAL, confidence INTEGER, error TEXT, mode TEXT, exam_id TEXT)`,
  `CREATE TABLE IF NOT EXISTS review_state (qid TEXT PRIMARY KEY, topic INTEGER NOT NULL, box INTEGER NOT NULL, seen INTEGER NOT NULL,
     wrong INTEGER NOT NULL, next_due BIGINT NOT NULL, last_ts BIGINT NOT NULL)`,
  `CREATE TABLE IF NOT EXISTS exams (id TEXT PRIMARY KEY, started BIGINT NOT NULL, finished BIGINT, minutes INTEGER, topics TEXT,
     total INTEGER, score REAL, qids TEXT)`,
  `CREATE TABLE IF NOT EXISTS lesson_progress (topic INTEGER PRIMARY KEY, read_ts BIGINT, retrieval_score INTEGER)`,
  `CREATE TABLE IF NOT EXISTS profile (id INTEGER PRIMARY KEY, name TEXT, exam_ts BIGINT)`,
];

function pgDriver(url: string): Driver {
  // eslint-disable-next-line @typescript-eslint/no-var-requires
  const { Pool } = require('pg');
  const pool = new Pool({ connectionString: url, ssl: url.includes('localhost') ? false : { rejectUnauthorized: false }, max: 3 });
  const conv = (s: string) => { let i = 0; return s.replace(/\?/g, () => `$${++i}`).replace('INTEGER PRIMARY KEY, qid', 'BIGSERIAL PRIMARY KEY, qid'); };
  return {
    async all(sql, p = []) { return (await pool.query(conv(sql), p)).rows; },
    async run(sql, p = []) { await pool.query(conv(sql), p); },
  };
}

function sqliteDriver(): Driver {
  // eslint-disable-next-line @typescript-eslint/no-var-requires
  const { DatabaseSync } = require('node:sqlite');
  const dir = process.env.SQLITE_DIR || path.join(process.cwd(), 'data');
  fs.mkdirSync(dir, { recursive: true });
  const db = new DatabaseSync(path.join(dir, 'geo.db'));
  return {
    async all(sql, p = []) { return db.prepare(sql).all(...p) as Row[]; },
    async run(sql, p = []) { db.prepare(sql).run(...p); },
  };
}

let ready: Promise<Driver> | null = null;
export function db(): Promise<Driver> {
  if (!ready) ready = (async () => {
    const d = process.env.DATABASE_URL ? pgDriver(process.env.DATABASE_URL) : sqliteDriver();
    for (const s of SCHEMA) await d.run(s);
    const p = await d.all('SELECT id FROM profile WHERE id = 1');
    if (!p.length) await d.run('INSERT INTO profile (id, name, exam_ts) VALUES (1, ?, ?)', ['Student', Date.parse('2027-01-02T15:00:00+04:00')]);
    return d;
  })();
  return ready;
}
export const backend = () => (process.env.DATABASE_URL ? 'PostgreSQL' : 'SQLite (local file)');
