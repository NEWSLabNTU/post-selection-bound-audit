"""CL1163 conditions 1 and 2, on the PC, in the background: reads 241 with the approved read_move_241.sh and calls the two approved programs at their moment. It decides nothing else.
usage: python -I -B drive_s08.py MOVE_CONF.json ARM_SCRIPT NEW_FOLDER "2026-12-14 08:00" "2026-12-14 23:30"
  arm   once seed 06 runs: when now + 8 h is at least 1 h 30 min later than the latest end of seed 06 as estimated now (latest_end), arm_241_s08.sh is sent once; then this program ends (armed).
  move  once 241 wrote S08_CHECK_PASS and waits for rows, and all eight segments of seed 06 are marked as done on 241 (CL1190): move_s08.py, again after 5 min while an answer is missing; then this program ends with its answer.
Ends at once with DRIVE_REPORT when something has to be reported: seed 06 stopped, the waiter gave up, the check of seed 08 did not pass, the arming was refused, no connection for four readings."""
import json
import re
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import move_count as M
import move_s08 as V

LIMIT_S = 28_800                  # wait_241_s08.py, from the arming on
ORDER_S = 35_000                  # the twin of seed 06 at 5 single actions per second (7.0 measured 11:30 alone on the card, less with the second lane) and its checks
MARGIN_S = 5_400                  # the waiter's limit must lie this much beyond the latest end of seed 06 (the approval asks for later only)
WORST_S = 32_820                  # 9 h 07 min: from start to the latest end of seed 06 in records/ESTIMATE_01.txt (06:44 to 15:51, card shared)
say = lambda *a: print(time.strftime("%Y-%m-%dT%H:%M:%S"), *a, flush=True)
hm = lambda t: time.strftime("%m-%d %H:%M:%S", time.localtime(t))


def latest_end(zq):
    """Last claim of the row of the twin + ORDER_S when that row is in work (the run that is waited for has gone on at 11:23); else last claim + one row at the slowest measured segment."""
    at = [(M.ts(x.split(" ")[0]), " ".join(x.split(" ")[3:])) for x in zq if " ZQ_CLAIMED " in x]
    end, done = at[-1][0] + (ORDER_S if at[-1][1].startswith("order") else WORST_S), M.spans(zq)
    u = [M.ZERO[r[8:]] / s for r, s in done.items() if r.startswith("zero ")]
    if u:
        end = max(end, at[-1][0] + sum(z for g, z in M.ZERO.items() if "zero 06 " + g not in done) / min(u))
    return end


def since(zq):
    """The lines after the last end mark that was followed by a new claim: the stop of 07:21 is settled."""
    k = max([i for i, x in enumerate(zq) if x.startswith("RUN_241_END rc ") and any(" ZQ_CLAIMED " in y for y in zq[i:])], default=-1)
    return zq[k + 1:]


def decide(text):
    """(word, why, seconds until the next reading)"""
    line = lambda k: [x[len(k) + 1:] for x in text.splitlines() if x.startswith(k + " ")]
    zq, wait, run, now = since(line("ZQ")), line("WAIT08"), line("RUN08"), int(line("NOW08")[0].split(" ")[0])
    end = [x for x in zq if x.startswith("RUN_241_END rc ")]
    if any(" ZQ_STOP " in x for x in zq) or (end and not re.match(r"RUN_241_END rc 0\b", end[-1])):
        return "REPORT", "seed 06 on 241 stopped: " + [x for x in zq if " ZQ_STOP " in x or x in end][0], 0
    for x in wait:
        if re.search(r" W_(REFUSED|LIMIT|NOT_CONFIRMED)\b", x):
            return "REPORT", "the waiter of seed 08 gave up: " + x, 0
    if run:
        for x in run:
            if re.search("S08_CHECK_NOT_PASSED|RUN_241_S08_END|RUN_REFUSED| ZQ_STOP ", x):
                return "REPORT", "the run of seed 08: " + x, 0
        if line("ROWS08"):
            return "REPORT", "the row list is on 241 already: " + run[-1], 0
        if any(" S08_CHECK_PASS " in x for x in run):
            n = len({x.split(" zero 06 ")[1].strip() for x in line("DONE06")})
            return ("MOVE", run[-1], 0) if n == 8 else ("WAIT", "seed 08 waits for its rows, %d of 8 segments of seed 06 are done on 241" % n, 300)
        return "WAIT", "seed 08 is being checked: " + run[-1][:160], 300
    if not zq:
        return "WAIT", "seed 06 has not started", 1200
    last = latest_end(zq) if not end else now
    state = "seed 06 %s, %d rows claimed, latest end %s" % ("is over" if end else "runs", sum(" ZQ_CLAIMED " in x for x in zq), hm(last))
    if wait:
        return "WAIT", "armed; " + state, 300 if end else 1200
    if end or now + LIMIT_S >= last + MARGIN_S:
        return "ARM", "%s ; now %s + 8 h = %s" % (state, hm(now), hm(now + LIMIT_S)), 0
    return "WAIT", "not armed yet: now + 8 h = %s ; %s" % (hm(now + LIMIT_S), state), min(2700, max(300, int(last + MARGIN_S - LIMIT_S - now) + 60))


def drive(conf_path, arm_script, folder, start, stop, nap=time.sleep, clock=time.time):
    conf = json.loads(Path(conf_path).read_bytes())
    while clock() < start:
        nap(min(60, start - clock()))
    reader, k = V.Mover(dict(conf, tries=1), Path(folder)), 0
    lost = 0
    while clock() < stop:
        try:
            word, why, wait = decide(reader.read("241"))
            lost = 0
        except SystemExit:
            lost += 1
            word, why, wait = ("REPORT", "no connection to 241 in four readings", 0) if lost == 4 else ("WAIT", "no answer from 241", 600)
        say("DRIVE_" + word, why)
        if word == "REPORT":
            return 4
        if word == "ARM":
            t = reader.call("241", "arm", Path(arm_script).read_bytes())
            print(t, flush=True)
            if "PACKAGE_OK" in t and " W_ARMED pid " in t and "ARM_END " in t:
                say("DRIVE_END armed")
                return 0
            say("DRIVE_REPORT the arming was refused or its answer is missing: read 241 before anything else")
            return 4
        if word == "MOVE":
            for k in range(1, 7):
                r = subprocess.run([sys.executable, "-I", "-B", str(Path(V.__file__)), str(conf_path), str(Path(folder) / ("move_%d" % k))], capture_output=True, text=True, encoding="utf-8", errors="replace")
                print(r.stdout + r.stderr, flush=True)
                if r.returncode != 6:
                    break
                nap(300)
            say("DRIVE_END move rc", r.returncode, "calls", k)
            return r.returncode
        t = clock() + wait
        while clock() < t:
            nap(min(60, t - clock()))
    say("DRIVE_REPORT the time of this program is over")
    return 4


if __name__ == "__main__":
    at = lambda s: datetime.strptime(s, "%Y-%m-%d %H:%M").timestamp()
    sys.exit(drive(sys.argv[1], sys.argv[2], sys.argv[3], at(sys.argv[4]), at(sys.argv[5])))
