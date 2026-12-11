# CL720 r2 check 00: SHA-256 of the r2 dispatch file against the value the user gave in chat.
import hashlib, sys, datetime
P = r"D:\Codex\2026-10-23\task-5\cl720_planted_zero_seeds_consultation\DISPATCH_CL720_R2_PRESEND_REVIEW_AND_FABLE_CALL.md"
EXPECT = "9ec70fc975e1961fa6f80eaac5651411103ed4e6510648573b71f1bd4b841f72"
h = hashlib.sha256(open(P, "rb").read()).hexdigest()
print("time", datetime.datetime.now().isoformat(timespec="seconds"))
print("file", P)
print("expected", EXPECT)
print("actual  ", h)
print("RESULT", "MATCH" if h == EXPECT else "MISMATCH")
sys.exit(0 if h == EXPECT else 1)
