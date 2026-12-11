"""Raw parser/encoding observations; does not execute the failed harness."""
from pathlib import Path
import hashlib,json,sys,tokenize,time
C=Path(__file__).resolve().parent;R=C/'records';p=C/'prelaunch_static.py';body=p.read_bytes()
data=dict(at=time.time(),python=sys.version,executable=sys.executable,source_sha256=hashlib.sha256(body).hexdigest(),line_lengths=[len(x) for x in body.splitlines()])
with p.open('rb') as f:data['detected_encoding']=tokenize.detect_encoding(f.readline)[0]
for name,value in [('bytes',body),('decoded_utf8',body.decode('utf-8'))]:
    try:
        code=compile(value,str(p),'exec');data[name]=dict(type=type(code).__name__,names=code.co_names)
    except BaseException as exc:data[name]=dict(exception=repr(exc))
data['diagnostic_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
with (R/'prelaunch_parser.diagnostic.json').open('x',encoding='utf-8') as f:json.dump(data,f,indent=2)
print(json.dumps(data))
