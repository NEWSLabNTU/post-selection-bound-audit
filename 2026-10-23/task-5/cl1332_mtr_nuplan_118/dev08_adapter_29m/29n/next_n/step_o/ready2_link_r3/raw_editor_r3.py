from pathlib import Path
import json,hashlib,sys
z=Path(__file__).resolve().parent/'records'
f=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
def digest():return hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
with (z/'raw_editor_r3.txt').open('x',encoding='utf-8') as out:
    print('script before observed',digest(),'expected',sys.argv[1],file=out)
    with f.open('rb') as r:
        for i,b in enumerate(r,1):
            if (b'zero_link_r3' in b and b'pair(p,h,c)' in b and b'raw_editor_r3' not in b) or b'SyntaxError: missing ) after argument list' in b and b'raw_editor_r3' not in b:
                print(i,b.decode('utf-8',errors='replace')[:8500],file=out)
    print('script after observed',digest(),'expected',sys.argv[1],file=out)
