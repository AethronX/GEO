# Geology Intelligence — ERSC 2101 web app
Next.js 15 · TypeScript · Tailwind 4 · PostgreSQL (Supabase) or SQLite.

```bash
npm install
npm run build && npm start        # http://localhost:3000
```
- No `DATABASE_URL` → data in `data/geo.db` (SQLite file, persistent on that machine).
- `DATABASE_URL=postgres://…` → PostgreSQL (needed for Vercel; tables are created automatically).
- Content: `npm run content` rebuilds `content/*.json` from `../exam-prep` + `content/facts.txt`.
