"""Print the original timestamp operands for the v1 parser failure."""
import json
from pathlib import Path
import sys

snapshot = json.loads((Path(__file__).parent / "records/local_snapshot.json").read_text(encoding="utf-8-sig"))
print(repr(sys.version))
print(repr(snapshot["observed_taipei"]))
print(repr(snapshot["latest_closed_pair"][0]["contents"].split()[0]))
