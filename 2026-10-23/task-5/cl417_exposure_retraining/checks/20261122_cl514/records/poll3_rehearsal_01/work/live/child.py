import hashlib, importlib.util, sys
src, base, rd = sys.argv[1:]
s = importlib.util.spec_from_file_location("poll3", src); P = importlib.util.module_from_spec(s); s.loader.exec_module(P)
P.PHASE_B = base + "/phase_b"; P.WRAPPER = P.PHASE_B + "/ssh_log.py"; P.PROBE = base + "/probe.sh"
P.PROBE_SHA, P.WRAPPER_SHA = P.sha(P.PROBE), P.sha(P.WRAPPER); P.MIN_INTERVAL_S = 1
sys.exit(P.main(["run", rd, "32", "1"]))
