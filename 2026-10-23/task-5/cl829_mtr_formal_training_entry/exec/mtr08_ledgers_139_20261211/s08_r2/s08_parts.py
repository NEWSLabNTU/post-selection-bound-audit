"""CL1017 seed-08 single-action certificate in two parts, r2: pure Python, no model, no labels.
Supersedes s08_r1/s08_parts.py (c72ffcaa): the floor may rise later (never fall), B re-balances every hour from its
recent speed, and A's start is an absolute time on B's clock (terminal seen + expected formal ledger time).

Part A runs on 139 from window 0 upward; part B runs on 133 from window 5857 downward. They share nothing but an
append-only event file on the NAS, which 133 writes and 139 only reads (139 mounts the NAS read-only):
  COORD/B_EVENTS.jsonl, one JSON object per line, kinds:
    frontier  {"next": i}            B is about to compute window i (written before the forward pass)
    floor     {"floor": f, ...}      B will not compute any window below f (first after B's first hour; a later floor
                                     event may only raise it, to at most B's lowest computed window)
    corun     {...}                  the supplement CL1017-13 first-hour reading and decision
    done      {"lowest_done": L}     B reached its floor; it computed every window in [L, 5858)
    stopped   {"lowest_done": L, "reason": ...}  B stopped at a window boundary; it computed [L, 5858)
Rules that keep the two parts disjoint and complete:
  - B computes window i only if i >= floor (when the floor is known) and it never resumes after done or stopped.
  - A computes window w only if w < ceiling, where ceiling = lowest_done once B is done or stopped, else the floor
    (A waits while the floor is unknown). The floor only rises: A, below the old floor, never meets B, above the new one.
  Hence A covers [0, L) and B covers [L, 5858) with L = B's lowest computed window.
Per-window progress (PART_PROGRESS.jsonl, appended and fsynced after each shard is written) gives the time and the
cumulative actions of every window, so any one-hour speed can be computed afterwards.
The floor balances the two end times: B's remaining actions at B's measured speed against A's actions at A's speed
(default 28.78 actions/s, the seed-07 certificate on 139) from A's expected start (the trigger passes the time it saw the
terminal checkpoint plus 6300 s: the seed-07 formal ledger plus its read-back on 139 took 5909 s, 12-10 16:25:12 to
18:03:41, plus copy, fill and a margin). B cannot see A's progress (139 mounts the NAS read-only), so A is estimated.
"""
import hashlib
import json
import os
import subprocess
import time
from pathlib import Path

PROGRESS = "PART_PROGRESS.jsonl"
EVENTS = "B_EVENTS.jsonl"


class PartRefused(Exception):
    pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            h.update(chunk)
    return h.hexdigest()


def append_line(path, obj):
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(obj, sort_keys=True) + "\n")
        f.flush()
        os.fsync(f.fileno())


def read_lines(path):
    """Complete JSON lines only; a trailing line without its newline (a write in progress) is ignored."""
    try:
        raw = Path(path).read_bytes()
    except FileNotFoundError:
        return []
    out = []
    for line in raw.split(b"\n")[:-1]:
        if line.strip():
            out.append(json.loads(line))
    return out


def coord_state(coord):
    st = {"floor": None, "frontier": None, "done": None, "stopped": None, "events": 0}
    for ev in read_lines(Path(coord) / EVENTS):
        st["events"] += 1
        k = ev.get("kind")
        if k == "frontier":
            st["frontier"] = ev["next"]
        elif k == "floor":
            st["floor"] = ev["floor"] if st["floor"] is None else max(st["floor"], ev["floor"])
        elif k == "done":
            st["done"] = ev["lowest_done"]
        elif k == "stopped":
            st["stopped"] = ev["lowest_done"]
    return st


def load_progress(part, verify=True):
    rows = read_lines(Path(part) / PROGRESS)
    seen = set()
    for r in rows:
        if r["ordinal"] in seen:
            raise PartRefused("window %d listed twice in the progress file" % r["ordinal"])
        seen.add(r["ordinal"])
        if verify and sha256_file(Path(part) / r["file"]) != r["sha256"]:
            raise PartRefused("shard digest differs from its progress line: %s" % r["file"])
    return rows


def balanced_floor(actions, lowest_done, rate_b, rate_a, a_wait_s):
    """Floor f in [0, lowest_done] minimising max(B end, A end), both measured from now.
    B still has windows [f, lowest_done); A has [0, f) and starts after a_wait_s more seconds (negative: A started
    that long ago and is assumed to have run at rate_a since)."""
    pre = [0]
    for a in actions:
        pre.append(pre[-1] + a)
    best = None
    for f in range(0, lowest_done + 1):
        b_end = (pre[lowest_done] - pre[f]) / rate_b
        a_end = a_wait_s + pre[f] / rate_a
        key = (max(a_end, b_end), f)
        if best is None or key < best[0]:
            best = (key, f, a_end, b_end)
    return {"floor": best[1], "a_end_s": best[2], "b_end_s": best[3]}


def window_rate(rows, t0, t1):
    """Actions finished in (t0, t1] divided by (t1 - t0)."""
    return sum(r["n_actions"] for r in rows if t0 < r["t_end"] <= t1) / float(t1 - t0)


class Corun:
    """Supplement CL1017-13 with reply CL1017-15: one reading in the first hour after a DenseTNT ledger process appears."""

    def __init__(self, part, pattern, rate1h_path, now, hour_s=3600.0):
        self.hour_s = hour_s
        self.path = Path(part) / "CORUN.json"
        self.pattern = pattern
        self.rate1h = Path(rate1h_path)
        self.now = now
        self.state = json.loads(self.path.read_text()) if self.path.exists() else {}

    def save(self):
        tmp = self.path.with_name(self.path.name + ".tmp")
        tmp.write_text(json.dumps(self.state, sort_keys=True) + "\n")
        os.replace(tmp, self.path)

    def dense_alive(self):
        return subprocess.run(["pgrep", "-u", os.environ.get("USER", "thsxw"), "-f", self.pattern],
                              stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL).returncode == 0

    def check(self, rows, coord):
        """Returns 'continue' or 'stop'."""
        st = self.state
        if st.get("decision"):
            return "continue" if st["decision"] == "continue" else "stop"
        t = self.now()
        if "dense_seen" not in st:
            if not self.dense_alive():
                return "continue"
            first = min((r["t_start"] for r in rows), default=t)
            st["dense_seen"] = t
            if first <= t - self.hour_s:
                st["b_solo_rate"] = window_rate(rows, t - self.hour_s, t)
                st["b_solo_basis"] = "last hour before the DenseTNT process was first seen"
            else:
                st["b_solo_rate"] = None
                st["b_solo_basis"] = ("B ran %.0f s alone, less than an hour: judged on the DenseTNT ratio only; "
                                      "seed-06 certificate on 133 measured 14-31 actions/s for reference" % (t - first))
                st["b_solo_partial_rate"] = window_rate(rows, first - 1e-9, t) if t > first else None
            self.save()
            append_line(Path(coord) / EVENTS, {"kind": "corun", "event": "dense_seen", "time": t,
                                               "b_solo_rate": st["b_solo_rate"]})
            return "continue"
        td = st["dense_seen"]
        if t < td + self.hour_s:
            return "continue"
        st["b_corun_rate"] = window_rate(rows, td, td + self.hour_s)
        ratio_b = st["b_corun_rate"] / st["b_solo_rate"] if st.get("b_solo_rate") else None
        st["ratio_b"] = ratio_b
        if self.rate1h.is_file():
            try:
                d = json.loads(self.rate1h.read_text())
                st["dense_rate_1h"] = {k: d.get(k) for k in ("rows_per_s", "solo_rows_per_s", "ratio", "time", "gpu_processes")}
                ratio_d = float(d["ratio"])
            except Exception as exc:  # unreadable counts as below the line: stop B, report
                st["dense_rate_1h_error"] = repr(exc)
                ratio_d = 0.0
            st["ratio_d"] = ratio_d
            low = (ratio_b is not None and ratio_b < 0.6) or ratio_d < 0.6
            st["decision"] = "stop" if low else "continue"
            st["reason"] = "ratio below 0.6" if low else "both ratios at or above 0.6 (B ratio %s)" % (
                "not judged, no solo hour" if ratio_b is None else "%.3f" % ratio_b)
        elif t >= td + 1.5 * self.hour_s:
            st["decision"] = "stop"
            st["reason"] = "RATE_1H.json missing 90 min after the DenseTNT process was first seen"
        else:
            self.save()
            return "continue"
        st["decided_at"] = t
        self.save()
        append_line(Path(coord) / EVENTS, {"kind": "corun", "event": "decision", "time": t, "decision": st["decision"],
                                           "reason": st["reason"], "ratio_b": ratio_b, "ratio_d": st.get("ratio_d")})
        return "continue" if st["decision"] == "continue" else "stop"


def run_b(part, coord, actions, compute, stop_file, a_start, now=time.time, rate_a=28.78, first_hour_s=3600.0,
          rebalance_s=3600.0, corun=None, log=print):
    """Part B, descending. compute(i) -> row dict with window_id, file, sha256, n_actions (shard already written)."""
    n = len(actions)
    Path(coord).mkdir(parents=True, exist_ok=True)
    st = coord_state(coord)
    if st["done"] is not None or st["stopped"] is not None:
        raise PartRefused("part B already ended (done %s, stopped %s); it is never resumed after that" % (st["done"], st["stopped"]))
    rows = load_progress(part)
    have = sorted(r["ordinal"] for r in rows)
    if have and have != list(range(n - len(have), n)):
        raise PartRefused("part B progress is not a contiguous tail")
    lowest = n - len(have)
    floor = st["floor"]
    t_first = min((r["t_start"] for r in rows), default=None)
    cum = sum(r["n_actions"] for r in rows)
    last_balance = now()
    log("PART_B_START lowest_done %d floor %s rows %d a_start %.0f" % (lowest, floor, len(rows), a_start))
    i = lowest - 1
    while True:
        if i < 0 or (floor is not None and i < floor):
            append_line(Path(coord) / EVENTS, {"kind": "done", "lowest_done": i + 1, "time": now()})
            log("PART_B_DONE lowest_done %d" % (i + 1))
            return "done", i + 1
        if Path(stop_file).exists():
            append_line(Path(coord) / EVENTS, {"kind": "stopped", "lowest_done": i + 1, "reason": "stop file", "time": now()})
            log("PART_B_STOPPED stop file, lowest_done %d" % (i + 1))
            return "stopped", i + 1
        if corun is not None and corun.check(rows, coord) == "stop":
            append_line(Path(coord) / EVENTS, {"kind": "stopped", "lowest_done": i + 1, "reason": "co-run rule", "time": now()})
            log("PART_B_STOPPED co-run rule, lowest_done %d" % (i + 1))
            return "stopped", i + 1
        append_line(Path(coord) / EVENTS, {"kind": "frontier", "next": i, "time": now()})
        t0 = now()
        row = compute(i)
        t1 = now()
        cum += row["n_actions"]
        row.update(ordinal=i, t_start=t0, t_end=t1, cum_actions=cum)
        append_line(Path(part) / PROGRESS, row)
        rows.append(row)
        if t_first is None:
            t_first = t0
        due = (floor is None and t1 - t_first >= first_hour_s) or (floor is not None and t1 - last_balance >= rebalance_s)
        if due:
            since = max(t_first - 1e-9, t1 - first_hour_s)
            rate_b = window_rate(rows, since, t1)
            fl = balanced_floor(actions, i, rate_b, rate_a, a_start - t1)
            last_balance = t1
            if floor is None or fl["floor"] > floor:
                floor = fl["floor"]
                append_line(Path(coord) / EVENTS, dict(fl, kind="floor", time=t1, rate_b=rate_b, rate_a=rate_a,
                                                       a_start=a_start, b_elapsed_s=t1 - t_first, lowest_done=i))
                log("PART_B_FLOOR %s" % json.dumps(dict(fl, rate_b=rate_b), sort_keys=True))
            else:
                log("PART_B_FLOOR_KEPT %d (balance %d, rate_b %.2f)" % (floor, fl["floor"], rate_b))
        i -= 1


def run_a(part, coord, actions, compute, stop_file, now=time.time, sleep=time.sleep, poll_s=60.0, wait_limit_s=129600.0,
          log=print):
    """Part A, ascending, never at or above the ceiling read from B's events."""
    n = len(actions)
    rows = load_progress(part)
    have = sorted(r["ordinal"] for r in rows)
    if have != list(range(len(have))):
        raise PartRefused("part A progress is not a contiguous head")
    w = len(have)
    cum = sum(r["n_actions"] for r in rows)
    waited = 0.0
    log("PART_A_START next %d rows %d" % (w, len(rows)))
    while True:
        st = coord_state(coord)
        end = st["stopped"] if st["stopped"] is not None else st["done"]
        ceiling = end if end is not None else st["floor"]
        if end is not None and w >= end:
            log("PART_A_DONE next %d b_end %d" % (w, end))
            return "done", w
        if ceiling is not None and w < ceiling:
            if Path(stop_file).exists():
                log("PART_A_STOPPED stop file, next %d" % w)
                return "stopped", w
            t0 = now()
            row = compute(w)
            t1 = now()
            cum += row["n_actions"]
            row.update(ordinal=w, t_start=t0, t_end=t1, cum_actions=cum)
            append_line(Path(part) / PROGRESS, row)
            w += 1
            waited = 0.0
            continue
        if w >= n:
            raise PartRefused("part A reached the end of the manifest while B had not ended")
        if waited >= wait_limit_s:
            log("PART_A_GAVE_UP waited %.0f s at window %d (floor %s, B not ended)" % (waited, w, st["floor"]))
            return "gave_up", w
        if waited == 0.0:
            log("PART_A_WAIT at %d floor %s frontier %s" % (w, st["floor"], st["frontier"]))
        sleep(poll_s)
        waited += poll_s


def merge_rows(window_ids, actions, part_a, part_b, total_actions):
    """Checks that A and B are disjoint and cover every window once; returns (ordered rows, source part per row)."""
    ra = load_progress(part_a)
    rb = load_progress(part_b)
    a = {r["ordinal"]: r for r in ra}
    b = {r["ordinal"]: r for r in rb}
    if set(a) & set(b):
        raise PartRefused("parts overlap at %d windows" % len(set(a) & set(b)))
    if set(a) | set(b) != set(range(len(window_ids))):
        raise PartRefused("parts leave %d windows uncovered" % (len(window_ids) - len(set(a) | set(b))))
    out, src = [], []
    for i, wid in enumerate(window_ids):
        r, s = (a[i], part_a) if i in a else (b[i], part_b)
        if r["window_id"] != wid or r["n_actions"] != actions[i]:
            raise PartRefused("window %d identity or action count differs" % i)
        out.append({"window_id": r["window_id"], "file": r["file"], "sha256": r["sha256"], "n_actions": r["n_actions"]})
        src.append(s)
    if sum(r["n_actions"] for r in out) != total_actions:
        raise PartRefused("merged action total differs")
    return out, src, {"a_windows": len(a), "b_windows": len(b), "a_range": [min(a), max(a)] if a else None,
                      "b_range": [min(b), max(b)] if b else None}


def header_equal_but_checkpoint_path(ha, hb):
    def strip(h):
        h = json.loads(json.dumps(h))
        h["model"].pop("checkpoint", None)
        return h
    return strip(ha) == strip(hb)
