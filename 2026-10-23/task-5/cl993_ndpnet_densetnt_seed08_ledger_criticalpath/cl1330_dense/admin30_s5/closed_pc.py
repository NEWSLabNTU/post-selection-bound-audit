"""Original custodian only, after the approved exit has returned success.
PC-only. No invocation of exit, network access, notice or reservation change.
Arguments: terminal SSH number, terminal stdout SHA, exit SSH number, exit241
canonical SHA printed by the approved receiver. No output files or table values.
"""
from pathlib import Path
import contextlib
import hashlib
import importlib.util
import io
import json
import sys

HERE = Path(__file__).resolve().parent
T = HERE.parents[2]
EV = HERE.parent/'join30/event30'
LOG = T/'cl131_post_seed2_tools/phase_b/ssh_log'
C = T/'cl1330_keyan10/t1/exit_custody'
U = '7a699f28497f54088565eb8421e9cc272eae24f285d4aa5f6e7eb02a65c916cc'
J = '8b5063be8d4e3309523640059e686b0b142cf38f5d28dd17b9426dbf8c3c7da8'
REQUEST = 'e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53'
TERM = '02a58d9f49e60bc9c53918144417e525b3341b0cd3a12c4ef5af7fdd2c02aba2'
BOOT = 'a11acd87-d3ec-4314-b818-3d5377592b66'
def need(ok):
    if not ok:
        raise ValueError('hold')
def sha(b):
    return hashlib.sha256(b).hexdigest()
def wire(x):
    return json.dumps(x, sort_keys=True, ensure_ascii=False, allow_nan=False).encode()
def checked(p, h):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_nlink==1)
    b = p.read_bytes()
    need(sha(b)==h)
    return b
def module(p, h):
    checked(p, h)
    spec = importlib.util.spec_from_file_location(p.stem,p)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
def main(tnum, tpin, xnum, xpin):
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode and T==Path.cwd())
    need(10408 < int(tnum) < int(xnum))
    acl = module(C/'owner_only.py','25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064')
    acl.identity()
    checked(C/'exit_pc.py','6a46140e60a1f71e1052daf6a8653a837ae3a95e2aaf795b0bcf28238eb6299e')
    checked(C/'exit_log.py','8c0d826cf0f158762735bde8d95acea0ec566ab23d3fc69ff5552c157deef57e')
    bridge = module(HERE/'bridge_pc.py','b7c6cc20960e95d35c00e24f00f8a9bad2ca99226d04e099bc967aaeef81cb8e')
    live = json.loads(checked(HERE/'live_fields.json','00fd3559af267ecd46d8f0c125b26ae07edde88424e7a07e17e3cfa0173def21'))
    need(live['go']==J and live['boot']==BOOT and live['tick']==44988465)
    checked(HERE/'terminal241_six.sh',TERM)
    def log(n, request):
        d = LOG/(str(int(n))+'_10.4.42.241')
        row = json.loads((d/'meta.json').read_bytes())
        need(row['n']==int(n) and row['host']=='10.4.42.241' and row['rc']==0)
        need(row['request_sha256']==request)
        return d,row
    td,tm = log(tnum,TERM)
    need(tm['stdout_sha256']==tpin)
    src = checked(td/'stdout.txt',tpin)
    term = json.loads(src.removeprefix(b'T1_ADMIN_STATUS '))
    need(src==b'T1_ADMIN_STATUS '+wire(term)+b'\n' and term['state']=='outer_zero')
    need(term['attempt']==live['source_attempt'] and term['session']==live['session'])
    need(term['pid']==live['pid'] and term['outer_pid']==live['outer'])
    need(term['detach_sha']==live['detach_sha'])
    need(term['done']=={k+'-2026100'+s:True for k in ('reserve','closed') for s in '678'})
    acl.hold(EV)
    acl.private(EV,True)
    for f in ('exit241.sent','exit241.sh','exit241.json'):
        acl.private(EV/f,False)
    need((EV/'exit241.sent').read_bytes()==REQUEST.encode())
    checked(EV/'exit241.sh',REQUEST)
    xd = LOG/(str(int(xnum))+'_10.4.42.241')
    acl.hold(xd)
    acl.private(xd,True)
    for f in ('request.txt','stdout.txt','stderr.txt','meta.json'):
        acl.private(xd/f,False)
    _,xm = log(xnum,REQUEST)
    need(tm['end']<=xm['start'])
    rows = [json.loads(line) for line in (LOG/'index.jsonl').read_bytes().splitlines()
            if REQUEST.encode() in line]
    need(rows==[xm])
    # Never copy the receipt or parse the protected log. Compare the wire digest.
    raw = checked(EV/'exit241.json',xpin)
    need(sha(b'T1_ADMIN '+raw+b'\n')==xm['stdout_sha256'])
    v = json.loads(raw)
    need(wire(v)==raw and v['status']=='closed' and v['exit']==term['outer_exit'])
    need(sha(wire(v['detach']))==live['detach_sha'] and v['detach']['accept']==live['ack'])
    need(sha(wire(v['returned']))==term['returned']==v['exit']['returned'])
    need(v['returned']['release'] is False and v['returned']['receipt']==term['complete_sha'])
    need(v['returned']['parent']==live['pid'] and v['returned']['stage']=='241')
    # Only the existence of the server-verified primary is reported. No dependence
    # on supplemental values, no new score, no extra file, no approval flag.
    need(type(v['paper']['primary']) is dict and set(v['paper']['primary'])=={'passing','rows'})
    print('PRIMARY_RECEIVED',xpin,flush=True)
    receipt = dict(status=v['status'],complete=True,release=v['returned']['release'],
                   go=J,detach_sha=term['detach_sha'],outer_exit=v['exit'],
                   returned=term['returned'],exit_sha=term['exit_sha'])
    with contextlib.redirect_stdout(io.StringIO()):
        admin = bridge.closed_fields(U,BOOT,receipt,xpin,prior_live=live,outstanding_without_live=False)
    print('T1_CLOSED_ADMIN',wire(admin).decode())
if __name__=='__main__':
    sys.excepthook = lambda *_: sys.stderr.write('HOLD: preserve originals, no repeat\n')
    main(*sys.argv[1:])
