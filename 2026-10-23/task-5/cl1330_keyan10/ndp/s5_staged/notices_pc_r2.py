"""PC only. The coordinator authenticates original receipts and the grant independently.
No credentials produced by import. No evaluation, tables, polling or station calls."""
from pathlib import Path
import sys,os,time,importlib.util
D=Path(__file__).resolve().parent
sys.path.insert(0,str(D))
import authority_pc as pc,site_resources as sr
from site_custody import checked,sha,token,need,pack,parse
RUN=D/pc.ATTEMPT
DENSE=D.parents[2]/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense'
OWNER='d5f47d3f3a8ef842fcabbf8168880eba4224caa28b9988e4f7fdb936488e7979'
REQUEST='8c9b02032ac90c6bda062a7ed012996f49eec9acced6e15ceb388037fba31946'
def verifier(path,pin):
    checked(path,pin)
    spec=importlib.util.spec_from_file_location(path.stem,path)
    m=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m

def original(role,e):
    attempt,source,pid,tick=sr.ORIGIN[role]
    need(type(e['ssh']) is int and 10000<=e['ssh']<100000)
    if role=='K6':
        m=verifier(D.parents[1]/'t1/receive_a03_r2.py',
                   '859eb85b08ed59d2657dd3e69c1826b845708b81024f251a89dd57d92e4eee06')
        result=m.received(str(e['ssh']),token(e['meta_sha']),token(e['exit_sha']))
        need(result['pid']==pid and m.ATTEMPT==attempt and m.GRANT==source and result['release'] is False)
        need(token(result['returned'])==e['returned'])
    else:
        need(role=='a02')
        m=verifier(D.parent/'receive_s5_a02.py',
                   'a7d53363c7e37f5c65cfc5e98eb67893c05d3d9c36d007470ac39bdef343d858')
        result=m.verify(e['ssh'],token(e['exit_sha']))
        need(result['state']=='timing_only' and m.GRANT==source and result['groups_credited']==0)
        checked(m.LOG/(str(e['ssh'])+'_10.4.42.241')/'meta.json',token(e['meta_sha']))
    return dict(source_attempt=attempt,source_pin=source,pid=pid,tick=tick,rc=0,exit_sha=e['exit_sha'])

def dense(e,live):
    # The original comparison verifies both legs and the exact acknowledgement.
    # Never access exit241.json, the T1 output or a table from this helper.
    o=verifier(DENSE/'prep30_r4/order30.py',
               '54e4a7e07e7f6ae0cbed8ac7bdaf6582660c8d630855260dbb1f16c6c65c8c0e')
    o.compare('detach',token(e['permit_sha']))
    permit=o.event('permit')
    start=o.event('start241')
    detach=o.event('detach241')
    go=o.event('issue')
    need((permit['owner'],permit['request'])==(OWNER,REQUEST))
    need(start['session']==e['session']==o.ident(o.event('stage241')))
    need(start['attempt']==e['source_attempt']==permit['attempt'])
    need(go['grant']==o.ident(o.event('transport-draft'))==token(e['source_pin']))
    need(o.ident(go)==e['go'] and detach['accept']==token(e['ack']))
    need(o.ident(detach)==token(e['detach_sha']) and detach['pid']==start['pid']==e['pid'])
    out={k:e[k] for k in ('source_attempt','source_pin','pid','tick')}
    if live:
        # Pinned same-boot two-sided process evidence from the actual custodian.
        z=e['process']
        need(z['boot']==e['boot'] and z['pid']==out['pid'] and z['ppid']==e['outer']>1)
        need(z['before_tick']==z['after_tick']==out['tick'] and z['active'] is True)
        need(z['spawn_verified'] is True and z['at_ns']>=detach['at'])
        token(z['admin_sha'])
        out.update(detach_sha=e['detach_sha'])
    else:
        # Only the custodian's externally authenticated administrative projection.
        outer=e['outer_exit']
        need(e['status']=='closed' and e['complete'] is True and e['release'] is False)
        need(outer['event']==e['session'] and outer['pid']==out['pid'] and outer['outer']==e['outer']>1)
        need(type(outer['rc']) is int and outer['rc']==0 and outer['returned']==token(e['returned']))
        need(outer['when']>detach['at'] and outer['maxrss_kib']>0 and outer['elapsed_ns']>0)
        need(o.ident(outer)==token(e['exit_sha']))
        token(e['custodian_receipt_sha'])
        out.update(rc=0,exit_sha=e['exit_sha'])
    return out

def issue_one(key,grant_sha,delta_sha,admin_path,admin_sha):
    """Use only after independent authentication of this administrative handover."""
    pc.pins()
    checked(pc.DELTA,token(delta_sha))
    need(key in ('K6','a02','T1','live_T1'))
    live=key=='live_T1'
    role='T1' if live else key
    path=RUN/('live_T1.json' if live else 'release_'+role+'.json')
    need(not os.path.lexists(path))
    r=parse(checked(RUN/'grant.json',token(grant_sha)))
    s=r['scope']
    t=pc.parent.Ticket(**dict(r['ticket'],cpu_set=tuple(r['ticket']['cpu_set'])))
    need(t.attempt==pc.ATTEMPT and t.context==sha(pack(s)) and r['root']==pc.BASE+'/admin')
    need((s['package_sha256'],s['owner_sha256'],s['delta_sha256'])==(pc.PACKAGE,pc.OWNER,delta_sha))
    review=parse(checked(RUN/'review.json',s['site_review']))
    rows=pc.protected(review['claims'],review['release_pins'])
    need(rows==s['resources']['reservations'])
    row,=[x for x in rows if x['role']==role]
    need(row['status']!='released')
    e=parse(checked(Path(admin_path).resolve(strict=True),token(admin_sha)))
    need(e['role']==role and e['boot']==s['resources']['boot'])
    need(e['verified'] is True and e['no_conflict'] is True)
    if live:need(not os.path.lexists(RUN/'release_T1.json'))
    else:need(e['handed_back'] is True and e['exit_observed'] is True)
    info=dense(e,live) if role=='T1' else original(role,e)
    prior=RUN/'live_T1.json'
    clock=time.time_ns()
    if role=='T1' and not live and os.path.lexists(prior):
        old=sr.validate_live(prior.read_bytes(),t,row,e['boot'],grant_sha,clock)
        need(sr.binding(info)==sr.binding(old))
    need(s['issued_ns']<=clock<t.end_ns)
    local=RUN/'issuer_only.json'
    need(local.resolve(strict=True)==local and local.stat().st_nlink==1)
    secret=parse(local.read_bytes())[key]
    doc=dict(info,attempt=t.attempt,context=t.context,boot=e['boot'],role=role,grant_sha=grant_sha,
             handoff_sha=admin_sha,secret=secret,issued_ns=clock)
    raw=pack(doc)+b'\n'
    validate=sr.validate_live if live else sr.validate_release
    need(validate(raw,t,row,e['boot'],grant_sha,clock)==doc)
    with path.open('xb') as f:
        need(f.write(raw)==len(raw));f.flush();os.fsync(f.fileno())
    need(checked(path,sha(raw))==raw)
    return path,sha(raw)
