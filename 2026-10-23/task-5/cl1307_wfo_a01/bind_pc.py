"""PC-only materialization after manual authentication of all original clearances.
No SSH, no approval by digest, no simulated grants. All artifacts are exclusive.
"""
from pathlib import Path
import argparse, base64, hashlib, json, os, datetime

B=Path(__file__).resolve().parent
K=B.parent/'cl1307_keyan10'
MH='8bd0e92e264697f2c8ce3c8313ba798ad8b5c36570acc863bbb7b9fe631daa6c'
ZH='3f401e83a61f6d1a9bd0ac131ef3a7470fe564d6fd2e7ac714de65ca44bbfdb4'
RUN='WF-O-CL1307-a01'
def digest(b):return hashlib.sha256(b).hexdigest()
def put(name,data):
    with (B/name).open('xb') as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
def wire(j):return (json.dumps(j,sort_keys=True,separators=(',',':'))+'\n').encode()
def require(ok):
    if not ok:raise SystemExit('HOLD')
def checked(p,h):
    raw=p.read_bytes()
    require(bool(raw) and digest(raw)==h)
    return raw
def materialize():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--priority',choices=['AFTER_HP07','CLEARED_GAP'],required=True)
    refs=('review','site_receipt','mtr06_release','priority_confirmation')
    for key in refs:parser.add_argument('--'+key,nargs=2,metavar=('ORIGINAL','SHA256'),required=True)
    args=vars(parser.parse_args())
    z=checked(B/'WF_O_ENTRY.zip',ZH)
    checked(B/'entry/FILES.json',MH)
    grant=dict(run=RUN,state='ACTIVE_ONCE',operator='01a27483-73bf-7a93-9cc9-e91ebdeb2a23',
               manifest=MH,gpu='GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f',priority=args['priority'],
               owner='b24cf9247928eaad8b6341e24e3c1d9f8fec8171f1a439c47022777cbb0e65e5',
               request='ba82e97697462e4a6b6ec67d5a80c1189f63e4cf8095c46816e19954826839ec',
               claims='1412aca1fed041ae1fe40b8029863bcf222bec63a224334782c004237e92abb0')
    for key,n in [('owner','OWNER_NEXT_CL1307.txt'),('request','REQUEST_NEXT_CL1307_r2.md'),('claims','CLAIMS_REQUEST_NEXT_CL1307_r2.txt')]:
        checked(K/n,grant[key])
    paths={}
    for key in refs:
        path,h=args[key]
        p=Path(path).resolve(strict=True)
        require(p!=(B/'SITE_EVIDENCE.json').resolve())
        checked(p,h)
        grant[key]=h
        paths[key]=str(p)
    pc=wire(dict(scope=grant,originals=paths,package=ZH,issued=datetime.datetime.now().astimezone().isoformat(),
                 dispatch_source=digest((B/'dispatch.sh').read_bytes()),binder=digest(Path(__file__).read_bytes())))
    put('ACTIVE.json',pc)
    grant['pc_prerecord']=digest(pc)
    raw=wire(grant)
    put('GRANT.json',raw)
    body=(B/'dispatch.sh').read_text(encoding='utf8')
    for tag,value in [('ZIP_BYTES',base64.b64encode(z).decode()),('GRANT_BYTES',base64.b64encode(raw).decode()),
                      ('GRANT_SHA',digest(raw))]:
        require('@'+tag+'@' in body)
        body=body.replace('@'+tag+'@',value)
    put('SEND_ONCE.sh',body.encode())
if __name__=='__main__':materialize()
