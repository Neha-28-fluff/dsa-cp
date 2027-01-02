# dsa-cp — 0x3F catalog sprint (B mapping)

Goal 1 workspace: **EndlessCheng / 0x3F LeetCode problem lists** — trimmed to a
**topic-block foundation slice** for thinking-first practice (220 new + 17 kept done + 12 CP).
Full 2,878-question catalog is kept as backlog. Deadline: **5 months (2026-12-21 → 2027-05-21)**.
Base daily: **Mon–Sat = 2 new questions** from the current topic block + all
confidence-due revisions; **Sunday = 1 CP + weekly review questions + all
confidence-due revisions** (no new DSA). Stretch is opt-in.

```
dsa/                 # problem files by 0x3F topic folder (id = lc-<num> etc.)
cp/                  # CSES / Codeforces
tracker.csv          # source of truth: 249 active rows (220 new + 17 done + 12 CP)
questions.txt        # active trimmed plan with English titles + LeetCode links
catalog-full.txt     # full 2,878-question backlog with links
questions.csv        # full catalog machine-readable + active flag
catalog-counts.md    # active vs full counts table
curriculum.md        # the 5-month plan + feasibility math
patterns.md          # 97-subtopic dashboard (done/total + status)
review.md            # concept quizzes + contest mistakes
reserve.md           # curated extras, only when a pattern is shaky
notes/               # atomic durable notes (my words)
progress/            # session logs
today.md             # generated daily plan
tools/plan.py        # today / prep / log / status / due / sprint / off / skip
archive/             # old workbooks (untracked)
```

## Schedule (changed 2026-12-21)

- **Mon–Sat:** current topic block — **2 fresh** questions/day (max 1 Easy/day; Easy is skipped for the next Medium) + **all confidence-due revisions**.
- **Sun:** **1 CSES/CP problem + weekly review questions + all confidence-due revisions** — no new DSA fresh.
- **Revisions run daily** by confidence due date (shaky first, then oldest), including Sunday.
- **Topic blocks:** 2 weeks each by default; DP 4 weeks, Graph and Data Structures
  3 weeks, smaller topics 1 week (see `curriculum.md`).
- **Sunday from 2026-12-27:** CP + review day (1 CSES + weekly review questions + due revisions; no new DSA).
- **Revision schema unchanged:** `1→1d, 2→3d, 3→7d, 4→14d, 5→30d`; shaky `1→1d, 2→2d`.
  `log` reschedules exactly as before; due items are served **daily**.

## "todays ques"

When I say **"todays ques"**, run:

```bash
python3 tools/plan.py prep
```

It writes `today.md`, creates any missing topic folders and template problem
files for today's fresh + revision questions, and prints the list of links +
file paths. **Always include links for revision questions too** (not just
fresh) in the reply. Then I solve from those links and log with `plan.py log`.

## Weekly review

Every Sunday, `weekly` analyzes confidence by pattern for the week and writes
`progress/weekly-YYYY-Www.md`. It lists patterns as **shaky** (avg < 3),
**average** (avg 3–3.9) or **strong** (avg >= 4), shows this week's refreshed
confidence next to the all-time average, and recommends new catalog questions
for shaky/average patterns.

```bash
python3 tools/plan.py weekly                 # print + save this week's review
python3 tools/plan.py weekly --add           # also queue recommendations (slot=weekly)
python3 tools/plan.py weekly --limit 12      # analyze more patterns
python3 tools/plan.py weekly --per-pattern 3 # 3 recommendations per pattern
```

Starting **Sunday 2027-01-03**, Sunday `prep` ("todays ques") auto-saves the
weekly report, queues the top 6 recommendations for shaky/average patterns
(`slot=weekly`), and includes them in `today.md` alongside CP + due revisions.

## Daily

```bash
python3 tools/plan.py today                  # write + print today.md
python3 tools/plan.py log <id> <1-5> <min>   # after each attempt
python3 tools/plan.py status                 # counts + pace
python3 tools/plan.py today --fresh 2        # stretch: extra fresh question(s)
python3 tools/plan.py today --revision 1     # stretch: next revision item(s)
python3 tools/plan.py today --stretch        # stretch: 1 extra fresh + 1 revision
python3 tools/plan.py skip <id>              # skip a premium/low-value question
```

## File header (write before coding, not after)

```python
# Problem: <name> | Source: <LC/CSES> | Pattern: <topic / subtopic>
# Solved: YYYY-MM-DD | Confidence: <1-5> | Time: <min>
#
# MY INSIGHT (my words, 1-2 lines):
# Complexity: O(...) time, O(...) space
#
# REMEMBER (added after review):
# - ...
```

`MY INSIGHT` is mandatory. Accepted code with no insight is not revision material.
