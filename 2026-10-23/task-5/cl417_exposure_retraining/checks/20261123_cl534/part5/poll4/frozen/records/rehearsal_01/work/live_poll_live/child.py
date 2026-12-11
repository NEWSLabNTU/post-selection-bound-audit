import sys, types
src, base, rd, ticks = sys.argv[1:]
P = types.ModuleType("poll4")
P.__file__ = src
with open(src, "rb") as f:
    exec(compile(f.read(), src, "exec"), P.__dict__)
P.PHASE_B = base + "/phase_b"; P.WRAPPER = P.PHASE_B + "/ssh_log.py"; P.PROBE = base + "/probe.sh"
P.PROBE_SHA, P.WRAPPER_SHA = P.sha(P.PROBE), P.sha(P.WRAPPER); P.MIN_INTERVAL_S = 1
sys.exit(P.main(["run", rd, ticks, "1"]))
