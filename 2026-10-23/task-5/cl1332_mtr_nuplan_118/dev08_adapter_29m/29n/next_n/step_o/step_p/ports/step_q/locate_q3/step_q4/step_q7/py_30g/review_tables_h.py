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
    # Administrative extraction only. No importing or replaying any worker or control.
    ds={"C5805":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/source_30h.txt","f30b6a5052d871c7fc63ca4039428dca9c2e912ce8c59040b0ef4d2fa863a1ed"],"C5807":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/field_basis_30h.txt","1f0d14eae9123fb3794981ff55b44d9c17d444c91cfc586f5fd61b0bf695d74b"],"C5036":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_06G.in.json","77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"],"C5039":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_07G.in.json","14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"],"C7814":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md","6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"],"C952":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json","7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"],"C7937":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json","87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"],"C4416":["cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh","e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"],"C8476":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"C7936":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py","04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"],"C1024":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl","8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"],"C4422":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json","8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"],"C1122":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json","6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"],"C5016":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py","a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"],"C5017":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py","baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"],"C8627":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json","be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"],"C5037":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json","281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e"],"C5035":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06G.in.json","1dcfb141dc450f5f1e49f43bc4b5fc488d14f3ee23d49d785f745f0bf1687e09"],"C5038":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_07G.in.json","5771c6d8338a88e14ef5d26287bc784a2151c1d5c161f03de420ab5f6ec937aa"],"C7696":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json","06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"],"C7697":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt","1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"],"C870":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py","98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"],"C8631":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py","4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"],"C8605":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json","e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8"],"C5024":["cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json","a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"],"C887":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json","ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C996":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json","f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"],"C997":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json","0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"],"C879":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json","4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"],"C888":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json","13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"],"C994":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py","3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"],"C995":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py","f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"],"C881":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py","144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"],"C890":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py","af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"]}
    def item(i):return ds['C'+str(i)]
    def version(i):return item(i)[1]
    def binding(i):
        name,digest=item(i)
        return name,digest
    def snap(i):
        f,h=item(i)
        return pin(T/f,h).decode('utf-8-sig').splitlines()
    def one(rows,tag):
        values=[s[len(tag):] for s in rows if s.startswith(tag)]
        eq('one '+tag,len(values),1)
        return json.loads(values[0])
    def enc(obj):return (json.dumps(obj,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
    a=snap(5805)
    b=snap(5807)
    lead=one(a,'SOURCE ')
    pkg=one(b,'FIELD 7696 1 ')
    gate=one(b,'FIELD 952 1 ')
    eq('source lock versus worker06_g',lead['composer']['sha256'],version(8631))
    eq('source bundle versus deployment',lead['runtime_source']['sha256'],version(5036))
    eq('authority not issued',lead['authorization'],False)
    for k in ('issue','request_sha256','spec_sha256','worker_sha256','observed_entry'):
        eq('original pending '+k,lead[k],None)
    eq('static gate publication',gate['release'],version(7937))
    eq('software source',gate['source'],version(7936))
    eq('software host',gate['host'],pkg['host'])
    files={**pkg['core'],**pkg['companion'],'cl149_gate':dict(path=gate['path'],real=gate['path'],sha256=gate['source'])}
    eq('named inputs',(len(pkg['core']),len(pkg['companion']),len(files)),(3,5,9))
    for step,k,r,u,e,b0,base,entry,inner,cur in [('01_s06_f3',5016,5035,5036,8627,996,879,994,5024,881),('03_s07_f3',5017,5038,5039,5037,997,888,995,887,890)]:
        seed=step[4:6]
        ref,bundle,worker=[one(a,'ADMIN '+str(i)+' ') for i in (r,u,e)]
        eq(step+' scope',bundle['scope']['step'],step)
        eq(step+' host',bundle['runtime']['host'],gate['host'])
        eq(step+' keeper',worker['keeper_pin'],version(k))
        runtime=enc(bundle['runtime'])
        if seed=='06':eq('worker06_g reviewed_runtime encoding',sha(runtime),lead['runtime_sha256'])
        eq(step+' pending docs',sorted(j for j,v in ref['documents'].items() if v is None),['deployment','imports','wayformer'])
        eq(step+' nine map primary', {j:bundle['runtime']['modules'][j] for j in [*pkg['core'],'cl149_gate']},{j:files[j] for j in [*pkg['core'],'cl149_gate']})
        review=dict(host=pkg['host'],scope=pkg['scope'],step=step,seed=bundle['scope']['seed'],attempt=None,
                    release=gate['release'],files=files,installation=version(952),static8=version(7814),
                    gate_reviewed=None,imports_reviewed_before_entry=None,
                    other_dependencies_covered_by_original_runner=None)
        put(Z/('SITE_REVIEW_'+seed+'H.in.json'),enc(review))
        put(Z/('RUNTIME_'+seed+'H.json'),runtime)
        lines=[['field','role','T5_relative_source_or_empty','source_sha256_or_empty','requirement']]
        def row(key,role,i,info):
            lines.append([key,role,*(binding(i) if i else ('','')),info])
        row('worker.keeper_pin','candidate',k,'keeper program bytes, independent approval required')
        row('worker','candidate',e,'PC_UNISSUED, not worker.sh')
        row('entry','original',entry,'unchanged F3 entry')
        row('BASE','original',base,'control root')
        row('RELEASE_4.json','original',7696,'control root')
        row('current','original',cur,'fixed, review and prepare')
        row('custody/WORKER_'+seed+'B.in.json','original',b0,'keep original template, not G')
        row('custody/inner.json','original',inner,'per step')
        row('custody/admin_link.py','original',5046,'separate administrative keeper pin')
        row('custody/THREE_4.txt','original',7697,'three core file locks')
        row('reference draft','pending',r,'not final reference.json')
        row('deployment','review target',u,'SHA of canonical scope, runtime, alias, native after review')
        row('imports.binding','review target',u,'same binding after review, SOFTWARE_ONLY_NO_DATA')
        row('imports.reviewed_before_entry','pending',None,'coordinator independent import review')
        row('reviewed_runtime','candidate',u,'runtime object only, see RUNTIME_'+seed+'H.json')
        for role,i in [('python',8476),('numpy',4416),('h5py',1024),('gate_source',7936)]:
            row('documents.'+role,'original',i,'custody/'+item(i)[0].split('/')[-1])
        for role,i in [('python',4422),('h5py',1122),('publication',7937)]:
            row('proof.'+role,'fixed',i,'custody/'+item(i)[0].split('/')[-1])
        for name in ['deployment','imports','wayformer']:
            row('documents.'+name,'pending',None,'independent bytes for custody/'+name+'.doc')
        row('peer.host + peer.versions.{python,numpy,h5py}','pending',None,'original Wayformer scoring evidence, compare only')
        row('site.static8','installation',7814,'static eight-file receipt')
        row('site.installation','installation',952,'static single-file receipt')
        row('site','pending',870,'after independent review only, separate attempt, see SITE_REVIEW_'+seed+'H.in.json')
        row('prior','pending' if seed=='07' else 'initial',None,'01 and 02 reconciliations at use' if seed=='07' else 'empty list plus original intake check')
        row('owner_pin, desk_pin, issue_pin, station, authorized_at','pending',None,'independent issue records, time stays outside admission')
        row('reference, site, request, issue, spec, worker, launch','pending',None,'final pins only after their original bytes are fixed')
        put(Z/('ENV_FIELDS_'+seed+'H.tsv'),(''.join('\t'.join(z)+'\n' for z in lines)).encode())
        log('SUMMARY',step,'table rows',len(lines)-1,'fields with pending decisions remain unissued')
    log('SCOPE two named review projections only. No independent approvals, entry, runtime observation or sample access.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
