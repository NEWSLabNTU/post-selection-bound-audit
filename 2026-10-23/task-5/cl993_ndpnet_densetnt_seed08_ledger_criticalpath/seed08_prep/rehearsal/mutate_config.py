"""Write a copy of a waiter config with top-level keys replaced (rehearsal must-fail and pre-step cases).
Usage: python3 -B mutate_config.py <in> <out (new)> <json object of keys to set>"""
import json
import sys
from pathlib import Path

cfg = json.loads(Path(sys.argv[1]).read_text())
cfg.update(json.loads(sys.argv[3]))
with open(sys.argv[2], 'x', encoding='utf-8', newline='\n') as f:
    json.dump(cfg, f, indent=1, sort_keys=True)
    f.write('\n')
