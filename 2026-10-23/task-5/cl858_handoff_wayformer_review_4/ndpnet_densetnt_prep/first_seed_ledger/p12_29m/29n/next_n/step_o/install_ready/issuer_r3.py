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
COMPOSE='65d430fcf3b0fa09cfd2f1d254bdc3f08f221c54a3a7d2dd870b268b6c6e37c7'
RECORD=D/'records/compose.txt'
ENTRY=D/'dispatch_r3.ps1'
def rel(p):return 'T5\\'+str(p.relative_to(T)).replace('/','\\')
def claims(rows):
    delim=chr(96)*3
    check(rows.count(delim+'claims')==1,'claims')
    first=rows.index(delim+'claims')
    block=rows[first+1:]
    check(block and block[-1]==delim and not any(x.startswith(delim) for x in block[:-1]),'claims')
    return block[:-1]
def exact(rows,cid,kind,path,pin):
    found=[x for x in rows if x.split('|',1)[0].strip()==cid]
    check(len(found)==1 and [s.strip() for s in found[0].split('|')]==[cid,kind,rel(path),pin],cid)
def held(record,program,raw,annex,request_path):
    check(h(record)==COMPOSE,'record')
    check(record.splitlines()[0]==('request 255497 '+REQUEST).encode('ascii'),'line')
    check(len(raw)==255497 and h(raw)==REQUEST,'held')
    refs=claims(annex.decode('utf-8-sig').splitlines())
    exact(refs,'C2','exec',request_path,REQUEST)
    exact(refs,'C4','exec',ENTRY,program)
    exact(refs,'C6467','sha',RECORD,COMPOSE)
def material(request,attachment):
    path=Path(request)
    annex=Path(attachment)
    check(path.name=='install55.sh' and annex==path.with_name('ACCESS_ND_R3.md'),'attachment')
    check(all(x.resolve()==x for x in (RECORD,ENTRY,path,annex)),'identity')
    return (h(ENTRY.read_bytes()),RECORD.read_bytes(),path.read_bytes(),annex.read_bytes(),path)
def binder(md,receipt,expected,receipt_pin,now,load):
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
          and r[8:]==['[C6467]','[C6581]'],'scope')
    refs=claims(rows)
    exact(refs,'C6467','sha',RECORD,COMPOSE)
    software,record,raw,annex,request_path=load()
    exact(refs,'C6581','exec',ENTRY,software)
    held(record,software,raw,annex,request_path)
    check(r[6].isdigit() and r[7].isdigit() and int(r[6])<=now<int(r[7]),'window')
    return int(r[7])
def authorize(name,expected,receipt_pin,request,attachment):
    check(re.fullmatch(r'[a-zA-Z0-9_-]+\.md',name),'basename')
    md=A/name
    receipt=A/('CLAIMS_'+md.stem+'.txt')
    check(md.resolve()==md and receipt.resolve()==receipt,'link')
    return binder(md.read_bytes(),receipt.read_bytes(),expected,receipt_pin,
                  int(time.time()),lambda:material(request,attachment))
if __name__=='__main__':
    import sys,json
    try:
        end=authorize(*json.load(sys.stdin))
        print(end)
    except BaseException:sys.exit(1)
