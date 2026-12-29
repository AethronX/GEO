// One-time content seeding through a token-protected RPC (token read from a local file, never committed).
import fs from 'node:fs';
const env = Object.fromEntries(fs.readFileSync('.env.local', 'utf8').trim().split('\n').map(l => l.split('=')));
const tok = fs.readFileSync(process.argv[2], 'utf8').trim();
const topics = JSON.parse(fs.readFileSync('content/topics.json', 'utf8'));
const qs = JSON.parse(fs.readFileSync('content/questions.json', 'utf8'));
for (let i = 0; i < qs.length; i += 300) {
  const r = await fetch(env.NEXT_PUBLIC_SUPABASE_URL + '/rest/v1/rpc/seed_content', { method: 'POST',
    headers: { apikey: env.NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY, 'Content-Type': 'application/json' },
    body: JSON.stringify({ tok, course: { id: 'ERSC2101', code: 'ERSC 2101', title: 'Introduction to Geology I' }, tps: topics, qs: qs.slice(i, i + 300) }) });
  console.log(i, r.status, (await r.text()).slice(0, 120));
}
