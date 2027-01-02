#!/usr/bin/env python3
"""Daily planner for the A2Z + CP plan.

  python3 tools/plan.py today              # write today.md (1 fresh + all due revisions)
  python3 tools/plan.py today --fresh 2    # stretch: add extra fresh question(s)
  python3 tools/plan.py today --revision 1 # stretch: add next revision item(s)
  python3 tools/plan.py log ID CONF [MIN]  # first solve OR revision, reschedules
  python3 tools/plan.py status             # counts + what is due
  python3 tools/plan.py due                # revision queue, oldest first
  python3 tools/plan.py skip ID            # remove a problem from the queue
  python3 tools/plan.py sprint YYYY-MM-DD  # 4-month mode: daily confidence revision
  python3 tools/plan.py sprint off         # back to the normal load
  python3 tools/plan.py exam YYYY-MM-DD    # 1 problem + 1 revision/day until then
  python3 tools/plan.py weekly             # weekly confidence/pattern review + new questions
  python3 tools/plan.py weekly --add       # also queue recommended questions into tracker.csv

Row order in tracker.csv is the queue order. Confidence anchors:
  5 cold + optimal, 4 one bug, 3 needed a hint, 2 needed the idea, 1 could not solve.
Revision base intervals (days): 1->1, 2->3, 3->7, 4->14, 5->30.
"""

import csv
import os
import sys
from collections import Counter, defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKER = ROOT / "tracker.csv"
TODAY = ROOT / "today.md"
EXAM_FILE = ROOT / ".exam-mode"
SPRINT_FILE = ROOT / ".sprint-mode"
CATALOG = ROOT / "questions.csv"
PROGRESS = ROOT / "progress"

# Sundays from this date: the fresh slot is one CSES/CP problem instead of DSA.
CP_SUNDAY_START = date(2026, 12, 27)
# Weekly confidence/pattern review auto-runs on Sundays from this date.
WEEKLY_START = date(2027, 1, 3)
# How many weekly-review recommendations to surface in a Sunday plan.
WEEKLY_SUNDAY_N = 6

BASE = {1: 1, 2: 3, 3: 7, 4: 14, 5: 30}
SHAKY_BASE = {1: 1, 2: 2}

# weekday (Mon=0): (fresh dsa, cp, revision cap)
DAY_PLAN = {
    0: (2, 0, 2),
    1: (2, 1, 1),
    2: (2, 0, 2),
    3: (2, 1, 1),
    4: (0, 0, 0),  # Friday off
    5: (1, 0, 1),
    6: (0, 1, 1),
}

# Exam mode: habit maintenance only, every day, no CP, no contest.
DAY_PLAN_EXAM = (1, 0, 1)


def today():
    """Today, overridable with PLAN_DATE=YYYY-MM-DD (for previews)."""
    return date.fromisoformat(os.environ["PLAN_DATE"]) if os.environ.get("PLAN_DATE") else date.today()


def exam_mode(day):
    """True while .exam-mode holds an end date >= day."""
    if not EXAM_FILE.exists():
        return False
    end = EXAM_FILE.read_text().strip()
    return bool(end) and day.isoformat() <= end


def sprint_cfg():
    """Read .sprint-mode: `start DATE`, `end DATE`, `off DATE` (repeatable)."""
    cfg = {"start": None, "end": None, "off": set()}
    if not SPRINT_FILE.exists():
        return cfg
    for line in SPRINT_FILE.read_text().splitlines():
        parts = line.split()
        if len(parts) != 2:
            continue
        key, val = parts
        try:
            d = date.fromisoformat(val)
        except ValueError:
            continue
        if key == "off":
            cfg["off"].add(d)
        elif key in ("start", "end"):
            cfg[key] = d
    return cfg


def sprint_mode(day):
    """True inside the sprint window (1 fresh daily + confidence-due revisions)."""
    cfg = sprint_cfg()
    start = cfg["start"] or cfg["end"]
    return bool(start and cfg["end"]) and start <= day <= cfg["end"]

FIELDS = [
    "id", "topic", "pattern", "track", "problem", "source", "url",
    "difficulty", "status", "confidence", "solved_on", "last_revised",
    "next_revision", "time_min", "file", "slot", "subtopic", "lc_id",
]

# Topic -> folder under dsa/ (matches the existing layout)
TOPIC_DIR = {
    "Arrays": "array",
    "Hashing": "hashing",
    "Sorting": "sorting",
    "Binary Search": "binary search",
    "Stacks & Queues": "stacks and queues",
    "Strings": "strings",
    "Recursion": "recursion",
    "Linked List": "linked-list",
    "Bit Manipulation": "bit-manipulation",
    "Sliding Window": "sliding-window",
    "Two Pointers": "two-pointers",
    "Binary Trees": "binary-trees",
    "Binary Search Trees": "binary-search-trees",
    "Heaps": "heaps",
    "Graphs": "graphs",
    "Greedy": "greedy",
}

TEMPLATE = """# Problem: {problem} | Source: {source} | Pattern: {topic} / {pattern}
# Solved: YYYY-MM-DD | Confidence: <1-5> | Time: <min>
#
# MY INSIGHT (my words, 1-2 lines):
# Complexity: O(...) time, O(...) space
#
# REMEMBER (added after review):
# - ...


class Solution:
    pass
"""


def target_rel(row):
    """Relative file path for a tracker row, normalized into its topic folder."""
    f = (row.get("file") or "").strip()
    prefix = "~/learn/goals/dsa-cp/"
    rel = f[len(prefix):] if f.startswith(prefix) else f
    parts = Path(rel).parts if rel else ()
    if len(parts) >= 2 and parts[0] in ("dsa", "cp"):
        base, rest = parts[0], parts[1:]
    else:
        base, rest = ("cp" if row["track"] == "cp" else "dsa"), parts
    name = rest[-1] if rest else row["id"] + ".py"
    if len(rest) > 1:
        return Path(base, *rest)
    if row["track"] == "cp":
        slug = "sorting"
    else:
        slug = TOPIC_DIR.get(row["topic"], row["topic"].lower().replace(" & ", "-").replace(" ", "-"))
    return Path(base) / slug / name


def load():
    with TRACKER.open(newline="") as f:
        return list(csv.DictReader(f))


def save(rows):
    with TRACKER.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(rows)


def is_due(row, day):
    nr = row.get("next_revision") or ""
    return row["status"] in ("done", "shaky") and nr and nr <= day.isoformat()


def contest_week(day):
    return day.isocalendar()[1] % 2 == 0


def pick(rows, track, n, status="todo", slot=None):
    res = [r for r in rows if r["track"] == track and r["status"] == status
           and (slot is None or (r.get("slot") or "weekday") == slot)]
    return res[:n]


def pick_fresh(rows, n, slot=None, exclude=None, max_easy=1):
    """Pick fresh DSA questions in queue order, but cap Easy at max_easy/day.

    If the queue would give multiple Easy questions, later Easy ones are
    skipped in favour of the next Medium/Hard question (same queue order).
    If there aren't enough non-Easy candidates, skipped Easy ones fill the gap.
    """
    if n <= 0:
        return []
    exclude = exclude or set()
    pool = [r for r in rows if r["track"] == "dsa" and r["status"] == "todo"
            and r["id"] not in exclude
            and (slot is None or (r.get("slot") or "weekday") == slot)]
    chosen, deferred_easy, easy_count = [], [], 0
    for r in pool:
        if len(chosen) >= n:
            break
        if r.get("difficulty") == "Easy" and easy_count >= max_easy:
            deferred_easy.append(r)
            continue
        chosen.append(r)
        if r.get("difficulty") == "Easy":
            easy_count += 1
    for r in deferred_easy:
        if len(chosen) >= n:
            break
        chosen.append(r)
    return chosen


def cmd_today(extra_fresh=0, extra_rev=0):
    rows = load()
    day = today()
    exam = exam_mode(day)
    sprint = sprint_mode(day)
    sprint_rest = False
    weekday = day.weekday() < 5
    sunday = day.weekday() == 6
    study_day = not sunday   # Mon-Sat
    if exam:
        fresh_n, cp_n, rev_cap = DAY_PLAN_EXAM
    elif sprint:
        cfg = sprint_cfg()
        sprint_rest = day in cfg["off"]
        cp_todo = any(r["track"] == "cp" and r["status"] == "todo" for r in rows)
        if sprint_rest:
            fresh_n, cp_n, rev_cap = 0, 0, 0
        elif study_day:
            # Mon-Sat: 2 fresh from current topic block + all confidence-due revisions.
            fresh_n, cp_n, rev_cap = 2, 0, len(rows)
        elif day >= CP_SUNDAY_START:
            # Sunday: no new DSA; 1 CP + weekly review recs + all due revisions.
            fresh_n, cp_n, rev_cap = 0, (1 if cp_todo else 0), len(rows)
            if day >= WEEKLY_START:
                cmd_weekly(args=["--add"], quiet=True, write=True, day=day,
                           add_limit=WEEKLY_SUNDAY_N)
                rows = load()
        else:
            # Sunday before CP start: rest only.
            fresh_n, cp_n, rev_cap = 0, 0, 0
    else:
        fresh_n, cp_n, rev_cap = DAY_PLAN[day.weekday()]
    log = "python3 tools/plan.py log {id} <1-5> <minutes>"

    lines = [f"# Today — {day.strftime('%a %Y-%m-%d')}", ""]

    if exam:
        lines += [f"**Exam mode** (until {EXAM_FILE.read_text().strip()}) — "
                  "1 problem + 1 revision, ~45 min. Habit, not volume.", ""]
    elif sprint:
        cfg = sprint_cfg()
        day_kind = ("Mon-Sat: 2 new + confidence-due revisions" if study_day
                    else "Sunday: CP + weekly review + confidence-due revisions")
        lines += [f"**Sprint mode** (until {cfg['end']}) — {day_kind}. "
                  "Revision intervals unchanged; stretch on request.", ""]
        if sunday:
            lines += ["**Sunday = CP + review day** — one CSES problem, "
                      "weekly review questions, and all due revisions. No new DSA.", ""]

    if (day.weekday() == 4 and not exam and not sprint) or sprint_rest:
        why = "Friday" if day.weekday() == 4 else "Off-list day"
        lines += [f"**{why} — rest day.** No DSA, no CP, no revision.", ""]
        TODAY.write_text("\n".join(lines))
        print("\n".join(lines))
        return

    if sprint:
        fresh = pick_fresh(rows, fresh_n, slot="weekday")
    else:
        fresh = pick_fresh(rows, fresh_n)
    cps = pick(rows, "cp", cp_n)
    due = [r for r in rows if is_due(r, day)]
    if sprint:   # triage: shaky first, then oldest; confidence-due revisions run daily
        due.sort(key=lambda r: (int(r["confidence"] or 9), r["next_revision"]))
        rev = due[:rev_cap]
    else:
        due.sort(key=lambda r: r["next_revision"])
        rev = due[:rev_cap]
    # legacy deferred rows (if any remain)
    deferred = [r for r in rows if r["track"] == "dsa" and r["status"] == "deferred"]
    if sprint and day.weekday() == 5 and deferred and fresh_n:
        fresh = deferred[:fresh_n]

    sat_contest = day.weekday() == 5 and contest_week(day) and not exam and not sprint
    if sat_contest:
        fresh = []

    focus = []
    for r in fresh:
        if r["topic"] not in focus:
            focus.append(r["topic"])
    for r in cps:
        label = f"CP / {r['pattern']}"
        if label not in focus:
            focus.append(label)
    lines.append("Focus: " + (" + ".join(focus) if focus else "—"))
    if sprint and fresh:
        t = fresh[0]["topic"]
        left = sum(1 for r in rows if r["track"] == "dsa" and r["topic"] == t
                   and r["status"] in ("todo", "shaky"))
        total = sum(1 for r in rows if r["track"] == "dsa" and r["topic"] == t)
        done = total - left
        lines.append(f"Topic progress: **{t} {done}/{total}** · queue {sum(1 for r in rows if r['status']=='todo' and r['track']=='dsa')} fresh left")
    elif sprint and cps:
        left = sum(1 for r in rows if r["track"] == "cp"
                   and r["status"] in ("todo", "shaky"))
        total = sum(1 for r in rows if r["track"] == "cp")
        done = total - left
        lines.append(f"Topic progress: **CP {done}/{total}** · queue {sum(1 for r in rows if r['status']=='todo' and r['track']=='cp')} CP left")
    lines.append("")

    # ---- Section 1 ----
    lines += ["## 1. CP" if (sprint and sunday) else "## 1. Fresh", ""]
    if sat_contest:
        lines += [
            "**Contest day.** Virtual Div 3/4, ~90 min. Max **1 upsolve**,",
            "and write the mistake in `review.md`.",
            "",
        ]
    if not fresh and not cps and not sat_contest:
        if sprint and not weekday:
            lines += ["_Weekend revision day — no new problem. Re-solve the due items below._", ""]
        else:
            lines += ["_Queue empty — add the next block to tracker.csv._", ""]
    for i, r in enumerate(fresh, 1):
        lines.append(
            f"{i}. [ ] **{r['problem']}** — {r['source']} · {r['difficulty']} · "
            f"{r['topic']} / {r['pattern']}"
        )
        lines.append(f"   - {r['url']}")
        lines.append(
            f"   - file: `{r['file'] or '~/learn/goals/dsa-cp/dsa/' + r['id'] + '.py'}` · log: `{log.format(id=r['id'])}`"
        )
    if cps:
        if not (sprint and sunday):
            lines.append("")
            lines.append("**CP**")
        for r in cps:
            lines.append(
                f"- [ ] **{r['problem']}** — {r['source']} · {r['difficulty']} · {r['pattern']}"
            )
            lines.append(f"  - {r['url']}")
            lines.append(
                f"  - file: `{r['file'] or '~/learn/goals/dsa-cp/cp/' + r['id'] + '.py'}` · log: `{log.format(id=r['id'])}`"
            )
    if not cps:
        lines.append("")
        if exam:
            lines.append("_CP paused for exams._")
        elif sprint:
            if day.weekday() == 6 and day < CP_SUNDAY_START:
                lines.append(f"_CP runs every Sunday from {CP_SUNDAY_START.isoformat()} (one CSES in the fresh slot)._")
            else:
                lines.append("_CP runs every Sunday (one CSES per Sunday)._")
        else:
            lines.append("_CP runs Tue / Thu / Sun._")
    lines.append("")

    # ---- Section 2 ----
    rev_head = ("## 2. Revision — confidence-due (re-solve from scratch)"
                if sprint else "## 2. Revision (re-solve from scratch, max 15 min)")
    lines += [rev_head, ""]
    if not rev:
        lines += ["_Nothing due today — confidence intervals reschedule automatically._"]
    for r in rev:
        if r["status"] == "deferred":
            lines.append(
                f"- [ ] **{r['problem']}** — new Arrays/BS revision-slot question · "
                f"{r['topic']} / {r['pattern']}"
            )
            lines.append(f"  - {r['url']} · log: `{log.format(id=r['id'])}`")
        else:
            flag = " (shaky)" if r["status"] == "shaky" else ""
            lines.append(
                f"- [ ] **{r['problem']}** — c={r['confidence']} · due {r['next_revision']}{flag}"
            )
            lines.append(f"  - {r['url']} · log: `{log.format(id=r['id'])}`")
    lines.append("")

    # ---- Section 3 (Sunday): weekly review questions ----
    weekly_shown = False
    if sprint and sunday:
        weekly_qs = [r for r in rows if r["track"] == "dsa"
                     and r["status"] == "todo"
                     and (r.get("slot") or "") == "weekly"][:WEEKLY_SUNDAY_N]
        lines += ["## 3. Weekly review questions (shaky/average patterns)", ""]
        if weekly_qs:
            for r in weekly_qs:
                lines.append(
                    f"- [ ] **{r['problem']}** — {r['source']} · {r['difficulty']} · "
                    f"{r['topic']} / {r['pattern']}"
                )
                lines.append(f"  - {r['url']}")
                lines.append(
                    f"  - file: `{r['file'] or '~/learn/goals/dsa-cp/dsa/' + r['id'] + '.py'}`"
                    f" · log: `{log.format(id=r['id'])}`"
                )
        else:
            lines.append("_No weekly recommendations yet._")
        lines.append("")
        weekly_shown = True

    # ---- Stretch: optional, only when asked ----
    stretch_shown = False
    if sprint and (extra_fresh or extra_rev):
        chosen = {r["id"] for r in fresh} | {r["id"] for r in rev}
        cur_slot = "weekday" if sprint else None
        if extra_fresh:
            easy_used = sum(1 for r in fresh if r.get("difficulty") == "Easy")
            more_fresh = pick_fresh(
                rows, extra_fresh, slot=cur_slot, exclude=chosen,
                max_easy=max(0, 1 - easy_used),
            )
        else:
            more_fresh = []
        upcoming = [r for r in rows if r["status"] in ("done", "shaky")
                    and r["id"] not in chosen]
        upcoming.sort(key=lambda r: (r["next_revision"] or "9999-99-99",
                                     int(r["confidence"] or 9)))
        more_rev = upcoming[:extra_rev] if extra_rev else []
        if more_fresh or more_rev:
            stretch_no = 4 if weekly_shown else 3
            lines += [f"## {stretch_no}. Stretch — extra requested (log normally)", ""]
            for r in more_fresh:
                lines.append(f"- [ ] **{r['problem']}** — {r['difficulty']} · {r['topic']} / {r['pattern']}")
                lines.append(f"  - {r['url']} · log: `{log.format(id=r['id'])}`")
            for r in more_rev:
                when = r["next_revision"] or "—"
                lines.append(f"- [ ] **{r['problem']}** (extra revision, next due {when}) — c={r['confidence']}")
                lines.append(f"  - {r['url']} · log: `{log.format(id=r['id'])}`")
            lines.append("")
            stretch_shown = True

    # ---- Rules ----
    if sprint:
        lines += [
            "---",
            "**Rules**",
        ]
        if stretch_shown:
            lines.append("- Stretch list shown because you asked for extra fresh/revision items.")
        lines += [
            "- Mon–Sat: 2 new questions (max 1 Easy/day; Easy is skipped for the next Medium) + all confidence-due revisions (shaky first, then oldest).",
            "- Sunday: 1 CP question + weekly review questions + all confidence-due revisions. No new DSA.",
            "- Revision intervals are unchanged (c=1->1d, 2->3d, 3->7d, 4->14d, 5->30d; shaky 1->1d, 2->2d).",
            "- Stretch is opt-in: ask for extra fresh or revision questions.",
            "- A re-solve that needs notes is not a revision: log it c=2 and it comes back.",
            "- Log confidence immediately: 5 cold/optimal, 4 one bug, 3 hint,",
            "  2 needed the idea, 1 could not solve.",
            "- Drop order on a bad day: revisions → fresh → day off. Never store debt.",
        ]
    else:
        cap = "45 min" if exam else "90 min"
        lines += [
            "---",
            "**Rules**",
            f"- Hard stop {cap}. Unfinished work moves to tomorrow's slot — never on top.",
            "- Revision is a 15-min re-solve; if you cannot start, it is a re-learn, not a revision.",
            "- Log confidence immediately after submitting: 5 cold/optimal, 4 one bug, 3 hint,",
            "  2 needed the idea, 1 could not solve.",
        ]
        if exam:
            lines.append("- Drop order on a bad day: revision → the problem → 10-min concept drill only.")
        else:
            lines.append("- Drop order on a bad day: CP → second problem → day off.")

    text = "\n".join(lines) + "\n"
    TODAY.write_text(text)
    print(text)


def cmd_prep(extra_fresh=0, extra_rev=0):
    """'todays ques': write today.md, create missing folders/template files,
    print the links."""
    import contextlib
    import io
    import re

    with contextlib.redirect_stdout(io.StringIO()):
        cmd_today(extra_fresh=extra_fresh, extra_rev=extra_rev)
    text = TODAY.read_text()
    ids = re.findall(r"plan\.py log ([A-Za-z0-9_-]+) ", text)
    rows = load()
    changed = False
    created = []
    for pid in dict.fromkeys(ids):
        row = next((r for r in rows if r["id"] == pid), None)
        if row is None:
            continue
        rel = target_rel(row)
        path = ROOT / rel
        want = "~/learn/goals/dsa-cp/" + rel.as_posix()
        if row.get("file") != want:
            row["file"] = want
            changed = True
        path.parent.mkdir(parents=True, exist_ok=True)
        if not path.exists():
            path.write_text(TEMPLATE.format(
                problem=row["problem"], source=row["source"],
                topic=row["topic"], pattern=row["pattern"]))
            created.append(rel)
    if changed:
        save(rows)

    print(text.split("---")[0].rstrip())
    print("\n## Links\n")
    for pid in dict.fromkeys(ids):
        row = next((r for r in rows if r["id"] == pid), None)
        if row is None:
            continue
        rel = target_rel(row)
        tag = " (new file)" if rel in created else ""
        print(f"- **{row['problem']}** — {row['url']}")
        print(f"  - `{rel}`{tag}")
    print("\nFolders/templates are ready. Log after solving: "
          "`python3 tools/plan.py log <id> <1-5> <minutes>`")
    day = today()
    if day.weekday() == 6 and day >= WEEKLY_START:
        since, until, label = week_bounds(day)
        wpath = PROGRESS / f"weekly-{label}.md"
        if not wpath.exists():
            wpath = cmd_weekly(quiet=True, day=day)
        print(f"Weekly review saved: {wpath.relative_to(ROOT)}")


def cmd_log(args):
    if len(args) < 2:
        sys.exit("usage: plan.py log ID CONF [MINUTES]")
    pid, conf = args[0], int(args[1])
    if conf not in BASE:
        sys.exit("confidence must be 1-5")
    minutes = args[2] if len(args) > 2 else ""
    rows = load()
    row = next((r for r in rows if r["id"] == pid), None)
    if row is None:
        sys.exit(f"no row with id={pid}")
    day = today().isoformat()

    first_time = not row["solved_on"]
    row["confidence"] = str(conf)
    row["time_min"] = str(minutes)
    row["last_revised"] = day
    row["file"] = row["file"] or f"~/learn/goals/dsa-cp/{row['track']}/{pid}.py"

    if first_time:
        row["solved_on"] = day
        if conf >= 3:
            row["status"] = "done"
            nxt = today() + timedelta(days=BASE[conf])
        else:
            row["status"] = "shaky"
            nxt = today() + timedelta(days=SHAKY_BASE[conf])
    elif conf >= 3:
        row["status"] = "done"
        nxt = today() + timedelta(days=BASE[conf])
    else:
        row["status"] = "shaky"
        nxt = today() + timedelta(days=SHAKY_BASE[conf])
    row["next_revision"] = nxt.isoformat()

    save(rows)
    kind = "solved" if first_time else "revised"
    print(f"{kind}: {pid}  c={conf}  next revision {nxt}  ({row['status']})")


def planned_slots(day):
    """Fresh-problem slots the sprint calendar has offered up to `day`."""
    cfg = sprint_cfg()
    start = cfg["start"]
    if not start:
        return 0
    n, d = 0, start
    while d <= day:
        if d not in cfg["off"]:
            n += 1
        d += timedelta(days=1)
    return n


def cmd_status():
    rows = load()
    day = today()
    if exam_mode(day):
        print(f"exam mode until {EXAM_FILE.read_text().strip()} — 1 fresh + 1 revision/day")
    elif sprint_mode(day):
        print(f"sprint until {sprint_cfg()['end']} — Mon-Sat 2 new + daily due revisions; Sun CP + weekly review + revisions")
        start = sprint_cfg()["start"]
        planned = planned_slots(day)
        done_new = sum(1 for r in rows if r["track"] in ("dsa", "cp") and r["solved_on"]
                       and start and r["solved_on"] >= start.isoformat())
        diff = done_new - planned
        verdict = f"{diff:+d} {'ahead' if diff >= 0 else 'behind'}"
        print(f"pace: {done_new} solved / {planned} slots → {verdict} (weekend surplus shows here)")
    due = [r for r in rows if is_due(r, day)]
    todo = [r for r in rows if r["status"] == "todo"]
    deferred = [r for r in rows if r["status"] == "deferred"]
    done = [r for r in rows if r["status"] in ("done", "shaky")]
    shaky = [r for r in rows if r["status"] == "shaky"]
    cps = [r for r in done if r["confidence"].isdigit()]
    avg = sum(int(r["confidence"]) for r in cps) / len(cps) if cps else 0
    print(f"todo {len(todo)} ({sum(r['track']=='dsa' for r in todo)} dsa, "
          f"{sum(r['track']=='cp' for r in todo)} cp)")
    if deferred:
        print(f"revision-slot new (Arrays/BS): {len(deferred)}")
    print(f"solved {len(done)}  shaky {len(shaky)}  avg confidence {avg:.1f}")
    print(f"due for revision today: {len(due)}")
    for r in due[:10]:
        print(f"  {r['next_revision']}  {r['problem']} (c={r['confidence']})")
    topics = {}
    for r in todo:
        topics[r["topic"]] = topics.get(r["topic"], 0) + 1
    print("next up: " + ", ".join(f"{k} {v}" for k, v in list(topics.items())[:6]))


def cmd_due():
    rows = load()
    day = today()
    due = sorted((r for r in rows if is_due(r, day)), key=lambda r: r["next_revision"])
    if not due:
        print("nothing due today")
    for r in due:
        print(f"{r['next_revision']}  c={r['confidence']}  {r['status']:5}  {r['problem']}")


def cmd_exam(args):
    if not args or args[0] in ("off", "clear"):
        EXAM_FILE.unlink(missing_ok=True)
        print("exam mode off")
        return
    try:
        end = date.fromisoformat(args[0])
    except ValueError:
        sys.exit("usage: plan.py exam YYYY-MM-DD | exam off")
    EXAM_FILE.write_text(end.isoformat() + "\n")
    print(f"exam mode until {end} — 1 fresh + 1 revision/day, no CP")


def cmd_sprint(args):
    if not args or args[0] in ("off", "clear"):
        SPRINT_FILE.unlink(missing_ok=True)
        print("sprint mode off")
        return
    try:
        end = date.fromisoformat(args[0])
    except ValueError:
        sys.exit("usage: plan.py sprint END [START] | sprint off | off DATE")
    cfg = sprint_cfg()
    start = date.fromisoformat(args[1]) if len(args) > 1 else today()
    off = " ".join(sorted(d.isoformat() for d in cfg["off"]))
    body = f"start {start}\nend {end}\n" + "".join(f"off {d}\n" for d in sorted(cfg["off"]))
    SPRINT_FILE.write_text(body)
    print(f"sprint {start} → {end} — 1 fresh daily + confidence-due revisions")


def cmd_off(args):
    """Toggle a rest day inside the sprint: plan.py off 2026-12-06"""
    if not args:
        cfg = sprint_cfg()
        print("off days: " + (", ".join(sorted(d.isoformat() for d in cfg["off"])) or "none"))
        return
    try:
        d = date.fromisoformat(args[0])
    except ValueError:
        sys.exit("usage: plan.py off YYYY-MM-DD")
    cfg = sprint_cfg()
    if d in cfg["off"]:
        cfg["off"].discard(d)
        print(f"back on: {d}")
    else:
        cfg["off"].add(d)
        print(f"off added: {d}")
    start = cfg["start"] or today()
    body = f"start {start}\nend {cfg['end'] or '2027-03-31'}\n" + "".join(
        f"off {x}\n" for x in sorted(cfg["off"]))
    SPRINT_FILE.write_text(body)


def cmd_skip(args):
    if not args:
        sys.exit("usage: plan.py skip ID")
    rows = load()
    row = next((r for r in rows if r["id"] == args[0]), None)
    if row is None:
        sys.exit(f"no row with id={args[0]}")
    row["status"] = "skipped"
    save(rows)
    print(f"skipped {args[0]}")


def week_bounds(day):
    """Monday..Sunday date range and ISO week label for `day`."""
    start = day - timedelta(days=day.weekday())
    end = start + timedelta(days=6)
    iso = start.isocalendar()
    return start, end, f"{iso[0]}-W{iso[1]:02d}"


def load_catalog():
    if not CATALOG.exists():
        return []
    with CATALOG.open(newline="") as f:
        return list(csv.DictReader(f))


def topic_folder(rows, topic):
    """Most-used existing folder for a topic (so new files land beside old ones)."""
    dirs = Counter()
    for r in rows:
        if r.get("topic") != topic:
            continue
        f = (r.get("file") or "").strip()
        rel = f[len("~/learn/goals/dsa-cp/"):] if f.startswith("~/learn/goals/dsa-cp/") else f
        parts = Path(rel).parts
        if len(parts) >= 2 and parts[0] in ("dsa", "cp"):
            dirs[Path(*parts[:-1]).as_posix()] += 1
    if dirs:
        return dirs.most_common(1)[0][0]
    fallback = TOPIC_DIR.get(topic, topic.lower().replace(" & ", "-").replace(" ", "-"))
    return f"dsa/{fallback}"


def catalog_candidates(catalog, rows, topic, pattern, per_pattern):
    """Fresh catalog questions matching a pattern, easiest first, no premium/dupes."""
    taken = {r["id"] for r in rows}
    out = []
    for q in catalog:
        if q.get("topic") != topic or q.get("subtopic") != pattern:
            continue
        qid = q.get("lc_id") or ""
        if not qid or qid in taken:
            continue
        if q.get("active") == "yes" or q.get("done") == "yes" or q.get("member") == "yes":
            continue
        out.append(q)

    def rank(q):
        diff = {"Easy": 0, "Medium": 1, "Hard": 2}.get(q.get("difficulty"), 3)
        try:
            rating = int(float(q.get("rating") or 99999))
        except ValueError:
            rating = 99999
        digits = "".join(ch for ch in q.get("lc_id", "") if ch.isdigit())
        return (diff, rating, int(digits or 999999), q.get("title") or "")

    out.sort(key=rank)
    return out[:per_pattern]


def cmd_weekly(args=None, quiet=False, write=True, day=None, add_limit=None):
    """Weekly confidence-by-pattern review + new questions for shaky/average patterns."""
    args = args or []
    add = "--add" in args
    limit = 10
    per_pattern = 2
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--limit" and i + 1 < len(args) and args[i + 1].isdigit():
            limit = int(args[i + 1]); i += 2; continue
        if a.startswith("--limit=") and a.split("=", 1)[1].isdigit():
            limit = int(a.split("=", 1)[1]); i += 1; continue
        if a in ("--per-pattern", "--per") and i + 1 < len(args) and args[i + 1].isdigit():
            per_pattern = int(args[i + 1]); i += 2; continue
        if a.startswith("--per-pattern=") and a.split("=", 1)[1].isdigit():
            per_pattern = int(a.split("=", 1)[1]); i += 1; continue
        i += 1

    rows = load()
    day = day or today()
    start, end, label = week_bounds(day)
    start_s, end_s = start.isoformat(), end.isoformat()

    attempted = [r for r in rows if r.get("confidence", "").isdigit()]
    new_this_week = [r for r in attempted if start_s <= (r.get("solved_on") or "") <= end_s]
    revised_this_week = [r for r in attempted
                         if start_s <= (r.get("last_revised") or "") <= end_s
                         and not (start_s <= (r.get("solved_on") or "") <= end_s)]

    groups = defaultdict(list)
    for r in attempted:
        groups[(r["topic"], r["pattern"])].append(r)

    stats = []
    for (topic, pattern), rs in groups.items():
        confs = [int(r["confidence"]) for r in rs]
        avg = sum(confs) / len(confs)
        shaky = sum(1 for c in confs if c <= 2)
        week_rs = [r for r in rs if start_s <= (r.get("last_revised") or "") <= end_s]
        week_avg = (sum(int(r["confidence"]) for r in week_rs) / len(week_rs)) if week_rs else None
        kind = "shaky" if avg < 3.0 else ("average" if avg < 4.0 else "strong")
        stats.append({
            "topic": topic, "pattern": pattern, "n": len(rs), "avg": avg,
            "shaky": shaky, "kind": kind, "week_n": len(week_rs),
            "week_avg": week_avg, "rows": rs,
        })
    stats.sort(key=lambda s: ({"shaky": 0, "average": 1, "strong": 2}[s["kind"]],
                              s["avg"], -s["shaky"], -s["n"], s["topic"], s["pattern"]))

    catalog = load_catalog()
    weak = [s for s in stats if s["kind"] in ("shaky", "average")][:limit]
    recs = []  # (stat, [catalog rows])
    for s in weak:
        cands = catalog_candidates(catalog, rows, s["topic"], s["pattern"], per_pattern)
        if cands:
            recs.append((s, cands))

    all_avg = (sum(int(r["confidence"]) for r in attempted) / len(attempted)
               if attempted else 0)

    def fmt_row(r):
        return f"{r['problem']} (c={r['confidence']}, {r.get('last_revised') or r.get('solved_on')})"

    lines = [f"# Weekly Review — {label} ({start_s} → {end_s})", ""]
    lines += ["## Activity this week", ""]
    lines.append(f"- New solved: {len(new_this_week)}")
    for r in new_this_week:
        lines.append(f"  - {fmt_row(r)}")
    lines.append(f"- Revisions logged: {len(revised_this_week)}")
    for r in revised_this_week:
        lines.append(f"  - {fmt_row(r)}")
    lines.append(f"- Attempted total: {len(attempted)} · overall avg confidence {all_avg:.1f}")
    lines.append("")

    lines += ["## Pattern confidence", "",
              "| Pattern | n | Avg c | Shaky | This week | Status |",
              "|---|---:|---:|---:|---|---|"]
    for s in stats:
        wk = f"{s['week_n']} @ {s['week_avg']:.1f}" if s["week_n"] else "—"
        lines.append(f"| {s['topic']} / {s['pattern']} | {s['n']} | {s['avg']:.1f} | "
                     f"{s['shaky']} | {wk} | {s['kind']} |")
    lines.append("")

    lines += ["## New questions for shaky & average patterns", ""]
    if not recs:
        lines.append("_No catalog matches for current weak patterns._")
        lines.append("")
    for s, cands in recs:
        wk = f" · this week {s['week_avg']:.1f}" if s["week_avg"] is not None else ""
        lines.append(f"### [{s['kind']}] {s['topic']} / {s['pattern']} — avg {s['avg']:.1f} "
                     f"({s['n']} solved, {s['shaky']} shaky{wk})")
        for q in cands:
            diff = q.get("difficulty") or "?"
            num = (q['lc_id'].split("-", 1)[1] if "-" in q['lc_id'] else q['lc_id'])
            lines.append(f"- [ ] **{q['title']}** — LC {num} · {diff} · {q['url']} · "
                         f"id `{q['lc_id']}`")
        lines.append("")

    if recs:
        lines.append("Queue recommendations into tracker (slot `weekly`, not daily queue): "
                     "`python3 tools/plan.py weekly --add`")
        lines.append("")

    text = "\n".join(lines) + "\n"

    out_path = PROGRESS / f"weekly-{label}.md"
    if write:
        PROGRESS.mkdir(parents=True, exist_ok=True)
        out_path.write_text(text)
    if not quiet:
        print(text.rstrip())
        if write:
            print(f"\nSaved: {out_path.relative_to(ROOT)}")

    if add:
        added = 0
        for s, cands in recs:
            if add_limit is not None and added >= add_limit:
                break
            folder = topic_folder(rows, s["topic"])
            for q in cands:
                if add_limit is not None and added >= add_limit:
                    break
                qid = q["lc_id"]
                if any(r["id"] == qid for r in rows):
                    continue
                rows.append({
                    "id": qid, "topic": s["topic"], "pattern": s["pattern"], "track": "dsa",
                    "problem": q["title"], "source": "LC", "url": q["url"],
                    "difficulty": q.get("difficulty") or "", "status": "todo",
                    "confidence": "", "solved_on": "", "last_revised": "",
                    "next_revision": "", "time_min": "",
                    "file": f"~/learn/goals/dsa-cp/{folder}/{qid}.py",
                    "slot": "weekly", "subtopic": q["subtopic"], "lc_id": qid,
                })
                added += 1
        if added:
            save(rows)
        if not quiet:
            print(f"Added {added} recommended question(s) to tracker.csv (slot=weekly).")
    return out_path


def parse_today_args(args):
    """Parse optional stretch flags: --stretch, --fresh [N], --revision [N]."""
    extra_fresh = extra_rev = 0
    i = 0
    while i < len(args):
        a = args[i]
        if a == "--stretch":
            extra_fresh = max(extra_fresh, 1)
            extra_rev = max(extra_rev, 1)
            i += 1
        elif a in ("--fresh", "--extra-fresh", "--stretch-fresh"):
            n = 1
            if i + 1 < len(args) and args[i + 1].isdigit():
                n = int(args[i + 1])
                i += 1
            extra_fresh += n
            i += 1
        elif a in ("--revision", "--extra-revision", "--stretch-revision"):
            n = 1
            if i + 1 < len(args) and args[i + 1].isdigit():
                n = int(args[i + 1])
                i += 1
            extra_rev += n
            i += 1
        elif a.startswith("--fresh=") or a.startswith("--revision="):
            key, val = a.split("=", 1)
            if val.isdigit():
                if key == "--fresh":
                    extra_fresh += int(val)
                else:
                    extra_rev += int(val)
            i += 1
        else:
            i += 1
    return extra_fresh, extra_rev


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "today"
    args = sys.argv[2:]
    if cmd == "today":
        extra_fresh, extra_rev = parse_today_args(args)
        cmd_today(extra_fresh=extra_fresh, extra_rev=extra_rev)
    elif cmd in ("prep", "ques", "today-ques", "today_ques"):
        extra_fresh, extra_rev = parse_today_args(args)
        cmd_prep(extra_fresh=extra_fresh, extra_rev=extra_rev)
    elif cmd == "log":
        cmd_log(args)
    elif cmd == "status":
        cmd_status()
    elif cmd == "due":
        cmd_due()
    elif cmd == "skip":
        cmd_skip(args)
    elif cmd == "exam":
        cmd_exam(args)
    elif cmd == "sprint":
        cmd_sprint(args)
    elif cmd == "off":
        cmd_off(args)
    elif cmd in ("weekly", "week"):
        cmd_weekly(args)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
