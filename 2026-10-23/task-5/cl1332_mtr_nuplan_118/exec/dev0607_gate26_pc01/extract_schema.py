"""Supplement 01. Replace the first-line pipeline with one whole-file decode.
Only print key structure, file-role names and a1. Never follow a reference."""
from pathlib import Path
import hashlib,json,sys
here=Path(__file__).resolve().parent
sys.stdout=(here/'records/schema02.txt').open('x',encoding='utf8')
src=here.parent/'scoring_prelaunch/r3/bundle_s06/candidate_01/S03_INPUTS.json'
raw=src.read_bytes()
pin='56e7527fdb2db98f58fb2b1314dccbd59bfa53d8f5ec675986c7ba85ef1a9af9'
got=hashlib.sha256(raw).hexdigest()
print('S03 expected',pin,'observed',got,flush=True)
if got!=pin: raise SystemExit(1)
obj=json.loads(raw)
print('top level',type(obj).__name__)
if isinstance(obj,dict):
    for k,v in obj.items():
        print(k,type(v).__name__,list(v) if isinstance(v,dict) else '')
    if 'a1' in obj: print('a1',obj['a1'])
print('parsed once; referenced files opened: 0')
