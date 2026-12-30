from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    # Local administrative copy and reference drafts only. No signing or live entry.
    import copy
    pins={"C6200":["cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md","1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"],"C6201":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOYMENT_30I.txt","a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2"],"C6202":["cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md","2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"],"C6203":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_IMPORTS_30I.txt","9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0"],"C5035":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06G.in.json","1dcfb141dc450f5f1e49f43bc4b5fc488d14f3ee23d49d785f745f0bf1687e09"],"C5036":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_06G.in.json","77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"],"C5038":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_07G.in.json","5771c6d8338a88e14ef5d26287bc784a2151c1d5c161f03de420ab5f6ec937aa"],"C5039":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_07G.in.json","14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"],"C5811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json","a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"],"C5814":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_07H.json","e6a959fdfa030c9b6d737366afd796f2751f86fcffe371ff107114602472feab"],"C8476":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"C4416":["cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh","e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"],"C1024":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl","8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"],"C7936":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py","04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"]}
    def item(i): return pins['C'+str(i)]
    def read(i):
        p,h=item(i)
        return pin(T/p,h)
    def enc(x):return (json.dumps(x,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n').encode()
    roles={'deployment':6200,'imports':6202}
    docs={}
    for name,i in roles.items():
        f,h=item(i)
        body=pair(T/f,h,item(i+1)[1])
        lines=body.splitlines()
        docs[name]=read(i)
        expected='06、07 分别对应原最低可用性判定 01_s06_f3、03_s07_f3。06 的 binding 为 '+item(5036)[1]+'。07 的 binding 为 '+item(5039)[1]+'。两个运行表分别按原规范取本颗 runtime，严禁替换使用。'
        eq(name+' approved assignments',lines[4].split('[')[0],expected)
        eq(name+' role',('供部署文件位' if name=='deployment' else '供导入位') in lines[6],True)
        if name=='imports':eq('review scope','同意原表 imports.reviewed_before_entry 取真，范围 SOFTWARE_ONLY_NO_DATA' in lines[5],True)
    eq('distinct review identities',len(set(map(sha,docs.values()))),2)
    refs={}
    for seed,step,src,bid,rid,other in [('06','01_s06_f3',5035,5036,5811,5039),('07','03_s07_f3',5038,5039,5814,5036)]:
        orig=json.loads(read(src))
        b=read(bid)
        expected_pin=item(bid)[1]
        eq(step+' scope',orig['scope'],dict(purpose='minimum_usability_gate',step=step,seed=int('202610'+seed)))
        eq(step+' exact scope/runtime/alias/native',enc({k:orig[k] for k in ('scope','runtime','alias','native')})==b,True)
        eq(step+' runtime',enc(orig['runtime'])==read(rid),True)
        eq(step+' module and native table lengths',(len(orig['runtime']['modules']),len(orig['native'])),(21,21))
        fixed={k:item(i)[1] for k,i in [('python',8476),('numpy',4416),('h5py',1024),('gate_source',7936)]}
        eq(step+' original sources',orig['documents'],dict(fixed,wayformer=None,deployment=None,imports=None))
        eq(step+' peer',orig['peer'],dict(host=None,versions=dict(python=None,numpy=None,h5py=None)))
        eq(step+' history',orig['history'],'UNVERIFIED')
        eq(step+' deployment before',orig['deployment'],None)
        eq(step+' import fields before',orig['imports'],dict(binding=None,reviewed_before_entry=None,scope='SOFTWARE_ONLY_NO_DATA'))
        r=copy.deepcopy(orig)
        for role,blob in docs.items():r['documents'][role]=sha(blob)
        r['deployment']=sha(b)
        r['imports'].update(binding=sha(b),reviewed_before_entry=True)
        def review(v,files):
            for role,i in roles.items():
                if sha(files[role])!=item(i)[1] or v['documents'][role]!=item(i)[1]:return role+'.doc'
            if v['deployment']!=expected_pin:return 'deployment'
            if v['imports']['binding']!=expected_pin:return 'imports.binding'
            if v['imports']['reviewed_before_entry'] is not True:return 'review'
            z=copy.deepcopy(v)
            z['documents']['deployment']=z['documents']['imports']=None
            z['deployment']=z['imports']['binding']=z['imports']['reviewed_before_entry']=None
            if enc(z)!=enc(orig):return 'retained'
            return 'OK'
        eq(step+' positive',review(json.loads(enc(r)),docs),'OK')
        for role,raw in docs.items():
            bad=dict(docs)
            bad[role]=raw[:-1]+bytes([raw[-1]^1])
            eq(step+' mutation '+role,review(r,bad),role+'.doc')
        for key,leaf,val,why in [('deployment',None,item(other)[1],'deployment'),('imports','binding',item(other)[1],'imports.binding'),('imports','reviewed_before_entry',False,'review'),('peer','host',orig['runtime']['host'],'retained')]:
            bad=copy.deepcopy(r)
            if leaf is None:bad[key]=val
            else:bad[key][leaf]=val
            eq(step+' mutation '+why,review(bad,docs),why)
        eq(step+' unresolved docs',[k for k,x in r['documents'].items() if x is None],['wayformer'])
        log('SUMMARY',step,'binding',expected_pin,'documents 6/7; peer and Wayformer evidence pending; history remains',r['history'])
        refs[seed]=enc(r)
    d=Z/'approved_i'
    d.mkdir()
    for name,raw in docs.items():
        p=d/(name+'.doc')
        put(p,raw)
        eq(name+' binary copy',p.read_bytes()==read(roles[name]),True)
    for seed,buf in refs.items():
        p=Z/('REFERENCE_'+seed+'I.in.json')
        put(p,buf)
        eq(seed+' reference draft exact readback',p.read_bytes()==buf,True)
        log('SUMMARY',p.name,sha(buf))
    log('SCOPE 2 positive and 12 single-change negatives, software reference drafts only. No site, authority, execution, sample or peer access.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
