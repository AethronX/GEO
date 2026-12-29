# Supabase (project `geology-intelligence`, ref vzdncmjbauhdrneksghe, region ap-south-1)
Migrations applied (via Supabase MCP): `init_schema`, `intelligence_fields`. A temporary token-protected `seed_content` function loaded the 1024 questions and was **dropped** afterwards.

Security model
- Row Level Security on every table.
- `attempts`, `review_state`, `exams`, `lesson_progress`, `profiles`: each user reads/writes only rows where `user_id = auth.uid()`.
- `questions`, `topics`, `courses`: read-only for signed-in users.
- `question_keys` (answers, explanations, rubrics): RLS on with **no policies**, so the browser can never read answer keys. Grading runs on the server.
- Only the publishable key is used (`NEXT_PUBLIC_SUPABASE_URL`, `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY`, set as Vercel env vars, never committed). No service-role key is used anywhere.
