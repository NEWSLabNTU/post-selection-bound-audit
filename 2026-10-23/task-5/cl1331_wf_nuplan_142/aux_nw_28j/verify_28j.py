"""New-boundary tests only. Original data loaders and test suites are not run."""
import sys
from pathlib import Path
from hashlib import sha256
from dataclasses import replace

J = Path(__file__).resolve().parent
I = J.parent / 'aux_28i'
B = J.parent / 'dev_summary5_pc_1228'
FILES = {
    J / 'join_28j.py': '9254b5c90abf976fd56f3f24be878a869046eeb36d9d6ed2b1339d5399efc0e1',
    J / 'noise_axes_28j.py': '41f04d93f4bf393dc4f3b7bfaacce57166540adf534c196844084daab7f96209',
    I / 'nw_receipts.py': '45f756061cf1c8eb056d0f8bfdafad1290b16caf921daaa3a2f3ad7214acc5c6',
    B / 'status5.py': 'c71d8a408abdfc9a11cf230d0976acda51a8aa8bdeac33dacc629c1c1f92b47f',
}
checks = []


def same(name, actual, expected):
    print(name, 'observed=', actual, 'expected=', expected, flush=True)
    if actual != expected:
        raise AssertionError(name)
    checks.append(name)


def pins(phase):
    for f, h in FILES.items():
        same(phase + '/' + f.name, sha256(f.read_bytes()).hexdigest(), h)


def wrong(name, fn, args, key, new, why):
    assert key in args
    try:
        fn(**{**args, key: new})
    except P.Mismatch as exc:
        result = str(exc)
    else:
        result = 'NOT_REJECTED'
    same('reject/' + name, result, why)


def scope(row):
    group = ('06','07','08') if row in ('N04','A04') else ('07',)
    return P.Scope(row, ('Wayformer','nuPlan','development'), 'fictional-batch',
                   'fake-edition', group, 'fake-members', 'view-Q' if row == 'A04' else '')


def envelope(s, slot, subject, event, coverage='part'):
    p = P.Pin(s, slot, subject, coverage, 'fictional-original', 'fake-link',
              'custodian-Q', 'paper-Q', 'support-Q' if s.row == 'N05' else '')
    return p, P.Receipt(replace(p), event, True, True)


def summary():
    s = scope('N12')
    a, b = 'B4_SAME_FIRST', 'B4_PAIRED_DIFFERENCE'
    q = S.Pin(a, S.DOMAIN, S.PLAN, S.KINDS[0], 'original', 'custodian-Q','paper-Q',
              'fake-edition','col-X','fake-members','weights-A','symbolic-table')
    t = replace(q, field=b, meaning=S.KINDS[1], direction='ordinary-minus-same',
                source_column='col-Y', original_pairing='paired-Q')
    pa, ra = envelope(s,a,a,'EXISTING_SUMMARY_ACCEPTED','weights-A')
    pb, rb = envelope(s,b,b,'EXISTING_SUMMARY_ACCEPTED','weights-A')
    kw = dict(scope=s, expected=(pa,pb), received=(ra,), allowed={a:q},
              observed={a:S.Evidence(q,True,'')}, holder='custodian-Q',
              purpose='existing-summary-only', authorized=True, pure=True, actual_exit=0, complete=True)
    same('N12/one', link.existing_summary(**kw), {a:'EXISTING_VERIFIED',b:'UNVERIFIED'})
    all_kw = dict(kw,received=(rb,ra),allowed={a:q,b:t},
                  observed={a:S.Evidence(q,True,''),b:S.Evidence(t,False,'')})
    same('N12/by-field', link.existing_summary(**all_kw),
         {a:'EXISTING_VERIFIED', b:'NOT_IN_NAMED_SUMMARY'})
    wrong('preset',link.existing_summary,kw,'received',
          (replace(ra,summary_status='EXISTING_VERIFIED'),),'preset-status')
    wrong('missing-key',link.existing_summary,kw,'received',(rb,),'unbound-column')
    wrong('weights',link.existing_summary,kw,'received',
          (replace(ra,pin=replace(ra.pin,coverage='weights-B')),),'summary-link')
    wrong('receipt',link.existing_summary,kw,'received',
          (replace(ra,pin=replace(ra.pin,receipt='other')),),'summary-link')
    wrong('field',link.existing_summary,kw,'received',
          (replace(ra,pin=replace(ra.pin,subject=b)),),'summary-field')


def features():
    s = scope('A04')
    e, w = 'eval_windows.csv','windows_index.csv'
    ec = ('window_id','vehicle_day','recording_id','city_stratum','fold','N_w',
          'L_w','replaceable','widx','ego_speed_t0_mps')
    wc = ('widx','window_id','vehicle_day','recording_id','N_w','L_w',
          'row_offset','n_rows','cand_offset')
    ehash, whash = sha256(b'fake evaluation').hexdigest(), sha256(b'fake index').hexdigest()
    pe, re = envelope(s,'eval_order','original-all','SOURCE_ACCEPTED',ehash)
    pw, rw = envelope(s,'eligible_order','original-index','SOURCE_ACCEPTED',whash)
    pv, rv = envelope(s,'anchor_including_missing','native','SOURCE_ACCEPTED',ehash)
    pd, rd = envelope(s,'recording_vehicle_day','days','SOURCE_ACCEPTED',ehash)
    f = link.feature_columns
    kw = dict(scope=s,expected=(pe,pw,pv,pd),received=(re,),
              manifest={e:dict(sha256=ehash,bytes=300)},binding={e:ehash},headers={e:ec})
    a = f(**kw)
    same('A04/one', {k for k in a if a[k]=='ADMIN_MATCH'}, {'eval_order'})
    both = dict(kw,received=(rv,rd,rw,re), binding={w:whash,e:ehash},headers={w:wc,e:ec},
                manifest={e:dict(sha256=ehash,bytes=300),w:dict(sha256=whash,bytes=120)})
    full = f(**both)
    same('A04/native',sorted(k for k in full if full[k]=='ADMIN_MATCH'),
         ['anchor_including_missing','eligible_order','eval_order','recording_vehicle_day'])
    same('A04/no-promotion',tuple(full[k] for k in ('history_only','pool_before_truncation',
         'primary_view','menu06','menu07','menu08')),('UNVERIFIED',)*6)
    wrong('missing-anchors',f,kw,'headers',{e:ec[:-1]},'columns')
    wrong('order',f,kw,'headers',{e:(ec[0],ec[2],ec[1])+ec[3:]},'columns')
    wrong('index-layout',f,both,'headers',{e:ec,w:wc[:-1]+('count',)},'columns')
    wrong('flat-binding',f,kw,'binding',{e:whash},'file-binding')
    wrong('manifest-entry',f,kw,'manifest',{e:dict(sha256=whash,bytes=300)},'file-binding')
    wrong('wrong-coverage',f,kw,'received',(replace(re,pin=replace(pe,coverage=whash)),),'file-binding')
    wrong('pool-from-index',f,kw,'received',(replace(re,pin=replace(pe,slot='pool_before_truncation')),),
          'not-a-header-property')


def axes():
    s = scope('N04')
    p,r = envelope(s,'positive07','prod','PRODUCTION_ACCEPTED')
    k = dict(scope=s,expected=(p,),receipt=r,system=20261007)
    same('N04/positive-first',noise.production_member(**k)['positive07'],'ADMIN_MATCH')
    wrong('system',noise.production_member,k,'system',20261006,'production-member')
    pz,rz = envelope(s,'zero08','fake-zero','PRODUCTION_ACCEPTED')
    out = noise.production_member(s,(pz,),rz,system=20261008)
    same('N04/zero-only',(out['zero08'],out['positive07'],out['item_custody']),
         ('ADMIN_MATCH','UNVERIFIED','UNVERIFIED'))
    for row, method, metres, slot, printed in (
            ('N05',1,'0.30','N1.2','0.3'), ('N05',3,'1','N1b.3','1.0'),
            ('N06',2,'0.10','N2.2','0.1'), ('N06',2,'0.01','N2.1','0.01')):
        s = scope(row)
        p,r = envelope(s,slot,printed,'NOISE_SCORE_ACCEPTED' if row=='N05' else 'RETEST_ACCEPTED')
        kw = dict(scope=s,expected=(p,),receipt=r,system=20261007,experiment=method,metres=metres)
        out = noise.amplitude(**kw)
        same('level/'+slot,tuple(k for k,v in out.items() if v=='ADMIN_MATCH'),(slot,))
        if method == 1:
            wrong('method',noise.amplitude,kw,'experiment',3,'method-level')
            wrong('level',noise.amplitude,kw,'metres','3','method-level')
            wrong('target',noise.amplitude,kw,'system',20261008,'level-target')
        if slot == 'N2.1':
            wrong('unregistered',noise.amplitude,kw,'metres','0.3','amplitude')
            wrong('other-method',noise.amplitude,kw,'experiment',1,'level-target')
    s = scope('N06')
    a,ra = envelope(s,'C.in.1','20261008','C_REFERENCE_ACCEPTED')
    b,rb = envelope(s,'C.in.2','20261006','C_REFERENCE_ACCEPTED')
    k = dict(scope=s,expected=(a,b),received=(ra,),target_system=20261007)
    one = noise.inward(**k)
    same('N06/direction-only',(one['C.in.1'],one['C.in.2']),('ADMIN_MATCH','UNVERIFIED'))
    both = dict(k,received=(rb,ra))
    out = noise.inward(**both)
    same('N06/target',(out['C.in.1'],out['C.in.2'],out['C.original_winner']),
         ('ADMIN_MATCH','ADMIN_MATCH','UNVERIFIED'))
    wrong('same-source',noise.inward,both,'received',
          (replace(rb,pin=replace(b,subject='20261008')),ra),'direction-repeat')
    wrong('self-direction',noise.inward,k,'received',
          (replace(ra,pin=replace(a,subject='20261007')),),'direction-source')
    wrong('other-target',noise.inward,k,'target_system',20261006,'direction-target')


if __name__ == '__main__':
    print('LOCAL SYMBOLS ONLY',sys.version,sha256(Path(__file__).read_bytes()).hexdigest())
    pins('before')
    sys.path[:0] = [str(J),str(I),str(B)]
    import nw_receipts as P
    import status5 as S
    import join_28j as link
    import noise_axes_28j as noise
    for mod in (P,S,link,noise):
        same('source/'+mod.__name__,Path(mod.__file__).resolve() in FILES,True)
    summary()
    features()
    axes()
    pins('after')
    print('PASS checks',len(checks),'single-fault rejections',sum(n.startswith('reject/') for n in checks))
