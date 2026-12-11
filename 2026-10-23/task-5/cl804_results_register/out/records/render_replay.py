"""Replay the unmodified acceptance script against r2 using fresh, isolated fixture paths."""
import sys
from pathlib import Path
R = Path(__file__).resolve().parent
O = R.parent
sys.path[:0] = [str(O),str(R),str(O/"selftest")]
import make_tables_r2
sys.modules["make_tables"] = make_tables_r2
import acceptance
acceptance.HERE = O/"selftest"/"renderer_replay"/"fixtures"
acceptance.main()

