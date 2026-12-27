"""A fresh disposable order stopped at state 4, not the live database or any actual approval file."""
import hashlib,sys
from pathlib import Path
k=Path(__file__).resolve().parent
p=k.parents[1]/'cl1330_hp_origin/site30/resume10189'
H=lambda b:hashlib.sha256(b).hexdigest()
def fixed(f,h):
    raw=f.read_bytes()
    if H(raw)!=h:raise ValueError(f.name)
    return raw.decode()
src=fixed(k/'desktop_chain3.py','a0d58bd35fd3a269a8100f2623643deb37ed1f77286dfadc24aedde1f1627f56')
fixed(k/'resume_exchange.py','f88cb2c015dc0aac982c895c8542a7b5a1af357876ae70d11413ddcb4c623303')
fixed(p/'station_resume30.py','e81a0e28cc5cae298adaa83596077e551e39214f60a0a2650a4f30159bf641dc')
dispatch=fixed(p/'dispatch_resume30.py','81b8916dba3df2b9d6d38c95afb1aab7ba26448738294ac29a618fc86a439c10')
# No former SSH command. The base local fixture replaces site, process observer and numbers.
src=src[:src.index('import dispatch_pc30 as pcwire')]+src[src.index('src=fixture.read_text()'):]
src=src.replace('dispatch30 as srv,station30 as station','station_resume30 as station,resume_exchange as resume')
src=src.replace("    raw=b'not real'","    raw=b'not real'\n    ident=H(b'config')")
src=src.replace('    srv.SITE=Path(A.SITE)',r"""
    # Create the exact old administrative prefix and stop, discarding both private keys.
    x0=dict(offer=offer,ev=ev,server_time=op.now().strftime('%Y-%m-%d %H:%M:%S %z'))
    signed=sup.open(x0)
    old=C(signed['order'])
    first_keys=(sup.schedule['role_key'],sup.schedule['counter_key'])
    old_ledger=log.read_bytes()
    del sup
    import types
    srv=types.ModuleType('synthetic_dispatch')
    exec(compile(dispatch.replace('1000090','os.getuid()'),'dummy dispatch','exec'),vars(srv))
    srv.SITE=Path(A.SITE)
    srv.EV=ev
    srv.ORDER_SHA=H(old)
    srv.START_SHA=H(signed['start'].encode())
    srv.OLD_PEER=srv.SITE/'old_peer.json'
    peer_data=C(dict(uid=os.getuid(),owner=first_keys[0],counter=first_keys[1],bundle=A.BUNDLE))
    srv.PEER_SHA=H(peer_data)
    for path0,data0 in ((srv.SITE/'label_ac.json',b'config'),(srv.SITE/'RELEASE',A.release_bytes(ident)),
                       (srv.SITE/'RELEASE.start_line',signed['start'].encode()),(srv.OLD_PEER,peer_data)):
        path0.write_bytes(data0);path0.chmod(0o600)
    cfg.update(prior_order=srv.ORDER_SHA,old_peer_sha=srv.PEER_SHA,approval_sha=srv.APPROVAL)
    ctx.admin=old
    ctx.work=tmp/'resumed'
    ctx.work.mkdir()
    def rebuild():
        return resume.Station(ctx,db,cfg,NS(tool_ok=lambda:None,authorized=lambda:True))
    db.execute('update intent30 set state=5')
    db.commit()
    try:rebuild()
    except (RuntimeError,ValueError):pass
    else:raise AssertionError('accepted bound order')
    db.execute('update intent30 set state=4')
    db.commit()
    sup=rebuild()
    sup.origin=peer
    assert sup.schedule['role_key']==first_keys[0] and sup.schedule['counter_key']!=first_keys[1]
    print('new counter, same owner, bound re-entry rejected')
""")
src=src.replace('assert not any(db.execute(\'select * from intent30\')) and log.read_bytes()==before',"assert log.read_bytes()==old_ledger")
src=src.replace('    t,(k1,k2),accepted=srv.make_order(',r"""
    assert reply['order']==signed['order'] and reply['signatures']==signed['signatures'] and log.read_bytes()==old_ledger
    assert reply['continuation']==sup.continuation
    changed=dict(reply,continuation=dict(sup.continuation,counter_key=first_keys[1]))
    try:srv.make_order(changed,offer,ev,raw,manifest,schedule)
    except (RuntimeError,ValueError):pass
    else:raise AssertionError('accepted incorrect link')
    t,(k1,k2),accepted=srv.make_order(""")
src=src.replace("    (tmp/'site/RELEASE.start_line').write_text(start,encoding='utf8')","    assert (tmp/'site/RELEASE.start_line').read_text()==start")
src=src.replace('original start, Register receive','preserved start and both intents, Register receive')
src=src.replace("dict(__name__='__main__',__file__=str(fixture))","dict(__name__='__main__',__file__=str(fixture),dispatch=dispatch)")
sys.path.insert(0,str(p))
exec(compile(src,'resume synthetic','exec'),dict(__file__=str(k/'desktop_chain3.py'),dispatch=dispatch))
