"""Assemble the fixed desktop continuation from the reviewed prior transport."""
from pathlib import Path
import hashlib,os,difflib
d=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
def original(name,h):
    b=(d/name).read_bytes()
    if sha(b)!=h:raise ValueError(name)
    return b.decode()
def new(name,text):
    b=text.encode()
    if name.endswith('.py'):compile(b,name,'exec')
    with (d/name).open('xb') as f:
        if f.write(b)!=len(b):raise OSError()
        f.flush()
        os.fsync(f.fileno())
    print(name,sha(b))
    return sha(b)
old='61492c48a56a09c74ae1d89733ac63bd52f107d37759ae8336d0dab6bf59974a'
v=original('verify_cold30_r2.py',old)
cmd=original('dispatch_pc30_r2.py','60d95e1e1497b3f9ea38ab87f0a29c460da3dba1e5c7724afdd833856ea16795')
v2=v[:v.index('require(not any(os.path.lexists')] + v[v.index("read(S/'outer/dispatch_path30.py'"):] + """
read(S/'OWNER_RESUME_10189.md','88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298')
read(S/'RESUME_10189.md','ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7')
read(S/'outer/dispatch_resume30.py','81b8916dba3df2b9d6d38c95afb1aab7ba26448738294ac29a618fc86a439c10')
read(S/'outer/station_resume30.py','e81a0e28cc5cae298adaa83596077e551e39214f60a0a2650a4f30159bf641dc')
for name,h in index.items():
    if name.startswith('reader_env/'):read(S/name.replace('reader_env/','reader_resume30/',1),h)
newlink=S/'reader_resume30/bin/python'
require(newlink.is_symlink() and os.readlink(newlink)==target and newlink.samefile(target))
require(not any(os.path.lexists(p) for p in (S/'continuation30.json',S/'reader_resume30/lib/python3.10/site-packages/custody30/peer.json',
    S.parent/'formal',S.parent/'formal_launch',S.parent/'q6_retained_CL1330_a01')))
"""
vpin=new('verify_resume30.py',v2)
c=cmd
def swap(a,b,n=1):
    global c
    if c.count(a)!=n:raise ValueError(a)
    c=c.replace(a,b)
swap("D/'verify_cold30_r2.py','"+old+"'","D/'verify_resume30.py','"+vpin+"'")
swap("OUTER+'/dispatch_path30.py'","OUTER+'/dispatch_resume30.py'")
swap("ZERO='67d10deac2f4d5fb1f468329769f46828928b03f44153f17a88c9e64bebcae14'", """PREVIOUS='70252215ceead45fbe486218ae774ed75916938b2e42e4ac838d6a5477e42d45'
LOG_SHA='fdb8c1fa146602b9df04e8a63c3ae5b8dc5d39198ad527721a36b84835014e91'
ORDER='b4f01640b1f0df690fb9bc8aff05b981208b48b7d67bade0a51c845556679c11'
APPROVAL='88d7bd6f24161380b26907b984fe86cde62211c5bfaff4f0e7c113a80e6da298'
PEER='03cbde44c318a0585ececc36309e58900d27bd6399eba1bc8949a6c9087cd436'
PRIOR=S/'Q6-CL1330-a01'
LOG_PATH='cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md'""")
swap('    for rel,h in roots.items():checked(safe(rel),h)',"""    for rel,h in roots.items():
        if rel==LOG_PATH:
            need(sha(checked(safe(rel),LOG_SHA)[:497])==h)
        else:checked(safe(rel),h)
    checked(D/'OWNER_RESUME_10189.md',APPROVAL)
    checked(D/'RESUME_10189.md','ee0f964aae52cda813870e15202c57a4bf5be4adb36ba6f52ebb7dd14b0f9fd7')
    checked(LEG/'ssh_log/10189_10.4.42.241/meta.json','766e253a3660ae2d8791e8a672a026e99cfbdb3eff260c7ff22ab5adf646ed1f')
    checked(LEG/'ssh_log/10190_10.4.42.241/stdout.txt','ff2dcba352f8e1c699b0bfc9de359cc82d51dd84e6f9e4fb1a593404a31f73f3')
    need(not any(os.path.lexists(PRIOR/n) for n in ['parked.json','receipt.json','complete.json','end.record']))""")
swap("S/'admission.json'","S/'resume_admission.json'",2)
swap("g['sole'] is True and g['unspent'] is True and g['pending']==[] and g['slot']=='Q6'", """g['sole'] is True and g['slot']=='Q6' and g['state']=='signed_only' and g['prior_order']==ORDER
         and g['approval_sha']==APPROVAL and g['old_peer_sha']==PEER and p['branch']=='A' and g['accepted'] is None""")
swap("D/'verify_cold30_r2.py',Q/'site30/path_delta30_r2/dispatch_path30.py'", """D/'verify_resume30.py',D/'resume_exchange.py',
        Q/'site30/resume10189/dispatch_resume30.py',Q/'site30/resume10189/station_resume30.py'""")
swap("    COMMAND=fixed_command()", """    station=mod.Station(ops.t,db,g,ops)
    exact(ops.t.work/'continuation.json',mod.C(station.continuation))
    COMMAND=fixed_command()""")
swap('station=mod.Station(ops.t,db,g,proc,ops)','station.origin=proc')
swap('    import supervisor30 as mod','    import resume_exchange as mod')
swap("        before=f.read()","""        after=f.read()
        need(sha(after)==LOG_SHA)
        before=after[:497]
        admin=checked(PRIOR/'order.json',ORDER)
        entry=(PRIOR/'entry').read_bytes()
        need(entry.endswith(b'\\n') and sha(entry[:-1])=='7bf7bd3a511c2a28b12da748003f5368914811882cd90d36202318e4236829e5')
        need(after==before+entry[:-1]+(b'\\r\\n' if b'\\r\\n' in before else b'\\n'))""")
swap("work=S/'Q6-CL1330-a01'","work=S/'Q6-CL1330-a01-resume',admin=admin,after=after,start=entry[:-1].decode()")
swap('        checked(path,ZERO)',"""        need(not any(os.path.lexists(str(path)+s) for s in ('-wal','-shm','-journal')))
        checked(path,PREVIOUS)""")
swap("            ctx.work.mkdir(mode=0o700)","""            # The sole continuation. Seal the unchanged administrative predecessor before consuming its intent.
            ctx.work.mkdir(mode=0o700)
            exact(ctx.work/'external_before.sqlite',checked(path,PREVIOUS))""")
new('dispatch_resume_pc.py',c)
delta=lambda a,b,x,y:''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),x,y))
new('resume_pc.diff',delta(cmd,c,'dispatch_pc30_r2.py','dispatch_resume_pc.py')+delta(v,v2,'verify_cold30_r2.py','verify_resume30.py'))
