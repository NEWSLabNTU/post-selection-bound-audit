"""Local administrative consistency only. No post hoc arm estimates, no table or row output."""
from pathlib import Path
import re,sys,json,hashlib,math,os
from datetime import datetime
T=Path(__file__).resolve().parents[1]
K=T/'cl1330_keyan10/t1'
E=T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/event30'
L=T/'cl131_post_seed2_tools/phase_b/ssh_log'
def check(x,field):
    if not x:raise RuntimeError(field)
def digest(b):return hashlib.sha256(b).hexdigest()
def wire(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()
def load(p,h):
    b=p.read_bytes()
    check(digest(b)==h,p.name)
    return b
def check_chain(num,meta_sha,expected):
    check(sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode and sys.flags.optimize==0,'mode')
    check(num.isdecimal() and int(num)>10457 and all(re.fullmatch('[0-9a-f]{64}',x) for x in (meta_sha,expected)),'identifiers')
    acl=K/'exit_custody/owner_only.py'
    env={'__file__':str(acl),'__name__':'pc_acl'}
    exec(compile(load(acl,'25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064'),str(acl),'exec'),env)
    env['identity']()
    w=L/(num+'_10.4.42.241')
    for folder in (w,E):
        env['hold'](folder)
        env['private'](folder,True)
    for p in (w/'meta.json',E/'exit241.json'):env['private'](p,False)
    m=json.loads(load(w/'meta.json',meta_sha))
    check(m['host']=='10.4.42.241' and m['n']==int(num) and m['rc']==0 and m['stderr_sha256']==digest(b''),'remote')
    check(m['request_sha256']=='e5a34ccf9b948988a10abb1c97f9d3ca87e5f4d4b80960d66e592f2493060e53','request')
    iss=json.loads(load(K/'ISSUED_T1_r4.json','327f5c1f1ea6c4043399db2e818784542d00d9d1041db8cffcc0bf131b32a57e'))
    check(iss['attempt']=='DenseTNT-CL1330-T1-a01' and iss['scope']=='DenseTNT-T1-internal-primary8-supplement33','issue')
    b=load(L/'10457_10.4.42.241/stdout.txt','4d9242cdcb0bb99c01c8b3e3ab84fd04e986b470b09dc0e9a9a8aee06c3eaffc')
    a=json.loads(b.removeprefix(b'T1_ADMIN_STATUS '))
    check(a['state']=='outer_zero' and a['attempt']==iss['attempt'] and a['session']==iss['originals']['stage241'],'outer')
    check(a['done']=={f'{r}-2026100{s}':True for r in ('reserve','closed') for s in (6,7,8)},'closures')
    raw=load(E/'exit241.json',expected)
    q=json.loads(raw)
    check(raw==wire(q) and q['status']=='closed','canonical')
    check(q['exit']==a['outer_exit'] and q['exit']['rc']==0 and q['exit']['event']==a['session'] and q['exit']['pid']==2704514,'exit')
    check(digest(wire(q['returned']))==a['returned']==q['exit']['returned'] and q['returned']['receipt']==a['complete_sha'],'complete')
    check(digest(wire(q['detach']))==a['detach_sha']==iss['originals']['detach241'],'detach')
    check(q['returned']['stage']=='241' and q['returned']['release'] is False,'restricted')
    return q['paper']
def assess(paper):
    main=paper['primary']
    seeds=main['passing']; side=paper['supplement']
    check(seeds==[20261006,20261007,20261008],'passing')
    members=[[s] for s in seeds]+[seeds]
    check(len(main['rows'])==32,'primary-length')
    names=['B','W3','B-W3','W4','B+W4','W2','W1','B+W1']
    order=['B','W3','B_minus_W3','W4','N6_S0','W2','W1','S_S0']
    def real(x):return type(x) in (int,float) and math.isfinite(x)
    matched=[]
    states=[]
    for i,ids in enumerate(members):
        block=main['rows'][8*i:8*i+8]
        for (key,r),name,tag in zip(block,names,order):
            check(len(r)==13 and (key,r[7])==(name,tag),'column')
            check(r[:6]==['DenseTNT','3 of three registered seeds pass','F0-29','mm','joint' if i==3 else 'seed',ids],'group')
            ref=r[6]
            check((real(ref) and ref>=0 and ref==block[0][1][6]) if i==3 else ref is None,'ref')
            p,b,bad,st,available=r[8:]
            states.append(available)
            if available=='training unavailable':
                check(tag in ('W3','B_minus_W3') and all(x is None for x in (p,b,bad,st)),'training')
                continue
            check(real(p) and type(bad) is int and bad>=0,'point')
            if bad:
                check(available=='interval unavailable' and b is st is None,'missing')
            else:
                check(available=='available' and len(b)==2 and all(map(real,b)) and b[0]<=b[1],'interval')
                if i==3 and tag in ('W1','W2','W3','W4'):
                    grade=('A' if p>=ref else 'B' if b[1]>=ref else 'C') if b[0]>0 else ('D' if b[1]<ref else 'E')
                    check(st==grade,'grade')
                else:check(st is None,'ungraded')
        matched.append(block[5][1][8])
    result=dict(primary_shape=True,primary_all_available=all(x=='available' for x in states),supplement_present=side is not None)
    if not side:return result
    headers=('model dataset member W2_mm net_improve_mm net_avoid_mm h_S_mm h_N_mm p_mm q_mm '
      'cost_improve_mm cost_avoid_mm R_mm N6_positive_mm N6_negative_mm N6_abs_mm '
      'oracle_positive_mm oracle_negative_mm D_A_mm T_off_mm D_off_mm N_A_vs_C_mm '
      'u_off_mm v_off_mm a_A_mm b_A_mm R_A_mm absD_A_mm absY_A_mm S_acted '
      'empty_double_fallback windows D_A_status').split()
    check(side['fields']==headers and len(side['rows'])==len(members),'supplement-keys')
    for i,r in enumerate(side['rows']):
        check(len(r)==33 and r[:3]==['DenseTNT','WOMD',str(seeds[i]) if i<3 else 'mean'],'side')
        check(r[3]==matched[i],'W2')
        check(all(x is None or real(x) for x in r[3:29]),'finite')
        check(r[32] in ('same_read','absent'),'side-status')
        if r[32]=='same_read':
            a,k,n=r[29:32]
            check(all(real(x) for x in r[18:24]) and type(a)==type(n)==int and 0<=a<=n<=5858*len(members[i]),'counts')
            check(k is None or type(k)==int and 0<=k<=n-a,'support')
        else:check(all(x is None for x in r[18:32]),'absent')
    return dict(result,supplement_shape=True,W2_originals_match=True,same_read_all=all(r[-1]=='same_read' for r in side['rows']),all_side_fields_present=all(x is not None for r in side['rows'] for x in r),three_original_supports_5858=all(r[-2]==5858 for r in side['rows'][:3]))
def example():
    import ast
    z=(T/'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/cl1330_dense/join30/outer30_r2/summary30.py').read_text(encoding='utf8')
    mod=ast.parse(z)
    defs={node.targets[0].id:ast.literal_eval(node.value) for node in mod.body if isinstance(node,ast.Assign) and node.targets[0].id in ('ORDER','LABELS')}
    heads=next(ast.literal_eval(node.value.func.value).split() for node in mod.body if isinstance(node,ast.Assign) and node.targets[0].id=='HEAD')
    seeds=[20261006,20261007,20261008];rr=[];sl=[]
    for i,ids in enumerate([[x] for x in seeds]+[seeds]):
        for name,tag in zip(defs['LABELS'],defs['ORDER']):
            row=['DenseTNT','3 of three registered seeds pass','F0-29','mm','joint' if i==3 else 'seed',ids,3.0 if i==3 else None,tag,1.,[.5,1.5],0,'C' if i==3 and tag in ('W1','W2','W3','W4') else None,'available']
            rr.append([name,row])
        sl.append(['DenseTNT','WOMD',str(ids[0]) if i<3 else 'mean']+[1.]*26+[32,0,5858,'same_read'])
    w={'primary':dict(passing=seeds,rows=rr),'supplement':dict(fields=heads,rows=sl)}
    check(all(assess(w).values()),'test-present')
    for obj,k,bad in ((sl[0],3,1.01),(rr[-2][1],11,'E'),(rr[1][1],7,'bad')):
        old=obj[k];obj[k]=bad
        try:assess(w)
        except RuntimeError:pass
        else:raise RuntimeError('test-wrong')
        obj[k]=old
    w['supplement']=None
    check(not assess(w)['supplement_present'],'test-absent')
    print('synthetic only. Original header and order, wrong paired point, grade, tag and missing side checked.')
if __name__=='__main__':
    try:
        if sys.argv[1:]==['test']:example()
        else:
            check(sys.argv[1:]==['verify-admin'],'mode')
            q=check_chain('10458','d2beb1a2881840649248a7bc9b84f8f3f99236b04ee9c49bc0951abaf2ab01fa','e88774da3ae6c1fc849016820a2c45fda588a518e9ef2bedaffefaba56c78631')
            print(json.dumps(assess(q),sort_keys=True))
    except Exception as exc:
        print('HOLD',type(exc).__name__,str(exc) if isinstance(exc,RuntimeError) else 'invalid')
        sys.exit(1)
