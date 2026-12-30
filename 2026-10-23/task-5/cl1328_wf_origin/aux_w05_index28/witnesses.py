"""Local W05 hand witnesses. Only office pins and paper-only Python sources.
Previous AW2 paper_only and _toy_source are never called. No model or input loader."""
import hashlib,re
from pathlib import Path
from types import SimpleNamespace
D=Path(__file__).resolve().parent
T=D.parents[1]
FILES={"C1":["cl_mainline_coord_resume_20261226/takeover/AUX_W05_W10_NEXT_PC_28.md","2c52e9d9a30e89fe38466d992c237f5b2a5d2411876b7a057f3e11a709510a94"],
"C2":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_AUX_W05_W10_NEXT_PC_28.txt","d670527f4b529c6d3843638579bed73502bbbb9229974ed48ad6898ca3243595"],
"C3":["cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
"C4":["cl_mainline_coord_resume_20261226/takeover/records/owner_aux_matrix28.json","1acd744353c8153b761c1d742d4c60ca760dd8a7aefe7d8d1eebcbcd894df76b"],
"C5":["cl1328_wf_origin/aux_aw2_pc28/HANDOFF_AW2_W05_PC28.md","cc8b0fd6801ef6e1f660d9f2211bcd6b8c0ff067b0a24b532ebd2d8a25e1d02e"],
"C6":["cl1328_wf_origin/aux_aw2_pc28/CLAIMS_HANDOFF_AW2_W05_PC28.txt","30d3cbfa4a78f32c6792ce6be1dfa39139e3f5c0e8780da3536f9ac3aa0c43e3"],
"C7":["cl_mainline_coord_resume_20261226/takeover/DISPATCH_AUX_ENGINEERING_WOMD_28A.md","c09b653e3807dc70ae1e3cbdb84c9c90b8141bbf6fd7f82d559d819efde472e4"],
"C8":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_AUX_ENGINEERING_WOMD_28A.txt","53e929b323500cb2eb1a9582db95bcf45ad298e3b788e2136b6c1caa579932ad"],
"C9":["cl1304_keyan10_execution/wayformer/SIGN_WF_TRAIN_CL1304_r2.md","10d8ffe1548f24f7c3cbe124261565ce49fab0a919edf5bffcf1bb33f152fc32"],
"C10":["cl436_womd_reader_implementation/k31_cl1027/wf/WF.md","76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988"],
"C11":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/noise_wf.py","65b7112a6727a4b94e31713c45d11fe128e5d452547c161c1b808fff046b1b01"],
"C12":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/cl286_noise_controls_execution/stageB/code/cl286_forward.py","713616707dde5e0e2eef5073ec3d16e1deda4e59b8fa0a1491fbc8d9934737d2"],
"C13":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/cl807_wayformer_noise_production/code/cl807_forward.py","2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"],
"C14":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/cl807_wayformer_noise_production/code/cl807_reference.py","e3bc5b58c3c0bb99ce42671d7865f7152803dc81fcae709babc5d51a4e8d4368"],
"C15":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],
"C16":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py","8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"],
"C17":["cl1328_wf_origin/aux_aw2_pc28/aw2_keys.py","d91fb670546d28cfce0341df2c1b45c74b8119dd40172b2f5c3cd4e39ddecfca"],
"C18":["cl1328_wf_origin/aux_aw2_pc28/records/cases.txt","57ab1062d9af6e4444c896bc69b56e764e0e3a37e9d255ea03a426eaeded2465"],
"C19":["cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"]}
adapter='e082079e714dc5f346e9460a1e7341c42a3a4ff4a84223e66fd9ec6dc9a55e9a'
def eq(key,w,g):
    print(key,'expected',w,'observed',g,file=f,flush=True)
    if w!=g or type(w)!=type(g):raise SystemExit(2)
def pin(name,p,h):
    b=p.read_bytes()
    eq(name+' fixed PC document or source',True,hashlib.sha256(b).hexdigest()==h)
    return b
def receipt(a,b,n):
    doc=office[a].decode('utf8')
    ack=office[b].decode('utf8').splitlines()
    eq(a+' adjacent PASS and pin',True,ack[-1]=='RESULT: PASS' and ack[1]=='draft sha256 after fill: '+FILES[a][1])
    rows=re.findall(r'^(C\d+) \| sha \| T5\\(.+?) \| ([a-f0-9]{64})\s*$',doc,re.M)
    eq(a+' receipt text entries',n,len(rows))
    eq(a+' matched lines only',n,sum(ack.count(f'{k} sha {T/p} expected {h} | observed {h} | MATCH')==1 for k,p,h in rows))
def load_module(code):
    ns={'__name__':'paper_only_w05'}
    exec(compile(code,'<paper-only>','exec'),ns)
    return SimpleNamespace(**ns)
def frame(rec,win,k,ids):
    slots=('paper-self',)+tuple('paper-s%02d'%i for i in range(1,k+1))+(None,)*(31-k)
    return ('paper-'+rec,'paper-'+win,slots,tuple('paper-'+s for s in ids))
def physical(kind='S0',o=-1,i=-1,name=None,candidate=None):
    return dict(kind=kind,slot=o,candidate=i,object_id=name,candidate_id=candidate)
def material(method):
    rows=[]
    for rec,win,slots,ids in full:
        occupied=[(o,x) for o,x in enumerate(slots) if o and x]
        k,L=len(occupied),len(ids)
        if method=='N2':
            keys=[physical()]+[physical('D',o,-1,x) for o,x in occupied]
            for o,x in occupied:
                keys.extend(physical('R',o,i,x,y) for i,y in enumerate(ids))
            n=k+L
        else:
            if L==0:continue
            keys=list(range(k*L))
            n=len(keys) if method=='N1' else len(keys)*k
        end=len(keys)
        bounds=[[0,end]] if end<=128 else [[0,128],[128,end]]
        rows.append(dict(window_id=win,keys=keys,batches=bounds,n_angles=n,occupancy=k,L=L))
    return rows
def changed(windows,win,index,item):
    w=windows[win]
    items=list(w.entries)
    items[index]=item
    return windows[:win]+(w._replace(entries=tuple(items)),)+windows[win+1:]
def check_pair(label,expected,read,good,bad):
    got=read(good)
    eq(label+' hand',expected,got)
    fault=read(bad)
    print(label,'one-field witness',fault,file=f)
    eq(label+' altered projection accepted',False,fault==expected)
def ordinals(ws):
    return tuple((w.window_id,w.ordinal,w.share_row,len(w.entries)) for w in ws)
def crossing(ws):
    return tuple((v.position.index,v.position.batch,v.position.within,v.q) for v in ws[1].entries[127:129])
def single(ws):
    e=ws[1].entries[128]
    return (e.q,e.repeat,tuple(tuple(x) for x in e.moves))
def joint(ws):
    e=ws[1].entries[128]
    return (e.q,e.repeat,len(e.moves),ws[1].entries[127].moves[-1].direction,
            tuple(e.moves[0]),tuple(e.moves[25]),tuple(e.moves[-1]))
def n2view(ws):
    w=ws[1]
    return (tuple(r.kind for r in ws[0].entries),w.entries[0][1:],w.entries[20][1:],
            tuple(w.entries[128].position),w.entries[128][1:],
            tuple(w.n2_directions[19]),tuple(w.n2_directions[32]))
with (D/'records/witnesses.txt').open('x',encoding='utf8',newline='\n') as f:
    eq('PC scope',True,T.name=='task-5' and D==T/'cl1328_wf_origin/aux_w05_index28')
    office={k:pin(k,T/p,h) for k,(p,h) in FILES.items()}
    receipt('C1','C2',18)
    receipt('C5','C6',25)
    receipt('C7','C8',20)
    old=load_module(office['C17'])
    idx=load_module(pin('index',D/'window_index.py',adapter))
    # Unrelated keys in full ordinal order. Deliberately not ordered by window label.
    full=(frame('a','Z',2,()),frame('b','Y',31,('u','v','w','x','y')),
          frame('c','A',1,()),frame('d','B',31,('z',)))
    a=idx.paper_index(full,('paper-A','N1',0,'0.1',material('N1')),old).windows
    b=idx.paper_index(full,('paper-B','N1b',2,'1.0',material('N1b')),old).windows
    raw=material('N2')
    c=idx.paper_index(full,('paper-C','N2',1,'0.1',raw),old).windows
    prior=(('paper-Z',0,None,0),('paper-Y',1,0,155),('paper-A',2,None,0),('paper-B',3,1,31))
    check_pair('original ordinal',(prior,prior),lambda p:(ordinals(p[0]),ordinals(p[1])),
               (a,b),(a,b[:3]+(b[3]._replace(ordinal=1),)))
    e=a[1].entries[128]
    check_pair('batch to window',((127,0,127,127),(128,1,0,128)),crossing,a,
               changed(a,1,128,e._replace(position=e.position._replace(index=0))))
    check_pair('N1 residual',(128,3,((26,'paper-s26',128),)),single,a,
               changed(a,1,128,e._replace(moves=(e.moves[0]._replace(object_id='paper-x'),))))
    u=b[1].entries[128]
    v=u.moves[:25]+(u.moves[25]._replace(direction=128),)+u.moves[26:]
    check_pair('N1b joint',(128,None,31,3967,(1,'paper-s01',3968),(26,'paper-s26',3993),(31,'paper-s31',3998)),
               joint,b,changed(b,1,128,u._replace(moves=v)))
    eq('N2 hand',(('S0','D','D'),('S0',-1,-1,None,None),('D',20,-1,'paper-s20',None),
                  (128,1,0),('R',20,1,'paper-s20','paper-v'),('native',20,'paper-s20',19),
                  ('candidate',1,'paper-v',32)),n2view(c))
    raw[1]['keys'][128]['candidate_id']='paper-w'
    try:idx.paper_index(full,('paper-C','N2',1,'0.1',raw),old)
    except ValueError as err:reason=str(err)
    else:reason='ACCEPTED'
    eq('N2 wrong candidate identity only','N2_PHYSICAL',reason)
    print('PASS 5 new paper comparisons. First four test independent witnesses, fifth tests input mapping. No access.',file=f)
