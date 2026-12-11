"""Extract the original S10 forwarding, decisions and terminal receipt from recorded metadata."""
import hashlib
import json
from pathlib import Path

out = Path(__file__).resolve().parent
cuts = {'hq': 12543, 'remote': 2360, 'matrix': 1832, 'tables': 2350}
selected = {12450:'original_forward',12506:'initial_request',12508:'initial_denial',
            12579:'retry_authorization',12602:'retry_invocation',12604:'session_44304',
            13513:'terminal_wait',13516:'wrapper_exit_1',13521:'entry_error_readback',
            13526:'main_error_readback'}
index = {}
for who, cut in cuts.items():
    d = json.loads((out/(who+'.json')).read_bytes())
    index[who] = {k:r for k,r in d['tool_calls'].items() if r['line'] > cut}
with (out/'DELTA_CALLS.json').open('x',encoding='utf-8') as f:
    json.dump(index,f,ensure_ascii=False,indent=2)
original = Path(json.loads((out/'hq.json').read_bytes())['source'])
rows = []
for n, line in enumerate(original.open('rb'),1):
    if n in selected:
        fn = selected[n]+'.jsonl'
        with (out/fn).open('xb') as f:f.write(line)
        rows.append({'original_line':n,'file':fn,'sha256':hashlib.sha256(line).hexdigest()})
for n,fn in ((12506,'REJECTED_REQUEST.jsonl'),(12508,'REJECTION_RESPONSE.jsonl')):
    assert (out/(selected[n]+'.jsonl')).read_bytes()==(out.parent/'final_01'/fn).read_bytes()
assert len(rows)==len(selected)
with (out/'EXTRACT_INDEX.json').open('x',encoding='utf-8') as f:
    json.dump(rows,f,indent=2)
print({k:len(v) for k,v in index.items()},len(rows))
