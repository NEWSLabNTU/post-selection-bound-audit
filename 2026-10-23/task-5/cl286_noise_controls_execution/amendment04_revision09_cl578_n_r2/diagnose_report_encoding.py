"""Raw local assembler-byte diagnostic only; does not rerun restart tests."""
from pathlib import Path
import hashlib,json,sys
C=Path(__file__).resolve().parent;R=C/'records';p=C/'assemble_stop_report.py';raw=p.read_bytes();rows=[]
for number,line in enumerate(raw.splitlines(),1):
    try:line.decode('utf-8')
    except UnicodeDecodeError as exc:rows.append(dict(line=number,start=exc.start,end=exc.end,reason=exc.reason,hex=line.hex(),near=repr(line[max(0,exc.start-40):exc.end+40])))
with (R/'REPORT_ENCODING_RAW.json').open('x',encoding='utf-8') as f:json.dump(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),invalid_utf8_lines=rows),f,indent=2)
print(json.dumps(dict(path=str(p),sha256=hashlib.sha256(raw).hexdigest(),invalid_utf8_lines=rows)),flush=True)
