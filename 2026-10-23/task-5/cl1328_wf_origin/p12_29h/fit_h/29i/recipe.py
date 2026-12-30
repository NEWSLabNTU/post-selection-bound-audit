from pathlib import Path
import ast,hashlib,base64,json,io,zipfile,re
D=Path(__file__).resolve().parent
T=D.parents[3]
PINS=[
 [
  "cl1328_keyan10/wf/cpu28/inactive28.sh",
  "7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"
 ],
 [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 [
  "cl1328_wf_origin/grant28.py",
  "78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py",
  "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/storage.py",
  "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p5x/build_candidates_wf.py",
  "d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0"
 ],
 [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/adapter.py",
  "21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"
 ],
 [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ]
]
def sha(b):
    return hashlib.sha256(b).hexdigest()
def check(key,want,got):
    print(key,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def source(i):
    p,h=PINS[i]
    b=(T/p).read_bytes()
    check('software '+str(i),h,sha(b))
    return b.decode('utf8')
def tree():
    cold=source(0)
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(cold.split("<<'STAGE24'")[1].splitlines()[1],validate=True))) as z:
        code=json.loads(z.read('wf24/WF21.json'))['code']
        data=z.read('wf24/WF21_tree.zip')
    check('software members',81,len(code))
    def retrieve(k):
        f='wf16/'+k+'.py'
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            b=z.read(f)
        check(f,True,sha(b)==code[f])
        return b.decode()
    return retrieve
def show(name,src,pred):
    for i,s in enumerate(src.splitlines(),1):
        if not pred(i,s) or not s.strip():continue
        s=re.sub(r'/(?:home|mnt|data|tmp|media|opt|srv|work|root|vol)[^\"\'\s]*','/<loc>',s)
        s=re.sub(r'[a-fA-F0-9]{20,}','<pin>',s)
        if len(s)<260:print(name,i,s,file=o)

def literal(src,name):
    for node in ast.parse(src).body:
        if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)==name:
            return node.value
    raise KeyError(name)
def raw(src,name):
    return ast.literal_eval(literal(src,name))
def path(src,name):
    node=literal(src,name)
    if isinstance(node,ast.Call) and node.func.id=='Path':
        return ast.literal_eval(node.args[0])
    return ast.literal_eval(node)
def recipe():
    get=tree()
    rec=get('receipts')
    ph=get('physical')
    b=get('bound')
    cur=get('cursor')
    site=get('site_calls')
    deep=source(1)
    w=source(8)
    show('bound',b,lambda i,s:i>65 and re.search(r'\bAPP\b|FILES|F.json|manifest|receipt|ledger',s))
    show('receipts',rec,lambda i,s: 'APP=' in s)
    show('deep',deep,lambda i,s:715<=i<=727)
    home=path(b,'HOME')
    meta=path(b,'META')
    app=literal(rec,'APP')
    show('APP',ast.dump(app),lambda i,s:True)
    origins=raw(deep,'WF_LEDGERS')
    f=raw(deep,'WF_F')
    fp=raw(deep,'WF_F_PIN')
    ci=raw(ph,'CI')
    cache=path(ph,'CACHE')
    check('F pin matched first read',True,fp==raw(rec,'F_PIN'))
    check('paired identity constants',True,all(raw(cur,j)==raw(site,j) for j in ('STAGE','EXCLUDED')))
    check('pre-existing pin vector',raw(w,'CODE_LOCK'),sha(json.dumps([fp,ci,origins],sort_keys=True,separators=(',',':')).encode()))
    print('path leaf is F.json',f.endswith('/F.json'),file=o)
    print('home constant agrees with login name',home.endswith('/thsxw'),file=o)
    print('depths', [s.count('/') for s in [meta,f,cache,*origins.values()]],file=o)
    print('first-read F is pinned app file', f==home+'/'+raw(rec,'RUN')+'.entry/F.json',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/recipe.txt').open('x',encoding='utf8',newline='\n') as o:recipe()
