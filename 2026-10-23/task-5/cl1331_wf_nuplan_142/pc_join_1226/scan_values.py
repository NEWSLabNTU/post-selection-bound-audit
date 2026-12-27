"""Only display the recorded tool heads and source fragments for two flagged calls."""
import json
from pathlib import Path
here=Path(__file__).resolve().parent
src=Path.home()/'.codex/sessions/2026/12/13/rollout-2026-12-13T22-01-31-01a26fb5-7104-7da0-8102-6bb476b7b4fa.jsonl'
with (here/'records/scan_values.txt').open('x',encoding='utf8') as f:
    for line in (here/'records/scan.txt').read_text('utf8').splitlines():
        if line.startswith(('17073 ','17197 ','End line')):print(line,file=f)
    with src.open('rb') as fp:
        for n,raw in enumerate(fp,1):
            if n>17197:break
            if n in [17073,17197]:
                code=json.loads(raw)['payload']['input'].splitlines()
                print(n,code[0],file=f)
                for i,x in enumerate(code,1):
                    if x.strip()=='del buf' or x.startswith(('actions=re.compile','bad=re.compile','await eval(load("runJ"))')):
                        print(i,x,file=f)
