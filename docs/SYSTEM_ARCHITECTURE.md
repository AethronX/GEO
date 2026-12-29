# System Architecture

## Now (exam phase, until 2 Jan 2027) — files + Git
```
source files (uploads, not committed)
   └─► extraction scripts (pdftotext / python-pptx / visual reading)
          └─► question-bank/questions.json  ◄── build_bank.py (single source of truth)
                 ├─► QUESTIONS.md / ANSWERS.md (render_bank.py)
                 └─► adaptive-engine/quiz.py ──► student-profile/attempts.jsonl + state.json
study content: MASTER_STUDY_GUIDE.md · retrieval-sheets/ · mock-exams/ · FINAL_REVISION.md
persistence: every milestone committed + pushed to GitHub (branch claude/clever-rubin-gcpdle)
```
Design choices: plain Markdown/JSON (readable anywhere, diff-able, no server), one JSON bank as the single source, append-only attempt log (never loses history).

## After the exam — platform
| Need | Choice | Reason |
|---|---|---|
| UI (Arabic RTL + English, mobile) | Next.js + TypeScript + Tailwind | RTL support, static export possible, one codebase |
| Data | PostgreSQL (Supabase) | relational schema in DATA_MODEL.md, auth + row-level security for a personal profile |
| Content generation / tutoring | Claude API | question generation **with source citations**, explanation, error diagnosis |
| Hosting | Vercel | zero-ops |
| Import | PDF/PPTX extraction pipeline + OCR (tesseract) for scans | new courses and slides |

Decision rule: start with a static Next.js app reading the JSON files (no DB) → add Supabase only when multi-device sync or multiple users are needed.
