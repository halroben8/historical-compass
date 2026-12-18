# Historical Compass

A political-compass-style quiz app: pick a 30, 60, or 120 question test, get
placed by your political leanings, and get matched to the historical figure(s)
closest to you — overall and per category — with the reasons why.

**Status:** design + scoring prototype (December 2026). No app build yet.

## What's here

- `DESIGN.md` — the full design: concept, categories, the 30 questions, the
  roster, the matching method, and the sanity-test results.
- `score_matrix.py` — every roster figure scored against the same 30 core
  questions (from their documented record), plus test profiles that verify the
  matching lands sensibly. Run it to regenerate the CSV and re-run the tests.
- `figure_scores.csv` — the core scoring matrix as data (27 figures × 30 questions).
- `questions_extended.py` + `ext_scores_1/2/3.py` — the extra 90 questions
  (Blocks B and C) and every figure's scores on them, extending the bank to
  120 questions for the 60 and 120 question tests.
- `index.html` — the playable quiz (built by `build_quiz.py` from
  `quiz_template.html`); also live on GitHub Pages.
- `assets/portraits/` — cartoon-style portraits for each figure (for result
  cards in the app).

## How matching works

1. The user answers 30 statements (Strongly Agree → Strongly Disagree).
2. Every figure has answered the same 30 statements, scored from their
   documented record on a −2…+2 scale.
3. The app measures distance per category and overall, and reports:
   - the closest **ideology** label,
   - the closest **historical figure** overall and per category,
   - and **why** — match percentage, the strongest shared positions, and one
     notable difference. No match is shown without its reasons.

Categories: Economics · Social & Rights · Environment & Land ·
Government & Authority · World & Nation · plus Best Overall.
