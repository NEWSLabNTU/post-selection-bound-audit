# CL720 check 00: SHA-256 of the dispatch file against the value the user gave in chat.
import hashlib, sys, datetime
P = r"D:\Codex\2026-10-23\task-5\cl720_planted_zero_seeds_consultation\DISPATCH_CL720_PRESEND_REVIEW_AND_FABLE_CALL.md"
EXPECT = "6733a764d8f965eeb08bcd975fec0e52c3ca06c19b90ae3a4de93b0c4d6dc94f"
h = hashlib.sha256(open(P, "rb").read()).hexdigest()
print("time", datetime.datetime.now().isoformat(timespec="seconds"))
print("file", P)
print("expected", EXPECT)
print("actual  ", h)
print("RESULT", "MATCH" if h == EXPECT else "MISMATCH")
sys.exit(0 if h == EXPECT else 1)
