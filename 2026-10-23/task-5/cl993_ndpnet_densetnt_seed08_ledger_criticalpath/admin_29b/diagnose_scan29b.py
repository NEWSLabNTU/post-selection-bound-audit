"""Raw lines only for the first 29B local command scan diagnostic."""
from pathlib import Path

where = Path(__file__).resolve().parent
for name,keys in (
    ('records/scan.post', ('REQUEST_118_29B_01.sh', 'Traceback','AssertionError','exit observed=')),
    ('scan29b.py', ("'run'", 'op=f.attr', 'if op in ops', 'hits.append', "want={'fixture29b", 'unusual calls')),
    ('REQUEST_118_29B_01.sh', ('def run(', 'def response(', 'line = run(', 'fs.open(', 'status, line = response('))
):
    for n,line in enumerate((where/name).read_text(encoding='utf8').splitlines(),1):
        if any(token in line for token in keys):
            print(name, n, line,flush=True)
