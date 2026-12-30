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
    # New reference material only. No business modules, access log, service, or approval.
    from copy import deepcopy
    from types import ModuleType
    ds={"C6300":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/REF_WF_241.md","4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e"],"C6301":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/CLAIMS_REF_WF_241.txt","60cb1190e0f15d6382125fdbed6d5adf2605da126f3ec1f31002fa521b8453b7"],"C6212":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/approved_i/deployment.doc","1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"],"C6213":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/approved_i/imports.doc","2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"],"C6214":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_06I.in.json","6d3f1e3d7b539fbf63c7072e1cf80976786270cd6bbdec00dac07ba0d8c6ab20"],"C6215":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/REFERENCE_07I.in.json","0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6"],"C6218":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/CONTROL_06I.tsv","c3a81df1903b0ef6cafacc2d7c170adcb61b41e48f2c9ce728497741cf5667b0"],"C5810":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_06H.in.json","7a671e964d71c99eb3f0c62f56be48b65ca58464246e474ceede0db7b3c9b70d"],"C5813":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/SITE_REVIEW_07H.in.json","4dae838ad712b2ed105eda287c362729aefac275d81e2fdb3c9fcbaf6f25cc8e"],"C881":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py","144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"],"C890":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py","af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"],"C5024":["cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json","a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"],"C887":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json","ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7"],"C5046":["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"C4416":["cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh","e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"],"C7697":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt","1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"],"C8476":["cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py","490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"],"C1024":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl","8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"],"C7936":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py","04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"],"C5036":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_06G.in.json","77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"],"C5039":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/BUNDLE_07G.in.json","14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"],"C952":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json","7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"],"C7814":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md","6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"],"C7937":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json","87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"],"C7696":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json","06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"]}
    def item(n):return ds['C'+str(n)]
    def identity(n):return item(n)[1]
    def canon(v):return (json.dumps(v,ensure_ascii=False,allow_nan=False,sort_keys=True,separators=(',',':'))+'\n').encode()
    text=pair(T/item(6300)[0],identity(6300),identity(6301))
    source={n:pin(T/item(n)[0],identity(n)) for n in [6300,6212,6213,6214,6215,6218,5810,5813,881,890,5024,887,5046,4416,7697,8476,1024,7936,5036,5039,952,7814,7937,7696]}
    terms=re.findall(chr(96)+r'([^'+chr(96)+r']+)'+chr(96),text.splitlines()[3])
    eq('independent line four',terms,['peer.host = newslab-server-241','Python = 3.10.22','NumPy = 2.2.6','h5py = 3.16.0'])
    host,py,np,h5=[x.split(' = ')[1] for x in terms]
    expected=dict(host=host,versions=dict(python=py,numpy=np,h5py=h5))
    docs={role:source[n] for role,n in dict(python=8476,numpy=4416,h5py=1024,gate_source=7936,deployment=6212,imports=6213,wayformer=6300).items()}
    def boundary(buf,src,base,seed):
        if sha(src)!=identity(6300):return 'document'
        v=json.loads(buf)
        if v['documents']['wayformer']!=identity(6300):return 'document pin'
        if v['peer']!=expected:return 'peer'
        v['peer']=deepcopy(base['peer'])
        v['documents']['wayformer']=None
        return 'OK' if canon(v)==canon(base) else 'unrelated field'
    def site_patch(v,base):
        o=deepcopy(base)
        o['imports_reviewed_before_entry']=True
        return 'OK' if canon(o)==canon(v) else 'site boundary'
    dest={}
    for seed,step,i,sw,inside,pack,siteh in [('06','01_s06_f3',6214,881,5024,5036,5810),('07','03_s07_f3',6215,890,887,5039,5813)]:
        base=json.loads(source[i])
        r=deepcopy(base)
        eq(step+' original vacant',(r['documents']['wayformer'],r['peer']),(None,dict(host=None,versions=dict(python=None,numpy=None,h5py=None))))
        eq(step+' independently bound',(r['scope']['step'],r['deployment'],r['imports']['binding'],r['imports']['reviewed_before_entry']),(step,identity(pack),identity(pack),True))
        r['documents']['wayformer']=identity(6300)
        r['peer']=deepcopy(expected)
        body=canon(r)
        eq(step+' positive',boundary(body,docs['wayformer'],base,seed),'OK')
        bad=docs['wayformer']
        eq(step+' changed source',boundary(body,bad[:-1]+bytes([bad[-1]^1]),base,seed),'document')
        for k in ['host','python','numpy','h5py']:
            wrong=deepcopy(r)
            field=wrong['peer'] if k=='host' else wrong['peer']['versions']
            field[k]+='x'
            eq(step+' change only '+k,boundary(canon(wrong),docs['wayformer'],base,seed),'peer')
        # Review a canonical candidate in memory. The independent desk supplies any live pin.
        m=ModuleType('software_reference_'+seed)
        exec(compile(source[sw],item(sw)[0],'exec',dont_inherit=True),m.__dict__)
        inputs=dict(inner=source[inside],admin=source[5046],historic=source[4416],three=source[7697])
        review=m.prepare(inputs,body,sha(body),docs)
        eq(step+' original prepare review',(review['reference'],review['environment']['runtime']==r['runtime'],review['history'],review['authorization']),(sha(body),True,'UNVERIFIED',False))
        eq(step+' comparison from original prepare',review['comparison'],{k:True for k in ('host','python','numpy','h5py')})
        changed=dict(docs)
        changed['wayformer']=bad[:-1]+bytes([bad[-1]^1])
        try:m.prepare(inputs,body,sha(body),changed)
        except ValueError as e:why=str(e)
        else:why='accepted'
        eq(step+' original prepare document rejection',why,'document wayformer')
        review0=json.loads(source[siteh])
        eq(step+' original site fields', sorted(k for k,v in review0.items() if v is None),['attempt','gate_reviewed','imports_reviewed_before_entry','other_dependencies_covered_by_original_runner'])
        eq(step+' site identities',(review0['step'],review0['release'],review0['static8'],review0['installation']),(step,identity(7937),identity(7814),identity(952)))
        package=json.loads(source[7696])
        eq(step+' mapping',review0['files']==dict(package['core'],**package['companion'],cl149_gate=dict(path=m.GATE,real=m.GATE,sha256=identity(7936))),True)
        site=deepcopy(review0)
        site['imports_reviewed_before_entry']=True
        eq(step+' site draft',site_patch(site,review0),'OK')
        eq(step+' change only gate_reviewed',site_patch(dict(site,gate_reviewed=True),review0),'site boundary')
        dest['REFERENCE_'+seed+'I2.json']=body
        dest['SITE_REVIEW_'+seed+'I2.in.json']=canon(site)
        log('SUMMARY',step,'reference',sha(body),'7/7 software documents','comparison',review['comparison'],'authorization',review['authorization'])
    dest['approved_i/wayformer.doc']=docs['wayformer']
    tab=[l.split('\t') for l in source[6218].decode('utf-8').splitlines()]
    changes={'custody/wayformer.doc':('approved_i/wayformer.doc','EXACT','documents.wayformer original review, not launch evidence'),
             'custody/reference.json':('REFERENCE_06I2.json','REVIEW','complete candidate for independent review; issue only after authentication'),
             'custody/site.json':('SITE_REVIEW_06I2.in.json','PER_ISSUE','imports reviewed, attempt and two remaining checks pending; route_7.site after independent review')}
    revised=[]
    for row in tab:
        if row[0] in changes:
            n,tag,desc=changes[row[0]]
            row[1:]=[tag,(Z/n).relative_to(T).as_posix(),sha(dest[n]),sha(dest[n]) if tag=='EXACT' else '',desc]
            revised.append(row[0])
    eq('control delta',sorted(revised),sorted(changes))
    dest['CONTROL_06I2.tsv']=''.join('\t'.join(r)+'\n' for r in tab).encode()
    for name,data in dest.items():
        put(Z/name,data)
        eq('binary readback '+name,(Z/name).read_bytes()==data,True)
        log('SUMMARY',name,sha(data))
    log('SCOPE two new seven-document references, software-only prepare, local candidates. No live pin, log, issue, station, launch, or actual host comparison.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
