"""Closed, named administrative inputs for 29Q part 3. Work from the T5 directory."""
from pathlib import Path
import hashlib
import json
import sys

HERE = Path(__file__).resolve().parent
def sha(blob):
    return hashlib.sha256(blob).hexdigest()
def ck(name,a,b):
    print(name,'observed',a,'expected',b,flush=True)
    if a != b:
        raise SystemExit(1)
def main():
    here = Path(__file__)
    spec = HERE/'basis_q2.json'
    ck('script',sha(here.read_bytes()),sys.argv[1])
    ck('inputs',sha(spec.read_bytes()),sys.argv[2])
    data=json.loads(spec.read_bytes())
    pins={}
    contents={}
    for i,p,h in data['evidence']:
        contents[i]=Path(p).read_bytes()
        ck('C%d'%i,sha(contents[i]),h)
        pins[i]=h
    for i,j in data['receipts']:
        lines=contents[j].decode('utf-8-sig').splitlines()
        ck('filled %d'%i,lines[1],'draft sha256 after fill: '+pins[i])
        ck('receipt %d'%i,lines[-1],'RESULT: PASS')
    ck('current scope',contents[7302].decode('utf-8-sig').splitlines()[2],
       'claims: 25 (deferred to executor: 0)')
    ck('prior module count',len(set(n for i,n in data['modules'])),18)
    ck('script after',sha(here.read_bytes()),sys.argv[1])
    ck('inputs after',sha(spec.read_bytes()),sys.argv[2])
    print('PASS',len(pins),'originals',len(data['receipts']),'receipts')
if __name__=='__main__':
    main()
