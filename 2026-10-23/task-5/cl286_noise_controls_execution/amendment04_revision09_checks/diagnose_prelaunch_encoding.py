"""Raw bytes only for one unexecuted harness parser error; no verdict."""
from pathlib import Path
import hashlib,json,time
C=Path(__file__).resolve().parent;R=C/'records';p=C/'prelaunch_static.py'
body=p.read_bytes();result=dict(at=time.time(),path=str(p),sha256=hashlib.sha256(body).hexdigest(),length=len(body))
try:
    decoded=body.decode('utf-8');result['decoded_length']=len(decoded)
except UnicodeDecodeError as exc:
    result['decode_error']=dict(start=exc.start,end=exc.end,reason=exc.reason,surrounding_hex=body[max(0,exc.start-80):exc.end+80].hex())
result['non_ascii_lines']=[dict(line=i,hex=line.hex(),replacement_decode=line.decode('utf-8',errors='replace')) for i,line in enumerate(body.splitlines(),1) if any(x>=128 for x in line)]
result['diagnostic_script_sha256']=hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
with (R/'prelaunch_encoding.diagnostic.json').open('x',encoding='utf-8') as f:json.dump(result,f,ensure_ascii=True,indent=2)
print(json.dumps(result,ensure_ascii=True))
