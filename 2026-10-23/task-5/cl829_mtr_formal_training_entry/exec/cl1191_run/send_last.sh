set -eu
# 241, CL1190 section 2: places last_row_241.py and starts it in tmux; it only looks until the row given back has been left over. No labels, deletes nothing
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"; [ ! -e last_row_241.py ]; [ ! -e last_row.log ]; [ "$(sha256sum < waiters_241_r2.py | cut -d' ' -f1)" = dab2b64ebfa10c0a94f5d418662e94b87bde1fa8223b999278e736bfeaa8a81c ]
cat > last_row_241.py <<'PYEND'
"""CL1190 section 2, the case that nobody is left for the row given back: on 241 in tmux. "zero 06 1500 2250" comes back about 21:15; by then the instance of GPU0 may have ended (no free row) and the main queue too.
Looks only, until one of these holds: somebody claimed the row after it was given back: ends. It is given back and free, the main queue and the instance 241g0 have both ended, the measurement on GPU0 is over and no
multi-object run is there: starts the instance 241g0 again ONCE, in its own work folder with its own configuration, after the package digests (as zero() of waiters_241_r2.py does). No labels, no signal, deletes nothing.
usage: /usr/bin/python3 -I -B last_row_241.py CL1138_FOLDER"""
import hashlib, subprocess, sys, time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import waiters_241_r2 as w


def look(x):
    """(word, why)"""
    C, log = x / "run_s06", lambda n, k: [l for l in w.lines(x / "pos06" / n) if k in l][-1:]
    if log("release_g1.log", " RG_STOP "):
        return "STOP", "the row is not given back, see release_g1.log"
    if not (C / "claims_given_back" / w.GIVEN).is_file():
        return "WAIT", "the row is not given back yet"
    if (C / "claims" / w.GIVEN).exists():
        return "TAKEN", (C / "claims" / w.GIVEN).read_text().strip()
    busy = [n for n, p in (("main queue", "[z]ero_queue.py 241 "), ("241g0", "[z]ero_queue.py 241g0 "), ("measurement", "[p]ad3_s0.py"), ("multi-object run", "cl1005_multiobj/[w]omd")) if w.running(p)]
    if not [l for l in w.lines(x / "run_s06/queue.log")[-3:] if l.startswith("RUN_241_END rc 0")]:
        busy.append("main queue without an end mark rc 0")
    if not log("zero_g0.log", " G0_DONE"):
        busy.append("no G0_DONE")
    pad = log("pad_r2_job.log", " W4_")
    if not pad or not any(k in pad[0] for k in (" W4_END", " W4_STOP", " W4_LEFT")):
        busy.append("measurement not over")
    return ("WAIT", "free, but: " + ", ".join(busy)) if busy else ("GO", "the row is free and nobody is left for it")


def main(x):
    W, t0, said, held = x / "run_s06_gpu0", time.time(), None, 0
    w.say("LR_START")
    while True:
        word, why = look(x)
        if (word, why) != said:
            w.say("LR_" + word, why)
            said = (word, why)
        held = held + 1 if word == "GO" else 0
        if word == "TAKEN":
            return 0
        if word == "STOP" or time.time() - t0 > w.LIMIT_S:
            w.say("LR_END nothing was started : report")
            return 4
        if held == 2:
            break
        time.sleep(w.POLL_S)
    for l in w.lines(x / "pkg/PACKAGE_SHA256_R4.txt"):
        h, n = l.split("  ")
        if hashlib.sha256((x / "pkg" / n).read_bytes()).hexdigest() != h:
            w.say("LR_END package digest of", n, ": report")
            return 4
    w.say("LR_STARTED 241g0 again for", w.GIVEN)
    with open(W / "queue.log", "ab") as f:
        rc = subprocess.run([sys.executable, "-I", "-B", "zero_queue.py", "241g0", str(x / "fix_cert32_r2/CONFIG_241_GPU0.json")], cwd=x / "pkg", stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
        f.write(("RUN_241_GPU0_END rc %d %s\n" % (rc, time.strftime("%Y-%m-%dT%H:%M:%S%z"))).encode())
    how = w.ended(W)
    w.say("LR_END rc", rc, how, "" if how == "done" and rc == 0 else ": report")
    return 0 if how == "done" and rc == 0 else 4


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1])))
PYEND
[ "$(sha256sum < last_row_241.py | cut -d' ' -f1)" = 66b943dc3e9867c2ea935656744b48c1237233b1863b0129b1ff45369fc16d58 ]; echo DIGEST_OK
tmux new-session -d -s mtr06_last_row -c $X/pos06 "/usr/bin/python3 -I -B last_row_241.py $X 2>&1 | tee last_row.log"
sleep 5; cat last_row.log; tail -n 1 zero_g0.log; tail -n 1 $X/run_s06_gpu0/queue.log | cut -c1-200; tmux ls | grep mtr; echo "SEND_END $(date -Iseconds)"
