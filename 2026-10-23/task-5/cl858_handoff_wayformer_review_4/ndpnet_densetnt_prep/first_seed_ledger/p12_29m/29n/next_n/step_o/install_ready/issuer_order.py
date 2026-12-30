"""The caller must receive both exact digests and the order name separately from the
coordinator on the original channel. Never take expected hashes from local copies."""
from pathlib import Path
from hashlib import sha256
import re,time
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
REQUEST='994f1fe57b47214547c6b7d4183639c86f91e584e7b87fa698b6dd752c8ff374'
def check(x,key):
    if not x:raise ValueError(key)
def h(b):return sha256(b).hexdigest()
def binder(md,receipt,expected,receipt_pin,software,now):
    check(h(md)==expected and h(receipt)==receipt_pin,'external-pins')
    lines=receipt.decode('utf8').splitlines()
    check(lines[0].startswith('commit_gate v6 on ') and lines[-1]=='RESULT: PASS'
          and lines[1]=='draft sha256 after fill: '+expected,'receipt')
    rows=md.decode('utf-8-sig').splitlines()
    check([x for x in rows if x.startswith('Action:')]==['Action: run'],'action')
    found=[x.split(' | ') for x in rows if x.startswith('NDP_INSTALL_ONCE')]
    check(len(found)==1 and len(found[0])==10,'unique')
    r=found[0]
    check(r[:6]==['NDP_INSTALL_ONCE','ND29O-SW01','ND29O-local','1','241','180']
          and r[8:]==[REQUEST,software],'scope')
    check(r[6].isdigit() and r[7].isdigit() and int(r[6])<=now<int(r[7]),'window')
    return int(r[7])
def authorize(name,expected,receipt_pin):
    check(re.fullmatch(r'[a-zA-Z0-9_-]+\.md',name),'basename')
    md=A/name
    receipt=A/('CLAIMS_'+md.stem+'.txt')
    check(md.resolve()==md and receipt.resolve()==receipt,'link')
    return binder(md.read_bytes(),receipt.read_bytes(),expected,receipt_pin,
                  h((D/'dispatch_live.ps1').read_bytes()),int(time.time()))
if __name__=='__main__':
    import sys,json
    try:
        end=authorize(*json.load(sys.stdin))
        print(end)
    except BaseException:sys.exit(1)
