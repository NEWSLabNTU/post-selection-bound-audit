"""CL1186 section 3, on 241 in tmux: waits for (1) the eight curve rows done and verified, (2) the certificate twin of seed 06 ended with rc 0, (3) no multi-object WOMD process and no paused zero instance 241g0,
(4) two readings of >= 12288 MiB free on GPU0; then runs pad3_s0.py once on GPU0 (the card whose 32-window check passed). Zero rows on GPU1 are no hindrance. No labels, no signal, deletes nothing.
usage: /usr/bin/python3 -I -B wait_pad3.py CL1138_FOLDER"""
import json, re, subprocess, sys, time
from pathlib import Path

GPU0, SEGS = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f", ["seg_%04d_%04d" % (x, min(x + 750, 5858)) for x in range(0, 5858, 750)]
LIMIT_S = 129_600


def missing(x, running):
    """What is still waited for; running(pattern) tells whether a process of ours matches."""
    out = []
    log = x / "pos06/rows.log"
    last = [l for l in (log.read_text(errors="replace").splitlines() if log.is_file() else []) if re.search(r" PQ_(START|STOP|DONE) ?", l)][-1:]
    seg = sum((x / "out/s06_curves/amp3_3p0m" / s / "SEG_VERIFIED.json").is_file() for s in SEGS)
    if not last or " PQ_DONE rows" not in last[0] or seg != 8 or running("pos06/pkg/[p]os_queue.py"):
        out.append("rows %d of 8%s" % (seg, " STOPPED" if last and " PQ_STOP" in last[0] else ""))
    twin = [l for l in (x / "run_s06/queue.log").read_text(errors="replace").splitlines() if " ZQ_STEP_END 06_order_certificate " in l][-1:]
    if not twin or " rc 0 " not in twin[0] + " ":
        out.append("twin%s" % (" ENDED_BADLY" if twin else ""))
    if running("cl1005_multiobj/[w]omd"):
        out.append("multi-object run")
    if running("[z]ero_queue.py 241g0 "):
        out.append("241g0 paused")
    return out


def main(x):
    now = lambda: time.strftime("%Y-%m-%dT%H:%M:%S%z")
    running = lambda p: subprocess.run(["pgrep", "-u", "thsxw", "-f", p], stdout=subprocess.DEVNULL).returncode == 0
    P, t0, said = x / "pos06", time.time(), None
    print(now(), "W3_START", flush=True)
    while True:
        m = missing(x, running)
        if m != said:
            print(now(), "W3_WAIT", "; ".join(m) or "nothing", flush=True)
            said = m
        if not m:
            break
        if time.time() - t0 > LIMIT_S:
            print(now(), "W3_STOP waited %d s: report" % LIMIT_S, flush=True)
            return 4
        time.sleep(60)
    sys.path.insert(0, str(P / "pkg"))
    import zero_queue as Q
    c = json.loads((P / "pkg/CONFIG_POS06.json").read_bytes())
    (P / "pad3").mkdir()
    c.update(work=str(P / "pad3"), gpu_uuid=GPU0)
    q = Q.Queue("241pad", c)
    try:
        q.card(0)
    except Q.Stop as e:
        print(now(), "W3_STOP", e, ": report", flush=True)
        return 4
    print(now(), "W3_RUN", flush=True)
    with open(P / "pad3/pad.log", "xb") as f:
        rc = subprocess.run(q.argv("06", P / "pad3_s0.py", [], False), cwd=c["runtime"]["06"], env=q.env("06", {"LOOK_RUNTIME": c["runtime"]["06"], "LOOK_STEP": "1", "LOOK_OUT": str(P / "pad3/S0.txt")}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
    print(now(), "W3_END rc", rc, flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
