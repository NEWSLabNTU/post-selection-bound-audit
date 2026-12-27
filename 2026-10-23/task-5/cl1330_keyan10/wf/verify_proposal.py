"""Independent offline check. No extraction, enablement, data, signature or host access."""
import ast,csv,hashlib,io,json,zipfile
from pathlib import Path
T=Path(__file__).resolve().parents[2]
WF=T/'wayformer_posttraining_ports/policy31/cl1206_7b'
R=WF/'cl1330/cuda_review'
B=WF/'pdiff_cuda_20261219/setB'
P=R/'WF241_B_REVIEW.zip'
H=lambda b:hashlib.sha256(b).hexdigest()
C=lambda obj:(json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode('ascii')
def check(s):
    if not s:raise ValueError('proposal conflict')
def literal(raw,k):
    return ast.literal_eval(next(n.value for n in ast.parse(raw).body if isinstance(n,ast.Assign) and n.targets[0].id==k))
def verify():
    check(H(P.read_bytes())=='c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a')
    with zipfile.ZipFile(P) as z:
        members=z.namelist()
        check(len(members)==len(set(members))==63)
        idx=z.read('INDEX.sha256')
        check(idx==b''.join((H(z.read(n))+'  '+n+'\n').encode() for n in sorted(set(members)-{'INDEX.sha256'})))
        for name in members:
            if name.startswith('review/'):check(z.read(name)==(R/name[7:]).read_bytes())
        def get(k):return z.read('draft/'+k+'.review')
        for name,path in [('desktop.py',T/'cl1307_keyan10/nuplan/desktop.py'),('RECHECK.tsv',T/'cl1307_keyan10/nuplan/RECHECK.tsv'),('outer.py',T/'cl1306_keyan10/nuplan/outer.py'),('plan.md',WF/'fit241/plan.md')]:
            check(get(name)==path.read_bytes())
        for name in ['caller241.py','verify_binding.py','launch241.py']:
            check(get(name)==(B/name).read_bytes())
        print('archive, inputs, controller, verifier, launcher match',H(P.read_bytes()))
        sheet=z.read('review/REVIEW.tsv')
        check(H(sheet)=='3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0')
        rows=list(csv.DictReader(io.StringIO(sheet.decode()),delimiter='\t'))
        check([r['seed'] for r in rows]==['20261006','20261007','20261008'])
        projected=json.loads(z.read('review/PROJECTION.review.json'))
        sign=projected['projected_table']
        hist=json.loads((WF/'fit241/sign.json').read_bytes())
        check(sign['python']==hist['python'] and sign['packages']==hist['packages'] and len(sign['packages'])==166)
        check(sign['launcher']==H(get('launch241.py')) and H(C(sign))==projected['sign_sha256'])
        root='/home/thsxw/cl788/wf1302b'
        plan=H(get('plan.md'))
        check(plan=='405f50ad76e8516c7698a1e8c42f4221807cf4481e0422e272f9b4ee0f99a69e')
        rb=get('code/cl449/realbind.py')
        check(rb==(B/'cl449/realbind.py').read_bytes())
        rbname='cl449/realbind.py'
        for i,r in enumerate(rows):
            k=r['seed']
            check(r['attempt']=='wf'+k+'_a01' and r['prior']==(','.join(q['seed'] for q in rows[:i]) or 'none'))
            draft=get(k+'.unlock.DRAFT')
            check(H(draft)==hist['systems'][k]['draft']==sign['systems'][k]['draft'])
            u=json.loads(draft)
            check(u['draft'] is True and u['purpose']=='scoring' and u['seed']==int(k) and u['registration_sha256']==plan)
            u.update(draft=False,phrase='DEV-UNBLIND:scoring:'+plan,registration_path=root+'/plan.md')
            check(H(C(u))==r['unlock_sha256'])
            rb=rb.replace(b"'UNBOUND'",repr(r['unlock_sha256']).encode(),1)
        check(b"'UNBOUND'" not in rb and H(rb)==projected['realbind_sha256'])
        refs=list(csv.DictReader(io.StringIO(get('RECHECK.tsv').decode('utf-8-sig')),delimiter='\t'))
        code={q['member']:H(get('code/'+q['member'])) for q in refs}
        check(len(refs)==len(code)==43 and tuple(code)==literal(get('code/cl449/codefiles.py'),'CODE_FILES'))
        check(all(code[q['member']]==q['candidate_sha'] for q in refs if q['member']!=rbname))
        check(sign['shell']==code['launch/blindfit_launch.sh'])
        code[rbname]=H(rb)
        manifest=''.join(v+'  '+n+'\n' for n,v in code.items()).encode()
        check(manifest==z.read('review/CODE43.projected.sha256') and H(manifest)==projected['manifest_sha256'])
        for r in rows:
            k=r['seed']
            b=get(k+'.binding')
            check(b==(B/(k+'.json')).read_bytes())
            obj=json.loads(b)
            check(obj['runtime']==literal(get('caller241.py'),'RUNTIME') and obj['runtime']['device']=='cuda:0')
            check(obj['inputs']['split']=='dev' and obj['system']==int(k) and obj['labels']['unlock_sha256']=='UNBOUND')
            obj['labels']['unlock_sha256']=r['unlock_sha256']
            obj['code'][rbname]=H(rb)
            check(obj['code']==code and H(C(obj))==r['binding_sha256'])
            check(literal(rb,'EXPECTED')[int(k)]=={t:v for t,v in obj.items() if t!='code'})
            check(sum(v[2] for v in obj['expected_fold_counts'])==2915 and len(obj['expected_fold_counts'])==5)
            release={'schema':'cl449-release-v1','system':int(k),'binding_sha256':H(C(obj)),'code_manifest_sha256':H(manifest),'phrase':'RELEASE-CL449-BLIND-FIT:'+k+':'+H(C(obj))}
            check(H(C(release))==r['release_sha256'] and H(manifest)==r['manifest_sha256'] and H(C(sign))==r['sign_sha256'])
            check(sign['systems'][k]==dict(draft=hist['systems'][k]['draft'],binding=H(C(obj)),unlock=r['unlock_sha256'],plan=plan,release=H(C(release)),manifest=H(manifest)))
            print(k,'dev only',len(code),'5 folds 2915 windows, proposed binding',H(C(obj)))
        print('table',H(sheet),'manifest',H(manifest),'sign proposal',H(C(sign)))
        print('Proposal verified. No owner, approval, issuance, deployment or attempt.')
if __name__=='__main__':verify()
