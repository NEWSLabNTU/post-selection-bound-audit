"""Raw decoding/tokenizer/parser diagnostics; no acceptance decisions."""
from pathlib import Path
import hashlib,io,json,sys,tokenize
C=Path(__file__).resolve().parent;R=C/'records';p=C/'assemble_stop_report.py';raw=p.read_bytes();rows=[]
rows.append(dict(executable=sys.executable,sha256=hashlib.sha256(raw).hexdigest(),first_bytes=repr(raw[:180])))
for name,fn in [('detect_encoding',lambda:tokenize.detect_encoding(io.BytesIO(raw).readline)),('decode_utf8',lambda:len(raw.decode('utf-8'))),('compile_bytes',lambda:compile(raw,str(p),'exec').co_name),('compile_text',lambda:compile(raw.decode('utf-8'),str(p),'exec').co_name)]:
    try:rows.append(dict(operation=name,result=repr(fn())))
    except BaseException as exc:rows.append(dict(operation=name,error=repr(exc)))
with (R/'REPORT_PARSER_RAW.json').open('x',encoding='utf-8') as f:json.dump(rows,f,indent=2)
print(json.dumps(rows),flush=True)
