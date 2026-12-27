"""On 139, inside tmux, CPU only at nice 19 (CL1123 Z-5): check K over every planned segment and arm of the seeds. N parts side by side; each part runs k_tags.py run and
then k_tags.py read. The first part that does not pass ends it: no further part starts.
usage: nice -n 19 python3 -I -B run_k.py CONFIG.json OUT_DIR WORKERS SEED [SEED ..]     a part whose RESULT json exists is not run again
Arms with the programs that compute them: 0.1 m (both hosts) and N2 0.01 m: noise_reg.py; N2 0.01 m of seed 08 on 133: noise_share.py; curves 0.3, 1.0 and
3.0 m: noise_share.py on 133, noise_curve.py on 139 - which host computes a segment is decided while the queue runs, so both programs are checked on all of it."""
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

S = ("06", "07", "08")
ARMS = [("noise_reg", "0p1m", "0.1", S), ("noise_reg", "n2_0p01m", "0.01", S), ("noise_share", "n2_0p01m", "0.01", ("08",))] + \
       [(p, n, a, S) for p in ("noise_share", "noise_curve") for n, a in (("1", "0.3"), ("2", "1.0"), ("3", "3.0"))]


def log(*a):
    print(time.strftime("%Y-%m-%dT%H:%M:%S%z"), *a, flush=True)


def main():
    c, out, workers, seeds = json.loads(Path(sys.argv[1]).read_text()), Path(sys.argv[2]), int(sys.argv[3]), sys.argv[4:]
    home, failed = Path(c["home"]), []
    (out / "results").mkdir(parents=True, exist_ok=True)

    def part(job):
        seed, (prog, name, amp, _), lo, hi = job
        tag = "s%s_%s_%s_%04d_%04d" % (seed, prog, name, lo, hi)
        res, d = out / "results" / (tag + ".json"), c["runtime"][seed]
        if failed or res.exists():
            return res
        k = 1
        while (out / ("%s_a%d" % (tag, k))).exists():
            k += 1
        seg, t = out / ("%s_a%d" % (tag, k)), time.time()
        env = {x: os.environ[x] for x in ("PATH", "HOME", "USER", "LANG") if x in os.environ}
        env.update(PYTHONPATH=":".join([str(home)] + [d + "/" + p for p in ("shared/code/derived", "shared/repos/MetaDrive", "shared/repos/ScenarioNet", "tools")]), CURVE_SEED=seed,
                   CUBLAS_WORKSPACE_CONFIG=":4096:8", CUDA_DEVICE_ORDER="PCI_BUS_ID", PYTHONHASHSEED="202610" + seed, PYTORCH_CUDA_ALLOC_CONF="expandable_segments:True", CUDA_VISIBLE_DEVICES="",
                   OMP_NUM_THREADS="1", MKL_NUM_THREADS="1", OPENBLAS_NUM_THREADS="1")
        py = d + "/runtime/bin/python"
        with open(str(seg) + ".log", "wb") as f:
            rc = subprocess.run([py, "-Bu", str(home / "k_tags.py"), "run", prog, d, str(seg), seed, name, amp, str(lo), str(hi)], cwd=d, env=env, stdin=subprocess.DEVNULL, stdout=f, stderr=subprocess.STDOUT).returncode
            f.flush()
            rc2 = subprocess.run([py, "-I", "-B", str(home / "k_tags.py"), "read", d + "/full_inputs", str(seg), seed, name, amp, str(lo), str(hi), str(res) + ".new"], cwd=d, stdin=subprocess.DEVNULL, stdout=f,
                                 stderr=subprocess.STDOUT).returncode if rc == 0 else None
        if rc == 0 and rc2 == 0:
            os.rename(str(res) + ".new", res)
        else:
            failed.append(tag)
        log("K_PART", "PASS" if rc == 0 and rc2 == 0 else "NOT_PASSED rc %s %s" % (rc, rc2), tag, round(time.time() - t, 1), "s")
        return res

    jobs = [(s, a, lo, min(lo + 750, 5858)) for a in ARMS for s in seeds if s in a[3] for lo in range(0, 5858, 750)]
    log("K_START parts", len(jobs), "workers", workers, "seeds", " ".join(seeds))
    with ThreadPoolExecutor(workers) as pool:
        results = list(pool.map(part, jobs))
    if failed:
        log("K_STOP", " ".join(failed), ": report")
        return 4
    worst = 0
    for prog in sorted({j[1][0] for j in jobs}):   # within one program every arm of a seed is covered once
        r = subprocess.run([c["runtime"][seeds[0]] + "/runtime/bin/python", "-I", "-B", str(home / "k_tags.py"), "sum", c["runtime"][seeds[0]] + "/full_inputs/INPUT.json"] +
                           [str(p) for j, p in zip(jobs, results) if j[1][0] == prog], capture_output=True, text=True)
        worst = max(worst, abs(r.returncode))
        print("\n".join("%s %s" % (prog, x) for x in (r.stdout + r.stderr).splitlines()), flush=True)
    log("K_DONE rc", worst)
    return worst


if __name__ == "__main__":
    sys.exit(main())
