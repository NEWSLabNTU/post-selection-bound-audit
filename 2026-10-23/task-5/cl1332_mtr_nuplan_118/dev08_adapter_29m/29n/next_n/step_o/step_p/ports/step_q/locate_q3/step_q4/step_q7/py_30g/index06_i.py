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
    # Source index for the custodian. Read previously approved PC software only.
    import ast
    files={"C8605":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json","e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8"],"C879":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json","4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"],"C7696":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json","06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"],"C992":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py","a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a"],"C881":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py","144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"],"C994":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py","3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"],"C882":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py","f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"],"C870":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py","98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"],"C884":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py","62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"],"C883":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py","5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"],"C5010":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py","74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"],"C5016":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py","a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"],"C6125":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in","bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"],"C6126":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in","1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"],"C6127":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json","62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"],"C996":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json","f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"],"C5024":["cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json","a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C7697":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt","1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"],"C4416":["cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh","e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"],"C8476":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"C1024":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl","8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"],"C7936":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py","04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"],"C4422":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json","8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"],"C1122":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json","6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"],"C7937":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json","87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"],"C6212":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/approved_i/deployment.doc","1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"],"C6213":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/approved_i/imports.doc","2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"],"C6214":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I.in.json","6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20"],"C5810":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_06H.in.json","7a671e964d71c99eb3f0c62f56be48b65ca58464246e474ceede0db7b3c9b70d"],"C5811":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/RUNTIME_06H.json","a62befca57997724f086bdc4f1b7a81b7371d72eb2bc83f32386b0050a054be5"],"C8627":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json","be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"],"C8631":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py","4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"],"C5013":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C6110":["cl_mainline_coord_resume_20261226/takeover/budget29j/desk29j.py","c1267faba86d53bfd94a4329b47151b268800eb42712d506a2ba9304651a6bad"],"C6111":["cl1332_mtr_nuplan_118/primary_29a/admin_29d/receive06.py","6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33"],"C6113":["cl1332_mtr_nuplan_118/primary_29a/collect_29f/disks06.py","69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6"],"C6117":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json","8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"],"C6123":["cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29j/volume29j.py","aa061b41c2e0bdbabd03a4bf1869770c4d08f6a532f1febb38290bb403a1fa6f"],"C6129":["cl1332_mtr_nuplan_118/primary_29a/entry29.py","f2a568cee62e0e0c603f10fd0ade176d240d02e080f52c647809dce99c4247d8"]}
    def item(i):return files['C'+str(i)]
    def h(i):return item(i)[1]
    blobs={}
    for k,(p,digest) in files.items():
        blobs[int(k[1:])]=pin(T/p,digest)
    def obj(i):return json.loads(blobs[i])
    def text(i):return blobs[i].decode('utf-8-sig')
    def fields(i,names):
        out={}
        for a in ast.parse(text(i)).body:
            if isinstance(a,ast.Assign) and isinstance(a.targets[0],ast.Name) and a.targets[0].id in names:
                out[a.targets[0].id]=ast.literal_eval(a.value)
        return out
    step='01_s06_f3'
    src=obj(8605)
    root=src['control']
    row=obj(6127)['sequence'][0]
    ext=obj(6126)
    probe=obj(6125)['UNISSUED_ADAPTER'].encode()
    ref=obj(6214)
    worker=obj(8627)
    eq('control',(step,root),(row['step'],ext['spec_template']['control']))
    eq('control exact',root,'/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/'+step)
    eq('identity',(src['scope'],src['status'],src['authorization']),(ref['scope'],'PC_UNISSUED',False))
    eq('source originals',[src[k]['sha256'] for k in ('extension','outer','entry','template','composer')],[h(i) for i in (6126,6125,994,996,8631)])
    eq('probe embedded',(sha(probe),row['probe_bytes_sha256']),(src['probe_sha256'],src['probe_sha256']))
    eq('expected runtime only',h(5811),src['runtime_sha256'])
    eq('deployment step mapping',ref['deployment'],ref['imports']['binding'])
    eq('G status',(worker['keeper_pin'],worker['worker_sha256'],worker['status']),(h(5016),None,'PC_UNISSUED'))
    eq('administrative packet reserved fields',[obj(6117)[n] for n in ('dispatch','issue','lease','permit','send','request_bytes')],[None]*6)
    eq('role order',fields(6129,{'ROLES'})['ROLES'],('request','worker','launch','spec','probe','bindings'))
    eq('old source identity only',row['original'],{'../review/'+k:v for k,v in ext['base'].items()})
    launch=ext['launch_template']
    log('LAUNCH_TEMPLATE_SOURCE (PC_UNISSUED, not rendered)')
    for n,line in enumerate(launch.splitlines(),1):log('OUTER',n,line)
    log('WORKER_SOURCE (PC_UNISSUED, not rendered)')
    for n,line in enumerate(worker['worker_template'].splitlines(),1):log('INNER',n,line)
    dirs={Path(item(i)[0]).name:i for i in (879,7696,992,881,994,882,870,884,883,5010)}
    eq('control original files',src['direct_control']=={f:dict(file=item(i)[0],sha256=h(i)) for f,i in dirs.items()},True)
    direct=fields(994,{'LOCKS'})['LOCKS']
    eq('link locked supports',direct,{f:h(i) for f,i in dirs.items() if i not in (879,7696,994)})
    roles=fields(5016,{'INPUTS','DOCS','PROJECTIONS','TEMPLATE','FIXED'})
    docs={'python':8476,'gate_source':7936,'h5py':1024,'deployment':6212,'imports':6213}
    eq('six independent document roles',ref['documents'],dict({n:h(i) for n,i in docs.items()},numpy=h(4416),wayformer=None))
    projections={'python':4422,'h5py':1122,'publication':7937}
    eq('three fixed projections',roles['FIXED'],{n:h(i) for n,i in projections.items()})
    tab=[['target_relative_to_control','status','source_relative_to_T5','source_sha256','bytes_at_target_sha256_if_fixed','meaning']]
    def rowfile(name,status,i=None,meaning='',derived=None):
        rel,digest=item(i) if i else ('','')
        tab.append([name,status,rel,digest,(derived or digest) if status in ('EXACT','DECODE') else '',meaning])
    for n,i in dirs.items():rowfile(n,'EXACT',i,'SOURCE_06_G.direct_control')
    rowfile('keeper06.py','EXACT',5016,'program bytes, independent approval separate from administrative keeper')
    rowfile('start_probe.py','DECODE',6125,'UNISSUED_ADAPTER UTF-8 only, never deploy the JSON container',sha(probe))
    rowfile('custody/'+roles['TEMPLATE'],'EXACT',996,'original template B for keeper readback')
    for key,i in [('inner',5024),('admin',5046),('historic',4416),('three',7697)]:
        rowfile('custody/'+roles['INPUTS'][key],'EXACT',i,key+' (historic doubles as NumPy evidence)')
    for role,i in docs.items():
        rowfile('custody/'+roles['DOCS'][role],'EXACT',i,'documents.'+role)
    for role,i in projections.items():
        rowfile('custody/'+roles['PROJECTIONS'][role],'EXACT',i,'proof.'+role)
    rowfile('custody/'+roles['DOCS']['wayformer'],'PEER',None,'existing independently authenticated Wayformer scoring environment only')
    rowfile('custody/reference.json','PEER',6214,'draft only, complete peer and documents.wayformer then independently approve final bytes')
    rowfile('custody/site.json','PER_ISSUE',5810,'draft only, review actual attempt and nine sources then route_7.site')
    rowfile('request.json','PER_ISSUE',6127,'first request template locator only, actual final bytes require approved dependencies')
    rowfile('custody/admission.json','PER_ISSUE',5016,'schema in _admit only, original desk must authenticate ten fields')
    rowfile('start.spec.json','PER_ISSUE',8631,'freeze.spec_bytes with issue and approved request')
    rowfile('worker.sh','PER_ISSUE',8631,'freeze.worker_bytes, must match original B plus issue, request, spec, keeper')
    eq('control target duplicates',len(set(v[0] for v in tab[1:])),len(tab)-1)
    log('SUMMARY CONTROL',root)
    for status in ('EXACT','DECODE','PEER','PER_ISSUE'):
        group=[r[0] for r in tab if r[1]==status]
        log('SUMMARY',status,len(group),','.join(group))
    log('SUMMARY outside target list: final launch and bindings need approved exact bytes; attempt created only at launch. PC authority absent.')
    for n in [994,5016,6113]:
        for j,l in enumerate(text(n).splitlines(),1):
            if (n==994 and j>=118) or (n==5016 and j>=95) or (n==6113 and 29<=j<=48):
                log('SOURCE',n,j,l)
    put(Z/'CONTROL_06I.tsv',''.join('\t'.join(z)+'\n' for z in tab).encode())
    log('SCOPE mapping from local software sources only, no access to request data, no execution, no source unpack, no site preflight or rights.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
