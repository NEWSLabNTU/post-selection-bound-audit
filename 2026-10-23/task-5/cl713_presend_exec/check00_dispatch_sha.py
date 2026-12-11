# CL713 check 00: SHA-256 of the dispatch file against the value given by the starting session.
import hashlib, sys, datetime
P = r"D:\Codex\2026-10-23\task-5\cl713_batch_position_consultation\DISPATCH_CL713_PRESEND_REVIEW_AND_FABLE_CALL.md"
EXPECT = "69990f0622ece40be914bf082fc840d731812b82c06eda4de3cf83c7e8ef7afc"
h = hashlib.sha256(open(P, "rb").read()).hexdigest()
print("time", datetime.datetime.now().isoformat(timespec="seconds"))
print("file", P)
print("expected", EXPECT)
print("actual  ", h)
print("RESULT", "MATCH" if h == EXPECT else "MISMATCH")
sys.exit(0 if h == EXPECT else 1)
