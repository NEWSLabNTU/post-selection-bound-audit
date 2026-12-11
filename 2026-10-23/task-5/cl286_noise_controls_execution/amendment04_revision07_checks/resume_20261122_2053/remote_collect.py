"""Use the retained collector unchanged, with exactly the authorized run ID."""
from pathlib import Path
import json,runpy
C=Path(__file__).resolve().parent
ref=json.loads((C/'reference.json').read_bytes())
runpy.run_path(str(C/'collect_completed.py'),init_globals={'RUN_IDS':[ref['facts']['run_id']]})
