#!/usr/bin/env python3
"""Daily planner for the A2Z + CP plan.

  python3 tools/plan.py today              # write today.md (2 fresh + CP + revision)
  python3 tools/plan.py log ID CONF [MIN]  # first solve OR revision, reschedules
  python3 tools/plan.py status             # counts + what is due
  python3 tools/plan.py due                # revision queue, oldest first
  python3 tools/plan.py skip ID            # remove a problem from the queue
  python3 tools/plan.py sprint YYYY-MM-DD  # 4-month mode: 1 problem + 1 revision, 60 min
  python3 tools/plan.py sprint off         # back to the normal load
  python3 tools/plan.py exam YYYY-MM-DD    # 1 problem + 1 revision/day until then

Row order in tracker.csv is the queue order. Confidence anchors:
  5 cold + optimal, 4 one bug, 3 needed a hint, 2 needed the idea, 1 could not solve.
Revision base intervals (days): 1->1, 2->3, 3->7, 4->14, 5->30.
"""

import csv
import os
import sys
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TRACKER = ROOT / "tracker.csv"
TODAY = ROOT / "today.md"
EXAM_FILE = ROOT / ".exam-mode"
SPRINT_FILE = ROOT / ".sprint-mode"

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
    """True inside the sprint window (1 fresh Mon-Thu/Sun, revision-only Sat)."""
    cfg = sprint_cfg()
    start = cfg["start"] or cfg["end"]
    return bool(start and cfg["end"]) and start <= day <= cfg["end"]

FIELDS = [
    "id", "topic", "pattern", "track", "problem", "source", "url",
    "difficulty", "status", "confidence", "solved_on", "last_revised",
    "next_revision", "time_min", "file",
]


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


def pick(rows, track, n, status="todo"):
    return [r for r in rows if r["track"] == track and r["status"] == status][:n]


def cmd_today(stretch=False):
    rows = load()
    day = today()
    exam = exam_mode(day)
    sprint = sprint_mode(day)
    sprint_rest = False
    if exam:
        fresh_n, cp_n, rev_cap = DAY_PLAN_EXAM
    elif sprint:
        cfg = sprint_cfg()
        kickoff = cfg["start"] == day
        sprint_rest = day in cfg["off"] or (day.weekday() == 4 and not kickoff)
        if sprint_rest:
            fresh_n, cp_n, rev_cap = 0, 0, 0
        elif day.weekday() == 5:          # Saturday: revision only
            fresh_n, cp_n, rev_cap = 0, 0, 2
        else:
            fresh_n, cp_n, rev_cap = 1, 0, 0
    else:
        fresh_n, cp_n, rev_cap = DAY_PLAN[day.weekday()]
    log = "python3 tools/plan.py log {id} <1-5> <minutes>"

    lines = [f"# Today — {day.strftime('%a %Y-%m-%d')}", ""]

    if exam:
        lines += [f"**Exam mode** (until {EXAM_FILE.read_text().strip()}) — "
                  "1 problem + 1 revision, ~45 min. Habit, not volume.", ""]
    elif sprint:
        cfg = sprint_cfg()
        lines += [f"**Sprint mode** (until {cfg['end']}) — 60 min hard stop. "
                  "1 fresh Mon–Thu/Sun · revision-only Sat · Fri off.", ""]

    if (day.weekday() == 4 and not exam and not sprint) or sprint_rest:
        why = "Friday" if day.weekday() == 4 else "Off-list day"
        lines += [f"**{why} — rest day.** No DSA, no CP, no revision.", ""]
        TODAY.write_text("\n".join(lines))
        print("\n".join(lines))
        return

    fresh = pick(rows, "dsa", fresh_n)
    cps = pick(rows, "cp", cp_n)
    due = [r for r in rows if is_due(r, day)]
    if sprint:   # triage: shaky first, then oldest
        due.sort(key=lambda r: (int(r["confidence"] or 9), r["next_revision"]))
    else:
        due.sort(key=lambda r: r["next_revision"])
    rev = due[:rev_cap]

    sat_contest = day.weekday() == 5 and contest_week(day) and not exam and not sprint
    if sat_contest:
        fresh = []

    focus = []
    for r in fresh:
        if r["topic"] not in focus:
            focus.append(r["topic"])
    lines.append("Focus: " + (" + ".join(focus) if focus else "—"))
    if sprint and fresh:
        t = fresh[0]["topic"]
        left = sum(1 for r in rows if r["track"] == "dsa" and r["topic"] == t
                   and r["status"] in ("todo", "shaky"))
        total = sum(1 for r in rows if r["track"] == "dsa" and r["topic"] == t)
        done = total - left
        lines.append(f"Topic progress: **{t} {done}/{total}** · queue {sum(1 for r in rows if r['status']=='todo' and r['track']=='dsa')} fresh left")
    lines.append("")

    # ---- Section 1 ----
    lines += ["## 1. Fresh", ""]
    if sat_contest:
        lines += [
            "**Contest day.** Virtual Div 3/4, ~90 min. Max **1 upsolve**,",
            "and write the mistake in `review.md`.",
            "",
        ]
    if not fresh and not cps and not sat_contest:
        if sprint and day.weekday() == 5:
            lines += ["_Revision-only day. No fresh problem._", ""]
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
            lines.append("_CP is optional — swap a Sunday's fresh problem for one CSES row._")
        else:
            lines.append("_CP runs Tue / Thu / Sun._")
    lines.append("")

    # ---- Section 2 ----
    rev_head = ("## 2. Revision (2 re-solves, 25 min each, from scratch)"
                if sprint else "## 2. Revision (re-solve from scratch, max 15 min)")
    lines += [rev_head, ""]
    if not rev:
        if sprint and day.weekday() != 5:
            lines += ["_Revision runs Saturday — today is fresh-only._"]
        elif sprint and day.weekday() == 5:
            lines += ["_Nothing due. Sit the mock or take the day._"]
        else:
            lines += ["_Nothing due. A new tracker starts empty — this fills up as you solve._"]
    for r in rev:
        flag = " (shaky)" if r["status"] == "shaky" else ""
        lines.append(
            f"- [ ] **{r['problem']}** — c={r['confidence']} · due {r['next_revision']}{flag}"
        )
        lines.append(f"  - {r['url']} · log: `{log.format(id=r['id'])}`")
    lines.append("")

    # ---- Section 3: weekend surplus (optional) ----
    stretch_shown = False
    weekend = sprint and day.weekday() in (5, 6)
    if sprint and (stretch or weekend):
        chosen = {r["id"] for r in fresh} | {r["id"] for r in rev}
        extra_fresh = [r for r in rows if r["track"] == "dsa"
                       and r["status"] == "todo" and r["id"] not in chosen][:2]
        extra_rev = [r for r in due if r["id"] not in chosen][:2]
        if extra_fresh or extra_rev:
            lines += ["## 3. Stretch (only with extra hours — log normally)", ""]
            for r in extra_fresh:
                lines.append(f"- [ ] **{r['problem']}** — {r['difficulty']} · {r['topic']} / {r['pattern']}")
                lines.append(f"  - {r['url']} · log: `{log.format(id=r['id'])}`")
            for r in extra_rev:
                lines.append(f"- [ ] **{r['problem']}** (re-solve) — c={r['confidence']}")
                lines.append(f"  - {r['url']} · log: `{log.format(id=r['id'])}`")
            lines.append("")
            lines.append("_Surplus buys float for a bad week — it does not expand scope._")
            lines.append("")
            stretch_shown = True

    # ---- Rules ----
    cap = "45 min" if exam else ("60 min" if sprint else "90 min")
    lines += [
        "---",
        "**Rules**",
        f"- Hard stop {cap}. Unfinished work moves to tomorrow's slot — never on top.",
        ("- A re-solve that needs notes is not a revision: log it c=2 and it comes back."
         if sprint else
         "- Revision is a 15-min re-solve; if you cannot start, it is a re-learn, not a revision."),
        "- Log confidence immediately after submitting: 5 cold/optimal, 4 one bug, 3 hint,",
        "  2 needed the idea, 1 could not solve.",
    ]
    if stretch_shown:
        lines.append("- Base block is 60 min; stretch is optional, max 3 problems today.")
    lines += (["- Drop order on a bad day: revision → the problem → 10-min concept drill only."]
              if exam else (["- Drop order on a bad day: revision → fresh → day off. Never store debt.",
                             "- Saturday revision: 2 items, 25 min each, re-solve from scratch."]
              if sprint else ["- Drop order on a bad day: CP → second problem → day off."]))

    text = "\n".join(lines) + "\n"
    TODAY.write_text(text)
    print(text)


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
        if d not in cfg["off"] and d.weekday() != 5 and not (d.weekday() == 4 and d != start):
            n += 1
        d += timedelta(days=1)
    return n


def cmd_status():
    rows = load()
    day = today()
    if exam_mode(day):
        print(f"exam mode until {EXAM_FILE.read_text().strip()} — 1 fresh + 1 revision/day")
    elif sprint_mode(day):
        print(f"sprint until {sprint_cfg()['end']} — 1 fresh Mon–Thu/Sun, revision-only Sat, 60 min")
        start = sprint_cfg()["start"]
        planned = planned_slots(day)
        done_new = sum(1 for r in rows if r["track"] == "dsa" and r["solved_on"]
                       and start and r["solved_on"] >= start.isoformat())
        diff = done_new - planned
        verdict = f"{diff:+d} {'ahead' if diff >= 0 else 'behind'}"
        print(f"pace: {done_new} solved / {planned} slots → {verdict} (weekend surplus shows here)")
    due = [r for r in rows if is_due(r, day)]
    todo = [r for r in rows if r["status"] == "todo"]
    done = [r for r in rows if r["status"] in ("done", "shaky")]
    shaky = [r for r in rows if r["status"] == "shaky"]
    cps = [r for r in done if r["confidence"].isdigit()]
    avg = sum(int(r["confidence"]) for r in cps) / len(cps) if cps else 0
    print(f"todo {len(todo)} ({sum(r['track']=='dsa' for r in todo)} dsa, "
          f"{sum(r['track']=='cp' for r in todo)} cp)")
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
    print(f"sprint {start} → {end} — 1 fresh Mon–Thu/Sun, revision-only Sat, 60 min")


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


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "today"
    args = sys.argv[2:]
    if cmd == "today":
        cmd_today(stretch="--stretch" in args)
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
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
