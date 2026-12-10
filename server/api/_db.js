// Database access. On Vercel: Neon over HTTP (DATABASE_URL). In tests: a PGlite instance set with setDb().
let impl = null;
function setDb(fn) { impl = fn; }
async function q(text, params = []) {
  if (!impl) {
    const { neon } = require('@neondatabase/serverless');
    const sql = neon(process.env.DATABASE_URL);
    // driver 0.10 takes (text, params) directly; 1.x moved that to sql.query
    impl = async (t, p) => (typeof sql.query === 'function' ? sql.query(t, p) : sql(t, p));
  }
  const r = await impl(text, params);
  return Array.isArray(r) ? r : (r.rows || []);
}
const SCHEMA = `
create table if not exists settings (k text primary key, v jsonb not null);
create table if not exists requests (id serial primary key, code text unique not null, name text not null, contact text not null,
  email text, country text, board text not null, stage int not null, status text not null default 'pending', note text,
  username text, created_at timestamptz not null default now(), decided_at timestamptz);
create table if not exists users (id serial primary key, username text unique not null, pass_hash text not null, salt text not null,
  name text not null, contact text, email text, country text, board text not null, stage int not null,
  expires_at timestamptz not null, disabled boolean not null default false, must_change boolean not null default true,
  token_hash text, device text, created_at timestamptz not null default now(), last_seen timestamptz);
create table if not exists progress (user_id int primary key references users(id) on delete cascade, data jsonb not null, updated_at timestamptz not null default now());
create table if not exists reports (id serial primary key, user_id int, stage int, subject text, qid text, text text not null,
  resolved boolean not null default false, created_at timestamptz not null default now());
create table if not exists attempts (k text primary key, n int not null, since timestamptz not null);
create index if not exists requests_status on requests(status);
alter table users add column if not exists device_id text;
`;
let ready = false;
async function init() {
  if (ready) return;
  for (const s of SCHEMA.split(';').map(x => x.trim()).filter(Boolean)) await q(s);
  ready = true;
}
function reset() { ready = false; }
module.exports = { q, init, setDb, reset };
