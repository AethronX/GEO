# PROJECT STATUS — Geology Intelligence

_Last updated: 2026-12-29 · Final exam: Sat 2 Jan 2027, 15:00 · Weight 45%_

## 1. Repository
| Item | Status |
|---|---|
| Path | `/home/user/GEO` |
| Remote | `https://github.com/AethronX/GEO` (read access verified; remote was empty) |
| Branch | `claude/clever-rubin-gcpdle` |
| Latest commit / backup | see section 7 (updated at every milestone) |

## 2. Verified accessible files (session upload folder)
| File | Pages/slides | Text extractable | Notes |
|---|---|---|---|
| Course outline (`Google.pdf`) | 9 p | ✅ | Official scope: 13 lecture topics (1–10, 12–14; week 11 = field trip, no Topic 11) |
| `Final_exam_Geology_important_questions.pdf` | 18 p | ✅ (partial overlay) | 51 MCQ + 103 T/F + 42 fill-in; no years; internal duplicates |
| `Geology_MCQ_Final_Complete.pdf` | 6 p | ✅ | ~25 items; numbering gaps; chart for Q14–15 missing |
| `Topic06_Minerals.pptx` | 81 slides | ✅ | Topic 6 |
| `Topic08_Igneous_Rocks.pptx` | 39 slides | ✅ | = Topic 7 in outline |
| `Topic_10_Sedimentary.pptx` | 54 slides | ✅ | = Topic 9 in outline |
| `Topic11_Metamorphic.pptx` | 59 slides | ✅ | = Topic 10 in outline |
| `Lab_06…Lab_10` worksheets | 2–7 p each | ✅ | |
| `Geology_Labs.pdf` | 60 p | ❌ scanned | labs 1–10 solved by a student (errors documented earlier) |
| `Lab_final.pdf` | 10 p | ❌ scanned | sample practical final |
| annotated practical final | 14 p | ⚠️ mostly images | |
| `Geo-final_lab_.pdf` | 4 p | ❌ scanned | handwritten notes |
| `Labs_1-5_and_10_STUDY_GUIDE.pdf` | 56 p | ✅ | generated earlier in this project |
| 10 photos | — | visual | lab trays, worked sheets |

## 3. Missing materials (blockers by topic)
| Priority | Missing | Effect |
|---|---|---|
| 🔴 | Slides / textbook pages for **Topic 8 Volcanoes** | Study guide built from general reference (Tarbuck & Lutgens content), flagged for verification |
| 🔴 | Slides / pages for **Topic 14 Geology of Oman** | Only well-established facts used, flagged |
| 🔴 | Slides / pages for **Topics 12–13 Dating** | Built from Lab 10 + general reference |
| 🟡 | Slides for **Topics 1–5** | Built from practice questions + general reference |
| 🟡 | Midterm sample paper; any dated past finals | No probability estimates possible |
| 🟢 | Textbook sections (Tarbuck & Lutgens 12e) | Would raise confidence for all topics |

## 4. Tools available
pdftotext · pdftoppm · python-pptx · LibreOffice · Node 22 · Chromium/Playwright · Python 3. **No OCR** (tesseract absent) → scanned pages read visually only.

## 5. Immediate blockers
- Missing slides for Topics 1–5, 8, 12, 13, 14 (work continues with flagged general-reference content).
- Push permission: verified at first commit (section 7).

## 6. Execution order
1. Persistence (this file, structure, first push) ✅
2. Course coverage map ✅
3. Question bank from both practice collections (deduplicated, answered, explained) ✅ 222 items / 206 unique
4. Master study guide + retrieval sheets ✅
5. Mock exams 01–02 + answer keys ✅
6. Final revision sheet ✅
7. Adaptive engine (Leitner CLI, attempt log, error categories) ✅
8. Architecture, data model, roadmap ✅ (platform build deferred until after 2 Jan)

## How to study with it
- Read `exam-prep/MASTER_STUDY_GUIDE.md` → test yourself with `exam-prep/retrieval-sheets/` → practise `python3 adaptive-engine/quiz.py` (or `exam-prep/question-bank/QUESTIONS.md`) → mocks → `FINAL_REVISION.md` on exam morning.

## 7. Backup log
| Milestone | Commit | Pushed |
|---|---|---|
| 1 Structure + status | d953ec2 | ✅ verified (`git ls-remote`) |
| 2 Coverage map + question bank | 8695f35 | ✅ verified |
| 3 Study guide + retrieval sheets | 8ce3871 | ✅ verified |
| 4 Mocks + revision + engine + docs | 7494d15 | ✅ verified |

## Milestone — Supabase backend + quality audit (2026-12-29)
- **Database:** Supabase project `geology-intelligence` (ap-south-1), Postgres with RLS on all tables. Seeded with 1024 questions plus answer keys, 13 topics. Answer keys cannot be read by the client.
- **Auth:** email/password (Supabase Auth). A profile is created automatically on signup.
- **QA:** `platform/content/QA_REPORT.md`. 13 items are marked `needs_review` (kept, excluded from formal exams). 436 independent fact families. Bloom distribution is mostly *remember*, which is stated honestly.
- **E2E (local app against the live Supabase DB, Playwright, iPhone 13 + desktop):** 11/11 PASS
  - login
  - lesson read
  - practice
  - immediate same-concept retest
  - persistence after the browser context is closed and reopened
  - analytics
  - mistakes
  - review queue
  - exam with flag + autosave + submit + examiner report
  - desktop
  - no JS errors

  DB check confirmed the rows were written and anonymous reads return 0. The test user was then deleted.
- **Deployment: BLOCKED.** The Vercel connector returns 403 "You don't have permission to create the project" for team `434-s-projects1`. Next action (user): import `AethronX/GEO` in Vercel with Root Directory `platform` and set the env vars `NEXT_PUBLIC_SUPABASE_URL` and `NEXT_PUBLIC_SUPABASE_PUBLISHABLE_KEY` (publishable key only).
