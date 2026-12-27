set -eu
# 241, CL1190: ends my old waiter of the measurement (tmux mtr06_pad3; it only waits, nothing of it was started), places waiters_241.py and starts its three uses in tmux. No labels, deletes nothing, touches no other process
umask 077; X=/home/thsxw/mtr_formal_241/cl1138_gpu1; cd $X/pos06; echo "SEND $(date -Iseconds)"
[ ! -e waiters_241.py ]; [ ! -e zero_g0.log ]; [ ! -e release_g1.log ]; [ ! -e pad4_job.log ]; [ ! -e pad3 ]; [ ! -e pad4 ]; tail -n 1 pad3_job.log | grep -q ' W3_WAIT '; [ -f $X/fix_cert32_r2/CONFIG_241_GPU0.json ]; (cd $X/pkg; sha256sum -c --quiet --strict PACKAGE_SHA256_R4.txt); echo CHECKS_OK
echo "MULTI $(pgrep -u thsxw -af 'cl1005_multiobj/[w]omd' | wc -l)"; ls -l $X/run_s06_gpu0/HOLD $X/run_s06_gpu1b/HOLD; tail -n 1 $X/run_s06_gpu0/queue.log; tail -n 2 $X/run_s06_gpu1b/queue.log | cut -c1-200; ls $X/run_s06/claims | tr '\n' ' '; echo
cat > waiters_241.py <<'PYEND'
"""CL1190 sections 1 and 2, on 241, each in its own tmux session. No labels, no signal; files are renamed, never deleted.
  zero     waits for the eight curve rows (done and verified), renames HOLD of run_s06_gpu0; the instance 241g0 goes on by itself when it is alive. When it has ended by its waiting limit, it is started again ONCE in the
           same work folder with the same configuration (its claim "zero 06 0 750" is its own), after the package digests; every other end is reported.
  release  waits until the instance 241g1 has ended by its waiting limit and puts its claim "zero 06 1500 2250" into claims_given_back, as release_g0 does: only when the process is gone, the claim is in its name and
           no folder of that segment exists (working folder, final folder, ledger folder). HOLD of run_s06_gpu1b stays.
  pad      waits for the eight rows and for the end of "zero" with G0_DONE, then runs pad3_s0.py (pad_s0.py unchanged) once on GPU0.
usage: /usr/bin/python3 -I -B waiters_241.py zero|release|pad CL1138_FOLDER"""
import hashlib, json, os, re, subprocess, sys, time
from pathlib import Path

GPU0, SEGS = "GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f", ["seg_%04d_%04d" % (x, min(x + 750, 5858)) for x in range(0, 5858, 750)]
LIMIT_S, POLL_S, GIVEN = 129_600, 20, "zero__06__1500__2250"
LIMIT_WORDS = "the card, the space or HOLD did not let the next step start"
running = lambda p: subprocess.run(["pgrep", "-u", "thsxw", "-f", p], stdout=subprocess.DEVNULL).returncode == 0
say = lambda *a: print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)
lines = lambda p: p.read_text(errors="replace").splitlines() if p.is_file() else []


def rows_missing(x):
    last = [l for l in lines(x / "pos06/rows.log") if re.search(r" PQ_(START|STOP|DONE) ?", l)][-1:]
    seg = sum((x / "out/s06_curves/amp3_3p0m" / s / "SEG_VERIFIED.json").is_file() for s in SEGS)
    if not last or " PQ_DONE rows" not in last[0] or seg != 8 or running("pos06/pkg/[p]os_queue.py"):
        return ["rows %d of 8%s" % (seg, " STOPPED" if last and " PQ_STOP" in last[0] else "")]
    return []


def wait(word, missing):
    t0, said = time.time(), None
    while True:
        m = missing()
        if m != said:
            say(word + "_WAIT", "; ".join(m) or "nothing")
            said = m
        if not m:
            return True
        if time.time() - t0 > LIMIT_S:
            say(word + "_STOP waited %d s: report" % LIMIT_S)
            return False
        time.sleep(POLL_S)


def ended(work):
    """How the last start of an instance ended: done, limit, other, or None while it wrote no end."""
    t = lines(work / "queue.log")
    t = t[max([k for k, l in enumerate(t) if " ZQ_START " in l] or [0]):]
    if any(" ZQ_STOP " in l for l in t):
        return "limit" if any(" ZQ_STOP " + LIMIT_WORDS in l for l in t) else "other"
    return "done" if any(" ZQ_DONE " in l for l in t) else None


def zero(x):
    W, started = x / "run_s06_gpu0", 0
    say("G0_START")
    if not wait("G0", lambda: rows_missing(x)):
        return 4
    if (W / "HOLD").exists():
        os.rename(W / "HOLD", W / "HOLD_20261214_lifted_by_CL1190")
        say("G0_HOLD_RENAMED")
    while True:
        if running("[z]ero_queue.py 241g0 "):
            time.sleep(POLL_S)
            continue
        how = ended(W)
        if how == "done":
            say("G0_DONE")
            return 0
        if how != "limit" or started:
            say("G0_STOP the instance 241g0 ended:", how, "starts", started, ": report")
            return 4
        for l in lines(x / "pkg/PACKAGE_SHA256_R4.txt"):
            h, n = l.split("  ")
            if hashlib.sha256((x / "pkg" / n).read_bytes()).hexdigest() != h:
                say("G0_STOP package digest of", n, ": report")
                return 4
        started += 1
        say("G0_STARTED 241g0 again in its own work folder")
        with open(W / "queue.log", "ab") as f:
            rc = subprocess.run([sys.executable, "-I", "-B", "zero_queue.py", "241g0", str(x / "fix_cert32_r2/CONFIG_241_GPU0.json")], cwd=x / "pkg", stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
            f.write(("RUN_241_GPU0_END rc %d %s\n" % (rc, time.strftime("%Y-%m-%dT%H:%M:%S%z"))).encode())


def release(x):
    W, C, Z, name = x / "run_s06_gpu1b", x / "run_s06", x / "out/s06_zero/zero", "seg_1500_2250"
    say("RG_START")
    if not wait("RG", lambda: ["241g1 is alive"] if running("[z]ero_queue.py 241g1 ") else ["241g1 wrote no end"] if ended(W) is None else []):
        return 4
    claim, why = C / "claims" / GIVEN, []
    if ended(W) != "limit":
        why.append("241g1 ended otherwise: " + ended(W))
    if not claim.is_file() or claim.read_text().split(" ")[1:2] != ["241g1"]:
        why.append("the claim is not in the name of 241g1")
    why += ["%s exists" % p for p in (Z / "writing_241g1" / name, Z / name, W / "ledgers" / ("zero_06_" + name)) if p.exists()]
    if (C / "claims_given_back" / GIVEN).exists():
        why.append("given back before")
    if why:
        say("RG_STOP nothing is given back:", "; ".join(why), ": report")
        return 4
    (C / "claims_given_back").mkdir(exist_ok=True)
    os.rename(claim, C / "claims_given_back" / GIVEN)
    say("RG_RELEASED", GIVEN, "claims left:", " ".join(sorted(p.name for p in (C / "claims").iterdir())))
    return 0


def pad(x):
    P = x / "pos06"

    def missing():
        g = [l for l in lines(P / "zero_g0.log") if " G0_" in l][-1:]
        return rows_missing(x) + (["multi-object run"] if running("cl1005_multiobj/[w]omd") else []) + \
            ([] if g and " G0_DONE" in g[0] and not running("[z]ero_queue.py 241g0 ") else ["zero rows on GPU0%s" % (" STOPPED" if g and " G0_STOP" in g[0] else "")])
    say("W4_START")
    if not wait("W4", missing):
        return 4
    sys.path.insert(0, str(P / "pkg"))
    import zero_queue as Q
    if hashlib.sha256((P / "pad3_s0.py").read_bytes()).hexdigest() != "76b0b783c59f5df92de4be2aeafe9d78be42f082bf84f2d8cd8dc062762280ed":
        say("W4_STOP digest of pad3_s0.py : report")
        return 4
    c = json.loads((P / "pkg/CONFIG_POS06.json").read_bytes())
    (P / "pad4").mkdir()
    c.update(work=str(P / "pad4"), gpu_uuid=GPU0)
    q = Q.Queue("241pad", c)
    try:
        q.card(0)
    except Q.Stop as e:
        say("W4_STOP", e, ": report")
        return 4
    say("W4_RUN")
    with open(P / "pad4/pad.log", "xb") as f:
        rc = subprocess.run(q.argv("06", P / "pad3_s0.py", [], False), cwd=c["runtime"]["06"], env=q.env("06", {"LOOK_RUNTIME": c["runtime"]["06"], "LOOK_STEP": "1", "LOOK_OUT": str(P / "pad4/S0.txt")}), stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
    say("W4_END rc", rc)
    return rc


if __name__ == "__main__":
    sys.exit({"zero": zero, "release": release, "pad": pad}[sys.argv[1]](Path(sys.argv[2])))
PYEND
[ "$(sha256sum < waiters_241.py | cut -d' ' -f1)" = 5f9e1f70d8d00d56dc413490590abeb0fc61230ec06b3d40e985650bb204616a ]; echo DIGEST_OK
tmux kill-session -t =mtr06_pad3; sleep 2; if pgrep -u thsxw -f 'wait_[p]ad3.py' > /dev/null; then echo "REFUSED the old waiter is alive"; exit 3; fi; [ ! -e pad3 ]; echo "$(date -Iseconds) W3_ENDED by CL1190, replaced by waiters_241.py pad" >> pad3_job.log; echo OLD_WAITER_ENDED
for u in "zero mtr06_wait_g0 zero_g0.log" "release mtr06_wait_g1 release_g1.log" "pad mtr06_wait_pad pad4_job.log"; do set -- $u; tmux new-session -d -s $2 -c $X/pos06 "/usr/bin/python3 -I -B waiters_241.py $1 $X 2>&1 | tee $3"; done
sleep 8; tail -n 3 zero_g0.log release_g1.log pad4_job.log; tmux ls | grep mtr06; echo "SEND_END $(date -Iseconds)"
