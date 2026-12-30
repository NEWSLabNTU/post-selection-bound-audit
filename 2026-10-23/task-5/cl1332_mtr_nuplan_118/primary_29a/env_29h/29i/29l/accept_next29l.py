"""P06 29L. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[4]
pins={
 "C6800": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_NEXT_29L.md",
  "9878618d2c98e1c4a3213b0df53872c6cfcc8bf1b83f2f7d383c015ee8af8363"
 ],
 "C6801": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_P09_NEXT_29L.txt",
  "60c1075f9176c34cac588d54ee70499f00c0adb2010fe1b649283aadd69e9fa9"
 ],
 "C6802": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/step0_next29l.py",
  "4bc05c516f91ed0740fc74f3cb9a04d212e9346379b181f9fa18494226323d52"
 ],
 "C6803": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/records/step0_next29l.txt",
  "79a15b5f4129de8c7fab3623e63642af712f24284f83271ccb85553458e86af2"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C4063": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C4622": [
  "cl_mainline_coord_resume_20261226/takeover/P06_VOLUME_ORDER_29J.md",
  "ecc33b9e0214ff8bfc3cc19f3b5bd350267b65d4cc95a44342753f1f56dc0beb"
 ],
 "C5042": [
  "cl_mainline_coord_resume_20261226/takeover/P06_P09_ORIGIN_29K.md",
  "1c499e9671f60f26cbda58f5e810cf26cc6a15fb1a7e8a86b7d69baaf863976d"
 ],
 "C5180": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_29K.md",
  "a6ba224f5f0dd807575491ef3ccd460403685819484554732d3ad5e3c6cefe36"
 ],
 "C5181": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_29K.txt",
  "6c04330c17abdaee76163fff447708c8bf21e1b917027b4d78fdc9af492a5df4"
 ],
 "C5182": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/P06_BASE_29K.sh",
  "e39495d184dab9764d5fab7cf427ca0f93f65e50f0bb2b23f9293abfdea5bde7"
 ],
 "C5190": [
  "cl_mainline_coord_resume_20261226/takeover/P06_BASE_ONLY_29L.md",
  "2a41a2f2b1f427f337f31f89a967f1f150db1231f8becac0f655c2f244b78a3b"
 ],
 "C5210": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/meta.json",
  "f45b55e65d32594e44f7287496abf4f28766d11cd21f0666c0e7ee6c7421c9c3"
 ],
 "C5211": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stdout.txt",
  "2c2d8c1ab6b0e74c34ee4438e68b94c0cddaed38b940a637250a6473cdc22374"
 ],
 "C5212": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "C5213": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12803_10.4.42.241/request.txt",
  "89f15aca57804139a6f114eee91e7082db0f41f934c5db5268680bf5a7622d3c"
 ],
 "C5214": [
  "cl_mainline_coord_resume_20261226/takeover/recv_base_29l.py",
  "711d5597c2cd590c5380ed3ed273fcc35c6065122d3aae38950661101ca80c5d"
 ],
 "C5215": [
  "cl_mainline_coord_resume_20261226/takeover/records/recv_base_29l.txt",
  "f12cb4375412acf34b0a593905b72d9e241319eac7f3a39956ebda8dcb9d097e"
 ],
 "C6804": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/HANDOFF_P06_BASE_29L.md",
  "3a830f8a6880359975ff0459ae07ddf901bf71e1498945c596bd710ddb75b384"
 ],
 "C6805": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29k/CLAIMS_HANDOFF_P06_BASE_29L.txt",
  "d2ec1c4190dfa1713c38c29a5dd2aaa9bc5e86a64ed2f3a80c47c8771bbb6bb0"
 ],
 "C3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C4607": [
  "cl1332_mtr_nuplan_118/primary_29a/collect_29f/runtime06.py",
  "82a2600cdd9e562fb755a11b36c5f234e5835507311df95969ea694b270d5996"
 ],
 "C4617": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/HANDOFF_P06_OUTER_29I.md",
  "6c3be62c02e6a6b35e78032cf9af048dd11079d8763afe725b6e976fee9fc51d"
 ],
 "C4618": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/CLAIMS_HANDOFF_P06_OUTER_29I.txt",
  "114c8cb451922e7f8fb175e112209660efefbc08ece255d0964eb4c43d50cc20"
 ],
 "C5809": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/outer_29i/records/check_outer.txt",
  "b198c8d884d393b9ca129751170b1bef6b62b661e9f26a0e4b32dfd9c495b241"
 ],
 "C5040": [
  "cl1332_mtr_nuplan_118/exec/site241/remote/d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "C5043": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C5045": [
  "cl1332_mtr_nuplan_118/exec/WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"
 ],
 "C5060": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ],
 "C5313": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_c.txt",
  "0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a"
 ],
 "C4460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md",
  "a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135"
 ],
 "C4461": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt",
  "591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6"
 ],
 "C4506": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md",
  "3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409"
 ],
 "C5715": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt",
  "8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f"
 ],
 "C5510": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_make.txt",
  "207d3a86c16f9ec96f96a9c9c5662bb26c5c17662d1d03c4ba0033333f7f85fd"
 ],
 "C5517": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/check_measure.txt",
  "e509b65e70b5e27bdc83a2410ac8a4c8ab75b1f3ad9c01ede011ec26972e2150"
 ],
 "C4430": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_DIRS_29I.sh",
  "fe96a568145f42de62d375cc8821bb076d4662aaf401d63110372b98457e71f7"
 ],
 "C6813": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/P06_DEPLOY_DELTA_29L.sh",
  "a968c7455a009c613512c632aace4b6ce026004f9cf14c7c9013b7dd7be84660"
 ],
 "C6814": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/read_delta29l.py",
  "f6947a1b0b27db2325f021f545de3f0c20785fa780482757d7c0b6a57c5dde2f"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/accept_next29l.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import ast, copy, stat, types
    me()
    for k,n,h in [('C6820','PLAN_ORIGIN_29L.md',sys.argv[2]),
                  ('C6821','CLAIMS_PLAN_ORIGIN_29L.txt',sys.argv[3])]:
        pins[k]=[str((W/n).relative_to(T)),h]
    pair('C6820','C6821')
    order=pair('C6800','C6801')
    for d,c in [('C5180','C5181'),('C6804','C6805'),('C4460','C4461'),
                ('C4506','C5715'),('C4617','C4618')]:
        pair(d,c)
    # Only the common and 118 rows from this dispatch. No expansion of nested references.
    ids='C13 C27 C1800 C4038 C4063 C4622 C5042 C5180 C5182 C5190 C5210 C5211 C5212 C5213 C5214 C5215'.split()
    for key in ids:
        path,want=pins[key]
        entry=[s for s in order if s.startswith(key+' | sha | ')]
        eq('ordered '+key,[s.replace(chr(92),'/') for s in entry],
           [key+' | sha | T5/'+path+' | '+want])
    source={k:raw(k) for k in pins if k not in ('C6820','C6821')}
    def text(k):return source[k].decode('utf-8-sig')
    def line(k,n):return text(k).splitlines()[n-1]
    def literal(code,name):
        a,=[n for n in ast.parse(code).body if isinstance(n,ast.Assign)
            and getattr(n.targets[0],'id',None)==name]
        return ast.literal_eval(a.value)
    def old_command(k):
        return text(k).split(" -c '\n",1)[1].rsplit("\n'",1)[0]
    def here(k,tag):
        head,tail=text(k).split("<<'"+tag+"'\n")
        eq('single LF document '+k,('\r' not in text(k),tail.splitlines().count(tag),tail.endswith('\n'+tag+'\n')),(True,1,True))
        return head.rstrip().splitlines(),tail[:-(len(tag)+1)]
    def note(k,n,needle):
        eq('receipt '+k+' line '+str(n),needle in line(k,n),True)
    eq('assigned hashes',len(ids),16)
    basis=json.loads(source['C4063'])
    env=json.loads(source['C3206'])
    spec=env['spec_template']
    rt=text('C4607')
    inner=literal(rt,'INNER')
    outer=literal(rt,'OUTER')
    eq('reference status',(basis['state'],basis['authority'],basis['dispatch'],basis['send']),
       ('PC_REFERENCE_ONLY_NOT_ISSUED',None,None,None))
    eq('template locked',[basis['source_template'],literal(rt,'FIRST_SHA')],[pins['C3206'][1]]*2)
    eq('scope',[env['step'],spec['step'],basis['step'],spec['mode'],spec['seed']],
       ['01_s06_f3']*3+['f3',20261006])
    eq('inner and outer counts',(len(set(inner)),len(set(outer))),(15,4))
    eq('registered',set(inner)==set(basis['inner']),True)
    eq('pending modules',basis['unresolved_external'],list(outer)+['numpy','h5py'])
    nr=old_command('C5060')
    eq('same bundle',[literal(nr,'bundle'),literal(rt,'BUNDLE'),spec['bundle']],[basis['bundle']]*3)
    eq('same control',literal(nr,'paths')['control'],spec['control'])
    note('C5043',88,pins['C5040'][1])
    note('C5313',19,"(12771, '10.4.42.241', True, 0)")
    note('C5313',24,pins['C5060'][1])
    note('C5313',51,"'matched': 25, 'state': 'ALL_LISTED_MATCH'")
    listed=literal(nr,'expected')
    # No decoding or execution of the bundled payload. Only the original 25 checksum lines.
    table=[]
    for i,row in enumerate(source['C5040'].splitlines()[1695:1720],1696):
        digest,rel=row.decode('ascii').split('  bundle_s06/candidate_01/')
        table.append((rel,digest))
    eq('D03 range vs 12771 literal order',(len(table),len(dict(table)),tuple(table)==listed),(25,25,True))
    eq('manifest identity',dict(table)['candidate_manifest.json'],spec['manifest'])
    log('BEGIN 15 REGISTERED SOFTWARE JOINS')
    expected_inner={}
    for j,name in enumerate(inner):
        rel='wfledger/__init__.py' if name=='wfledger' else name.replace('.','/')+'.py'
        index=[k for k,v in table].index(rel)
        pos=1696+index
        path=basis['bundle']+'/'+rel
        value=spec['members'][rel]
        eq(name+' absolute position '+path,[basis['inner'][name][v] for v in ('path','real')],[path,path])
        eq(name+' D03:'+str(pos)+' #12771 table index '+str(index+1)+' vs original 06 template',
           [table[index][1],listed[index][1],basis['inner'][name]['sha256']],[value]*3)
        eq('prior inclusion '+name,line('C5313',57+j),'independent named inner '+name+' observed True expected True')
        if j<2:note('C5045',73+j,value)
        expected_inner[name]=[path,value]
    log('END 15 REGISTERED SOFTWARE JOINS, #12771 ties the historical bytes to the list only')
    note('C5313',49,'measured control MISSING depth 4')
    roles=literal(old_command('C4430'),'plan')
    _,prefix,parts,anchor=next(x for x in roles if x[0]=='control')
    eq('created control','/'+'/'.join(prefix+parts),spec['control'])
    note('C5510',37,'12773 observed clock')
    note('C5510',40,"'CREATED', 'final', 'control', 2, 5")
    note('C5510',46,'control1 new identity observed True')
    note('C5510',48,'control2 new identity observed True')
    note('C5517',56,'control volume from first response observed True')
    log('CONTROL #12771 before creation, #12773 created, #12774 historical volume only. No simultaneous full snapshot inferred.')
    _,base=here('C5182','P06_BASE_PY')
    locks=literal(base,'LOCK')
    observed=json.loads(source['C5211'])
    note('C5215',25,'INSTALL_CANDIDATE_ONLY')
    note('C5215',75,'Narrow install only, no approval')
    eq('A host, kind, step and seed',[observed['host'],observed['kind'],observed['scope']['step'],observed['scope']['seed']],
       [locks['host'],'INSTALL_CANDIDATE_ONLY',spec['step'],spec['seed']])
    eq('A vs dispatch observations only',observed['versions'],{'python':'3.10.22','numpy':'2.2.6','h5py':'3.16.0'})
    eq('old path and 29H',locks['python'],basis['python_path'])
    for key,row,lock in [('python',observed['python'],'exe'),('numpy',observed['modules']['numpy'],'numpy'),
                         ('native',observed['installation']['native'],'native')]:
        eq('PRIOR LOCK '+key,row['sha256'],locks[lock])
    note('C5809',27,"(12775, '10.4.42.241', 0)")
    for j,name in enumerate(outer):
        parts=line('C5809',38+2*j).split()
        eq('previous name',parts[:2],['static',name])
        eq('static prior vs drift lock '+name,[parts[2],int(parts[3]),parts[4]],locks['external'][name])
        row=observed['modules'][name]
        eq('CONTINUITY ONLY #12803 vs #12775 '+name,[row['path'],row['real'],row['sha256']],
           [parts[2],parts[2],parts[4]])
    for name in ['h5py','header','h5py.METADATA','h5py.RECORD','numpy.METADATA','numpy.RECORD']:
        row=(observed['modules'] if name=='h5py' else observed['installation'])[name]
        log('CANDIDATE ONLY',name,'observed',row['sha256'],'expected independent issuer reference not supplied here')
    log('PROVENANCE only 3 historical byte locks, 4 drift comparisons, 6 observations. No origin approval.')
    head,code=here('C6813','P06_DELTA_PY')
    eq('wire shell',head,text('C5182').splitlines()[:3]+['exec '+basis['python_path']+' -IBS -X utf8 -'])
    patterns={n.targets[0].id:re.compile(ast.literal_eval(n.value.args[0]))
              for n in ast.parse(source['C3895']).body if isinstance(n,ast.Assign) and
              getattr(n.targets[0],'id',None) in ('DENY','RM')}
    eq('wrapper text policy',sorted(patterns),['DENY','RM'])
    eq('candidate forbidden text',[k for k,r in patterns.items() if r.search(text('C6813'))],[])
    eq('candidate imports',[a.name for n in ast.walk(ast.parse(code)) if isinstance(n,ast.Import) for a in n.names],
       ['hashlib','json','os','stat','sys'])
    eq('no imports from third parties',[n.module for n in ast.walk(ast.parse(code)) if isinstance(n,ast.ImportFrom)],[])
    eq('candidate anchor',literal(code,'ANCHOR'),anchor)
    eq('candidate host',literal(code,'HOST'),locks['host'])
    eq('candidate control',literal(code,'CONTROL'),spec['control'])
    eq('all 15 original paths and versions',literal(code,'INNER')==expected_inner,True)
    eo={n:locks['external'][n][0] for n in outer}
    eq('4 paths, no expected deployment hashes',literal(code,'OUTER'),eo)
    eq('no embedded outer prior hash',any(locks['external'][k][2] in code for k in outer),False)
    eq('19 names distinct',len(set([v[0] for v in expected_inner.values()]+list(eo.values()))),19)
    # All filesystem actions below against a hand-built in-memory tree.
    def module(name,src):
        obj=types.ModuleType(name)
        exec(compile(src,name,'exec'),vars(obj))
        return obj
    q=module('pc_candidate',code)
    r=module('pc_readback',source['C6814'])
    q.CONTROL='/unit/stage/gate/f3'
    q.HOST='synthetic'
    q.ANCHOR=(44,101)
    inside={key:'/unit/inner/'+str(i)+'.py' for i,key in enumerate(inner)}
    outside={key:'/unit/outer/'+str(i)+'.py' for i,key in enumerate(outer)}
    content={name:('example-'+str(i)).encode('ascii') for i,name in enumerate(inner+outer)}
    q.INNER={n:[p,sha(content[n])] for n,p in inside.items()}
    q.OUTER=outside.copy()
    allnames={**inside,**outside}
    data={p:content[n] for n,p in allnames.items()}
    reference={'expected_host':'synthetic','control_path':'/unit/stage/gate/f3','anchor':(44,101),
               'historical_ids':[[44,102],[44,103]],
               'inner':{k:dict(path=p,real=p,sha256=sha(content[k])) for k,p in inside.items()},
               'outer_paths':outside,'prior_outer':{k:[p,len(content[k]),sha(content[k])] for k,p in outside.items()}}
    want={'kind':'DEPLOYMENT_OBSERVATION_ONLY','host':'synthetic','step':'01_s06_f3','seed':20261006,
          'control':'/unit/stage/gate/f3','control_ids':[[44,102],[44,103]],
          'files':{k:dict(path=p,real=p,size=len(content[k]),sha256=sha(content[k])) for k,p in allnames.items()}}
    def serial(x):return (json.dumps(x,separators=(',',':'),sort_keys=True)+'\n').encode('ascii')
    class Tree:
        O_RDONLY=0
        O_NOFOLLOW=1
        O_DIRECTORY=2
        O_CLOEXEC=4
        O_PATH=8
        O_NONBLOCK=16
        def __init__(self,fault='ok'):
            self.fault=fault
            self.fds={}
            self.nodes={}
            self.next=100
            self.readers=[]
            self.data=data.copy()
            def add(p,ino,mode,size):
                self.nodes[p]=types.SimpleNamespace(st_dev=44,st_ino=ino,st_mode=mode,st_uid=12,
                                     st_size=size,st_mtime_ns=1,st_ctime_ns=1)
            for p,ino in [('/',1),('/unit',2),('/unit/stage',101),('/unit/stage/gate',102),
                          ('/unit/stage/gate/f3',103),('/unit/inner',3),('/unit/outer',4)]:
                add(p,ino,stat.S_IFDIR|0o700,0)
            for i,(p,v) in enumerate(data.items()):
                add(p,201+i,stat.S_IFREG|0o600,len(v))
            if fault=='anchor':self.nodes['/unit/stage'].st_ino=100
            if fault=='private':self.nodes[q.CONTROL].st_mode=stat.S_IFDIR|0o755
            if fault=='owner':self.nodes[q.CONTROL].st_uid=11
            if fault=='alias':self.nodes[q.CONTROL].st_ino=102
            if fault=='volume':self.nodes[q.CONTROL].st_dev=55
            if fault=='file_alias':self.nodes['/unit/outer/0.py'].st_ino=201
            if fault=='link':self.nodes['/unit/inner/0.py'].st_mode=stat.S_IFLNK|0o777
            if fault=='parent_link':self.nodes['/unit/outer'].st_mode=stat.S_IFLNK|0o777
            if fault=='inner':self.data['/unit/inner/0.py']=b'Example-0'
            if fault=='outer':self.data['/unit/outer/0.py']=b'Example-15'
            if fault=='short':self.data['/unit/inner/0.py']=b'example-'
            if fault=='long':self.data['/unit/inner/0.py']=b'example-01'
            if fault.startswith('missing:'):self.nodes.pop(fault[8:])
        def uname(self):
            return types.SimpleNamespace(nodename='wrong' if self.fault=='host' else 'synthetic')
        def geteuid(self):return 12
        def path(self,name,fd):
            return name if fd is None else self.fds[fd][0].rstrip('/')+'/'+name
        def stat(self,name,*,dir_fd,follow_symlinks):
            if follow_symlinks:raise AssertionError('symlink flag')
            path=self.path(name,dir_fd)
            if path not in self.nodes:raise FileNotFoundError
            s=copy.copy(self.nodes[path])
            if self.fault=='path_change' and self.readers and path==q.CONTROL:s.st_ino=999
            return s
        def fstat(self,fd):
            p=self.fds[fd][0]
            s=copy.copy(self.nodes[p])
            if self.fault=='fd_change' and self.readers and p=='/unit/inner/0.py':s.st_mtime_ns=3
            if self.fault=='open' and p=='/unit/inner/0.py':s.st_ctime_ns=3
            return s
        def open(self,name,flags,dir_fd=None):
            p=self.path(name,dir_fd)
            if p not in self.nodes:raise FileNotFoundError
            if flags!=(21 if p in self.data else 15):raise AssertionError('flags')
            self.next+=1
            self.fds[self.next]=[p,0]
            return self.next
        def read(self,fd,size):
            p,start=self.fds[fd]
            if not start:self.readers.append(p)
            b=self.data[p][start:start+min(size,4)]
            self.fds[fd][1]+=len(b)
            return b
        def close(self,fd):
            p=self.fds.pop(fd)[0]
            if self.fault=='close' and p==q.CONTROL:raise OSError
    passed=[]
    def case(label,got,wanted):
        eq('CASE '+label,got,wanted)
        passed.append(label)
    def collect(fault):
        fs=Tree(fault)
        rc,row=q.outcome(fs)
        eq('all descriptors closed '+fault,len(fs.fds),0)
        return rc,row,fs
    rc,frame,fs=collect('ok')
    case('positive.full',(rc,frame==want,sorted(fs.readers)==sorted(data)),(0,True,True))
    def refusal(fault,reason):
        rc,row,fs=collect(fault)
        case('reject.'+fault,(rc,row),(5,{'kind':'HOLD','reason':reason}))
    for fault,reason in [('host','host'),('anchor','anchor'),('private','private'),('owner','private'),
            ('alias','control_alias'),('volume','control_alias'),('file_alias','source_alias'),
            ('link','not_regular'),('parent_link','not_directory'),('inner','inner_digest'),
            ('short','short'),('long','long'),('open','open_change'),('fd_change','fd_change'),
            ('path_change','path_change'),('close','close')]:
        refusal(fault,reason)
    for path in [q.CONTROL,*data]:
        refusal('missing:'+path,'unverified')
    rc2,changed,_=collect('outer')
    case('positive.unpinned_outer',(rc2,changed['kind'],changed['files'][outer[0]]['sha256']),
         (0,'DEPLOYMENT_OBSERVATION_ONLY',sha(b'Example-15')))
    def receive(b,err=b'',ret=0,**override):
        try:return r.receive(b,err,ret,**{**reference,**override})
        except ValueError as exc:return str(exc)
    good=serial(want)
    expect=dict(kind='STATIC_OBSERVATION_ONLY',stdout_sha256=sha(good),control='MATCHED_CREATION',
                inner='LISTED_MATCH',outer='CONTINUITY_ONLY')
    case('positive.registered',receive(serial(frame)),expect)
    case('positive.unbound_control',receive(good,historical_ids=None),dict(expect,control='IDENTITY_PENDING'))
    case('reject.outer_drift',receive(serial(changed)),'outer_change')
    case('reject.missing_LF',receive(good[:-1]),'frame')
    case('reject.error_stream',receive(good,b'x'),'exit_or_stderr')
    case('reject.status',receive(good,ret=1),'exit_or_stderr')
    case('reject.bool_exit',receive(good,ret=False),'exit_or_stderr')
    def change(key,path,value,reason):
        x=copy.deepcopy(want)
        z=x
        for part in path[:-1]:z=z[part]
        z[path[-1]]=value
        case('reject.'+key,receive(serial(x)),reason)
    change('foreign_step',['step'],'03_s07_f3','scope')
    change('foreign_seed',['seed'],20261007,'scope')
    change('unexpected_grant',['approved'],True,'shape')
    change('foreign_host',['host'],'elsewhere','origin')
    change('foreign_control',['control'],'/other','origin')
    change('control_id',['control_ids',1,1],333,'control_change')
    change('control_alias',['control_ids',1,1],102,'control_alias')
    change('wrong_type',['control_ids',0,1],True,'control_shape')
    change('source_real',['files',inner[0],'real'],'/other','position')
    change('source_digest',['files',inner[0],'sha256'],'a'*64,'inner')
    change('source_length',['files',outer[0],'size'],0,'outer_change')
    change('version_type',['files',outer[0],'size'],False,'version')
    x=copy.deepcopy(want)
    x['files'].pop(outer[-1])
    case('reject.partial_frame',receive(serial(x)),'coverage')
    eq('new synthetic cases (unique)',(len(passed),len(set(passed))),(58,58))
    eq('no target import',sorted(set(sys.modules)&set(inner+outer+('numpy','h5py'))),[])
    for key in ['C6813','C6814','C6820','C6821']:raw(key)
    me()
    log('RESULT: PASS')
print('P06 29L local joins and synthetic readback only.')
