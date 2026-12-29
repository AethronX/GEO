# Data Model

## Question (`exam-prep/question-bank/questions.json`)
| field | type | notes |
|---|---|---|
| id | string | `A-M01` (source A MCQ), `A-T001` (T/F), `A-F01` (fill), `B-14`; generated items will use `G-<topic>-<n>` |
| topic / topic_title | int / string | official outline numbering (1–10, 12–14) |
| type | enum | mcq · multi · tf · fill (future: label · match · sketch · short) |
| difficulty | 1–3 | |
| q, options, answer | | answer = letter(s), T/F, or text |
| why, trap | string | explanation + common misconception |
| src | string | page/question reference in the original source |
| dup_of | id/null | duplicates kept for provenance, skipped in practice |
| flags | string | corrupted / ambiguous / missing-diagram notes |
| conf | high · medium · low | evidence confidence |
| origin | (future) source · generated | generated items never presented as past-exam items |

## Attempt (`student-profile/attempts.jsonl`, append-only)
`qid, ts, given, correct_answer, correct, seconds, confidence(1–3), error, topic, difficulty`
Error categories: knowledge_gap · misunderstanding · concept_confusion · misread_question · careless · diagram_interpretation · weak_memorization · uncertain.

## Scheduling state (`student-profile/state.json`)
`{qid: {box 1–5, seen, wrong, next_due (unix)}}` — Leitner intervals 0/1/2/4/8 days. Wrong → box 1; correct+sure → +1 box; correct+unsure → stay.
Why Leitner: explainable, needs no training data. Replace with SM-2/FSRS only after ≥ 500 attempts show the simple model mis-schedules.

## Future relational schema (PostgreSQL)
`courses(id, code, title)` · `topics(id, course_id, number, title)` · `sources(id, course_id, kind, title, pages, extractable)` ·
`concepts(id, topic_id, name_en, name_ar, definition)` · `concept_edges(from_id, to_id, relation)` (knowledge graph) ·
`questions(id, topic_id, type, difficulty, body jsonb, answer jsonb, explanation, source_id, source_ref, origin, confidence)` ·
`question_concepts(question_id, concept_id)` · `students(id, name)` · `attempts(id, student_id, question_id, ts, given, correct, seconds, confidence, error_category)` ·
`review_state(student_id, question_id, box, next_due)` · `mastery(student_id, concept_id, score, updated_at)`.
