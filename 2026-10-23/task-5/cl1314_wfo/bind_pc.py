"""PC-only materialization after manual authentication of all original clearances.
No SSH, no approval by digest, no simulated grants. All artifacts are exclusive.
"""
from pathlib import Path
import argparse, base64, hashlib, json, os, datetime

B=Path(__file__).resolve().parent
K=B.parent/'cl1307_keyan10'
MH='1b34aed14ec80fe887a1ed63cb9af2860e5c0913ed2cf07f66c6963004422b5f'
ZH='d45b068a096eca062ce6949648e81b89507bde926c360d2f54a176ecbd3246cf'
RUN='WF-O-CL1307-a01'
def digest(b):return hashlib.sha256(b).hexdigest()
def put(name,data):
    with (B.parent/'cl1307_wfo_a01'/name).open('xb') as f:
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
RULE='0d5a15541a8bedce5739d30757863549fe503123f07791b5d398e7d02dc204be'
RULE_CLAIMS='b23601382495c2b6cf6492740991358c6b87d994a5060a88ae320f52b124dc4e'
def verify_sequence(g,ok):
    q=g['sequence']
    ok(g['rule']==RULE and g['rule_claims']==RULE_CLAIMS)
    ok(q['run']==g['run']==RUN and q['gpu']==g['gpu'] and q['rule']==RULE)
    ok(q['site_receipt']==g['site_receipt'] and q['mtr06_release']==g['mtr06_release'])
    ok(q['mtr06_readback'] is True and q['mtr06_accepted'] is True and q['gpu0_released'] is True)
    ok(q['wf_o_ready'] is True and q['priority']==g['priority'])
    if g['priority']=='WF_O_FIRST':
        ok(q['before_H'] is True and q['hp07_ready'] is True)
        ok(q['only_O_missing'] is True and q['handover_after_O'] is True)
        for k in ('code','independent','restricted_output','site'):
            ok(q['non_O_complete'][k] is True)
    elif g['priority']=='CLEARED_GAP':
        ok(q['before_H'] is True and q['hp07_ready'] is False and q['handover_after_O'] is True)
        budget=q['seconds']
        costs=[budget[k] for k in ('load','forward','readback','io','handover')]
        ok(all(type(x) is int and x>0 for x in costs+[budget['gap']]))
        ok(sum(costs)<=budget['gap'])
    else:
        ok(g['priority']=='AFTER_HP07' and q['hp07_finished'] is True and q['hp07_released'] is True)

def materialize():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--priority',choices=['AFTER_HP07','CLEARED_GAP','WF_O_FIRST'],required=True)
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
    order=B.parent/'cl_mainline_next_after1313_20261216'
    checked(order/'NEXT_KEYAN10_AFTER_CL1313.md',RULE)
    checked(order/'CLAIMS_NEXT_KEYAN10_AFTER_CL1313.txt',RULE_CLAIMS)
    grant.update(rule=RULE,rule_claims=RULE_CLAIMS)
    paths={}
    for key in refs:
        path,h=args[key]
        p=Path(path).resolve(strict=True)
        require(p!=(B.parent/'cl1307_wfo_a01'/'SITE_EVIDENCE.json').resolve())
        checked(p,h)
        grant[key]=h
        paths[key]=str(p)
    grant['sequence']=json.loads(checked(Path(paths['priority_confirmation']),grant['priority_confirmation']))
    verify_sequence(grant,require)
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
