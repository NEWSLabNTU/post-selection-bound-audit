"""Run a single CL470 action; no background loop or automatic restart."""
from pathlib import Path
from datetime import datetime, timezone, timedelta
import json
import sys
import remote

mode = sys.argv[1]
assert mode in ('adjust', 'sample')
base = Path(__file__).resolve().parent
stamp = datetime.now(timezone(timedelta(hours=8))).strftime('%Y%m%dT%H%M%S')
label = 'ionice_' + mode + '_' + stamp
source = (base / 'ionice_observation_remote.py').read_text(encoding='utf-8')
raw = remote.execute(label, 'MODE=' + repr(mode) + '\n' + source, timeout=180)
events = [json.loads(line) for line in raw.splitlines() if line.strip()]
result = events[-1]['evidence']
assert result['success']
path = base / (label + '.json')
path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
after = result['after']
print(json.dumps(dict(evidence=str(path), epoch=after['epoch'], phase=after['phase'],
                     read_bytes=after['read_bytes'], rchar=after['rchar'],
                     targets=after['targets'], changes=len(result['changes']),
                     ionice_before={k:v['stdout'].strip() for k,v in result['ionice_before'].items()},
                     ionice_after={k:v['stdout'].strip() for k,v in result['ionice_after'].items()})))
