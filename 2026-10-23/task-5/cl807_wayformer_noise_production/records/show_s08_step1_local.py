"""Print the CL807_S08_STEP1 JSON of records/S08_STEP1_READINGS_RAW.txt, indented, and save it beside the raw file
as records/S08_STEP1_READINGS_JSON.txt (mode x). Reads nothing else.
usage: python -I -B show_s08_step1_local.py
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
raw = (HERE / 'S08_STEP1_READINGS_RAW.txt').read_text(encoding='utf-8')
lines = [l for l in raw.splitlines() if l.startswith('CL807_S08_STEP1 ')]
if len(lines) != 1:
    raise SystemExit(f'expected one CL807_S08_STEP1 line, found {len(lines)}')
doc = json.loads(lines[0][len('CL807_S08_STEP1 '):])
text = json.dumps(doc, indent=1, sort_keys=True, ensure_ascii=True) + '\n'
with (HERE / 'S08_STEP1_READINGS_JSON.txt').open('x', encoding='utf-8', newline='\n') as handle:
    handle.write(text)
print(text, end='')
