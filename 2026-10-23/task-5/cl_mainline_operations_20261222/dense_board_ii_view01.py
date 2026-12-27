"""One account, one new local science view. Does not call the collectors or read their stdout."""
import ast, hashlib, json, math, os, sys, types
from datetime import datetime, timezone, timedelta
from pathlib import Path
if not (__debug__ and sys.flags.isolated and sys.flags.no_site and sys.dont_write_bytecode):
    raise SystemExit('require -IBS')
M=Path(__file__).resolve().parent
T=M.parent
DEST=M/'dense_board_ii_20261222'
NAME='DENSE_WOMD_SCIENCE.json'
TASK='01a2920b-47dc-7981-b42b-9c08a501e3d5'
AUTH='8a8a1561466b58c6af09db1bca45d51f595f74dbaa2d1797217b304ce7feb868'
ADMIN='cc984a689eb6aca1c8eda4d31077f4a31cf026e5e9d39a8c874d369eb1092a17'
FP='2b6e2977d6e643e00db2a450920e2a8f3d61c82bb186ba15b28ba32c52871489'
def require(q,why):
    if not q: raise RuntimeError(why)
def sha(b):return hashlib.sha256(b).hexdigest()
def pin(p,h):
    b=p.read_bytes()
    require(sha(b)==h,'pinned file')
    return b
def src(p,h,key):
    require(key not in sys.modules,'import')
    obj=types.ModuleType(key)
    obj.__file__=str(p)
    sys.modules[key]=obj
    exec(compile(pin(p,h),str(p),'exec'),vars(obj))
    return obj
def dump(x):
    return json.dumps(x,ensure_ascii=True,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def checks():
    a=json.loads(pin(M/'OWNER_DENSE_BOARD_II_20261222.json',AUTH))
    require(a['threadId']==TASK and a['userMessage']['id']=='01a29ce3-2b84-7d42-8bb7-d222b395c8b3'
            and a['userMessage']['type']=='userMessage' and a['userMessage']['content'][0]['text'].strip()=='授权'
            and a['question']['id']=='msg_0b0ddf9e3c0bda89016b2a1c1b1a0c87d0a8a118cf7a7883bf','scope')
    for base,doc,receipt in (
      ('DENSE_T1_ADMIN_RECEIPT_20261222_r2','13dad8ae9b6e5527af915127e9005e4132588b71ecbdad063441e0122c7836fa','b36828f47d17d71820d12c7fbeba1777a85d6f421e97de70974d23e238a626cb'),
      ('DENSE_FOUR_RECEIPT_20261222_r2','8ff6ad15c48c623792e2ed6ad2268946b510eadff9738fd96e7c7d031dbcc49d','7991cb17c74d058ecfb6e7cc2d41c90dec226575312b244dd55997d8f283d98a')):
        pin(M/(base+'.md'),doc)
        require(pin(M/('CLAIMS_'+base+'.txt'),receipt).decode('utf-8-sig').strip().endswith('RESULT: PASS'),'review')
    return json.loads(pin(M/'records/DENSE_10471_ADMIN_01.json',ADMIN))
A=src(M/'dense_admin_closed01.py','b0bef7ddfafe697d09a774d0d1e0c77db069a1a64e25618041ec96195f08dd01','table_audit')
G=src(M/'dense_four_ownercheck01.py','7074b4b29b8e5289a0e7d47db3edb30e71ea00a63d1f8aecb35cbc3f26308626','groups_audit')
F=src(M/'dense_fingerprints_01.py','4f153378b717149e1d9eebd7f2b03c5cda26f957f2f165b7dddb2ad9ebd69bf7','point_audit')
def project(p,g,fp):
    main,side=p['primary'],p['supplement']
    require(set(main)=={'rows','passing'} and set(side)=={'rows','fields'},'table keys')
    require(len(main['rows'])==32 and all(len(r)==2 for r in main['rows']),'table shape')
    result=A.assess(p)
    require(result.get('supplement_shape') and result.get('W2_originals_match'),'validation')
    require(F.make(main)==fp,'primary fingerprint')
    require(G.v.accepted(g),'groups')
    for i,member in enumerate(G.f.GROUPS):
        m={row[7]:row for _,row in main['rows'][8*i:8*i+8]}
        require(dump(m['W2'][8])==dump(side['rows'][i][3]),'side W2 point')
        for k,field in [('W1','S|F0'),('W4','N6|F0')]:
            v=g['arms'][member][field]
            require(v is not None and dump(m[k][8:11])==dump([v['point'],v['A95'],v['undefined']]),'shared arm')
    view={'primary':{'passing':main['passing'],'rows':main['rows']},
          'supplement':{'fields':side['fields'],'rows':side['rows']},
          'groups':{k:g[k] for k in ('ratios','transfer','diagnostics','arms')}}
    return dump(view),result
def same(b,p,g):
    x=json.loads(b)
    require(set(x)=={'primary','supplement','groups'} and b==dump(x),'copy')
    # Preserve numeric types, signed zeros, original member order, and suppression exactly.
    for k in ('primary','supplement'):
        require(dump(x[k])==dump(p[k]),k)
    require(dump(x['groups'])==dump(g),'groups')
    return {k:sha(dump(v)) for k,v in x.items()}
def synthetic():
    import copy
    G.load(G.V/'receive.py','32154fe88653e3ad968acad03aaafba6ca7b9ff8008a9e57dbf70f5ff91305d5','receive')
    z=G.load(G.V/'synthetic.py','a95865e6fb335e3ded391f403e5e53d9608d72e2fbf184849037aaf8fc0567f7','fixture')
    data=z.verify(z.BLOBS)
    tree=ast.parse(pin(G.D/'join30/outer30_r2/summary30.py','16f6c8e833527202c158fbc595e1b4fad443e5027d87d9ce23faf32df94a5dac'))
    d={u.targets[0].id:u.value for u in tree.body if isinstance(u,ast.Assign)}
    ss=F.ss
    rows=[]
    side=[]
    for i,member in enumerate(G.f.GROUPS):
        ids=[ss[i]] if i<3 else ss
        for label,k in zip(ast.literal_eval(d['LABELS']),ast.literal_eval(d['ORDER'])):
            c=data['arms'][member].get({'W1':'S|F0','W4':'N6|F0'}.get(k))
            v=[c['point'],c['A95'],c['undefined']] if c else [1.0,[-1.,2.],0]
            grade='D' if i==3 and k in ('W1','W2','W3','W4') else None
            rows.append([label,['DenseTNT','3 of three registered seeds pass','F0-29','mm','joint' if i==3 else 'seed',ids,3.0 if i==3 else None,k]+v+[grade,'available']])
        side.append(['DenseTNT','WOMD',member if i<3 else 'mean']+[1.0]*26+[30,0,5858,'same_read'])
    p={'primary':dict(rows=rows,passing=ss),'supplement':dict(fields=ast.literal_eval(d['HEAD'].func.value).split(),rows=side),'admin':z.CANARY}
    fp=F.make(p['primary'])
    b,_=project(p,data,fp)
    same(b,p,data)
    require(z.CANARY.encode() not in b,'unexpected metadata')
    missing=copy.deepcopy(data)
    missing['arms']['joint']['M1']=None
    missing['ratios']['joint']['native_rot']={'state':'incomplete'}
    out,_=project(p,missing,fp)
    same(out,p,missing)
    reject=0
    for i in range(6):
        q,g=copy.deepcopy((p,data))
        if i==0:g['arms']['joint']['S|F0']['A95']=[-1.,2.01]
        if i==1:q['supplement']['rows'][1][3]=math.nextafter(1.0,2.0)
        if i==2:q['primary']['rows'][0][1][8]=math.nextafter(1.0,2.0)
        if i==3:g['diagnostics']['raw']=z.CANARY
        if i==4:q['primary']['private']=z.CANARY
        if i==5:q['primary']['rows'][8][1][5]=[ss[0]]
        try:project(q,g,fp)
        except (RuntimeError,G.f.Hold):reject+=1
    require(reject==6,'synthetic')
    print('Synthetic only: primary, supplement, groups roundtrip. Preserved null and incomplete. Excluded admin. Refused six changes.')
def deliver(admin):
    acl=src(T/'cl1330_keyan10/t1/exit_custody/owner_only.py','25a74dce42e47dea3f954ccbf4b435c81a7e48ae6a3025c8ce8258bf29ca2064','owner_board')
    acl.identity()
    acl.hold(M)
    require(not os.path.lexists(DEST),'already exists')
    fp=pin(M/'records/DENSE_FOUR_POINTS24_01.json',FP)
    original=json.loads(pin(M/'records/dense_admin_closed01.txt','baeab284f40cdf9b7c3db4d5f3836eef4b563d2642cfd876f4e3eb5c0608f7c1').decode('utf-8-sig'))
    require(admin['log_number']==10471 and admin['public_release'] is False and admin['binding']==G.PIN,'four identity')
    p=A.check_chain('10458','d2beb1a2881840649248a7bc9b84f8f3f99236b04ee9c49bc0951abaf2ab01fa','e88774da3ae6c1fc849016820a2c45fda588a518e9ef2bedaffefaba56c78631')
    g=G.owner('10471',admin['metadata_sha256'],admin['wire_sha256'],admin['approved_envelope_sha256'])
    b,r=project(p,g,fp)
    require(r==original,'primary status')
    info=G.inspect_groups(g)
    require(all(admin['controlled_local_review'][k]==v for k,v in info.items()),'four status')
    expect=same(b,p,g)
    acl.protect(DEST,fresh=True)
    out=DEST/NAME
    with out.open('xb') as f:
        acl.private(out,False)
        require(f.write(b)==len(b),'short write')
        f.flush()
        os.fsync(f.fileno())
    acl.private(DEST,True)
    acl.private(out,False)
    verify=pin(out,sha(b))
    require(same(verify,p,g)==expect and verify==b,'readback')
    acl.private(out,False)
    print(json.dumps(dict(time=datetime.now(timezone(timedelta(hours=8))).isoformat(),recipient=TASK,
                acl='original account only',bytes=len(b),sha256=sha(b),section_sha256=expect,
                primary_rows=len(p['primary']['rows']),side_rows=len(p['supplement']['rows']),
                side_columns=len(p['supplement']['fields']),fingerprints=len(json.loads(fp)),W2_matches=4,
                shared_arm_point_interval_undefined_matches=8,unchanged_on_readback=True,**info),sort_keys=True))
if __name__=='__main__':
    try:
        admin=checks()
        if sys.argv[1:]==['test']:synthetic()
        elif sys.argv[1:]==['owner-board-ii']:deliver(admin)
        else:raise RuntimeError('mode')
    except Exception as e:
        print('HOLD',type(e).__name__,str(e) if type(e) is RuntimeError else '')
        raise SystemExit(1)
