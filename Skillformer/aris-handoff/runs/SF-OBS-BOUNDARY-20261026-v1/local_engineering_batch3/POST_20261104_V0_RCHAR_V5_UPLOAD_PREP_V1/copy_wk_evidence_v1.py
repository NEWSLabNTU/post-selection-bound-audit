"""Copy only the already-approved WK coexistence evidence into this package."""
import hashlib
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent
SOURCES=[
 (ROOT/"POST_20261103_WK_COEXISTENCE"/"WK_COEXISTENCE_DECISION_V2.json",
  HERE/"WK_COEXISTENCE_DECISION_V2.json","b66107563a3516a8dab4e485502af6255d605d49f9782394a78182db07745a58"),
 (ROOT/"CLOCK_GENERIC_V1"/"scaleout_clock_remeasure_wk1103b"/"OTHER_MAINLINE_REPLY_V1.md",
  HERE/"OTHER_MAINLINE_REPLY_V1.md","37d21c65add7bbe1d8ab9f1441a5d0042c0c69b14ff52474bb79039343f1378d")]
for source,target,want in SOURCES:
    raw=source.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=want: raise RuntimeError("source SHA differs")
    with open(target,"xb") as handle: handle.write(raw)
