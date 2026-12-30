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

def assemble():
    get=tree()
    rec,ph,b,cur,site=[get(k) for k in ('receipts','physical','bound','cursor','site_calls')]
    deep=source(1)
    sw=source(8)
    home=path(b,'HOME')
    meta=path(b,'META')
    f=raw(deep,'WF_F')
    roots=raw(deep,'WF_LEDGERS')
    app=literal(rec,'APP')
    check('app formula',['RUN','.entry'],[app.left.right.id,app.right.value])
    root=app.left.left.value+raw(rec,'RUN')+app.right.value
    check('exact same configuration',True,root+'/F.json'==f and f==home+'/'+raw(rec,'RUN')+'.entry/F.json')
    pins=dict(F=raw(rec,'F_PIN'),cache=raw(ph,'CI'),stage=raw(cur,'STAGE'),excluded=raw(cur,'EXCLUDED'))
    check('same three inputs',True,pins['F']==raw(deep,'WF_F_PIN') and
          all(pins[s]==raw(site,s.upper()) for s in ('stage','excluded')))
    check('same software anchor',True,raw(sw,'CODE_LOCK')==sha(json.dumps([pins['F'],pins['cache'],roots],
          sort_keys=True,separators=(',',':')).encode()))
    check('seed order',list(raw(sw,'SEEDS')),sorted(roots))
    fixed=dict(stage=meta+'/stage0/windows.jsonl',excluded=meta+'/EXCLUDED_INPUT_WINDOWS.jsonl',
               F=f,cache=path(ph,'CACHE')+'/INDEX.json')
    for s in raw(sw,'SEEDS'):
        for part in ('HEADER','INDEX'):
            fixed[s[-2:]+'_'+part]=roots[s]+'/'+part+'.json'
    check('ten distinct metadata locators',10,len(set(fixed.values())))
    checks={Path(PINS[i][0]).stem:sha(source(i).encode()) for i in (3,4,5,7)}
    route=dict(app=root,manifest_pin=raw(rec,'MH'),config_pin=pins['F'],code=checks,fixed=fixed)
    previous=(D/'preflight_241.sh').read_bytes()
    check('prior prerequisite script','5ecd02e156d8ea3c55da5e15c7ea1365c550c3c97e5ab4dc35bb79178cf65a09',sha(previous))
    check('identical prerequisite route',True,previous.split(b'ROUTE=',1)[1].splitlines()[0]==json.dumps(
          route,sort_keys=True,separators=(',',':')).encode())
    adapter=get('adapter')
    for name in ('adapter','cursor','physical'):
        src={'adapter':adapter,'cursor':cur,'physical':ph}[name]
        show(name,src,lambda i,x:('roster_pin' in x or 'r.lexical' in x or 'r.source,' in x or
            'anchor_us' in x or 'code_sha256' in x or 'EXCLUDED=' in x or 'BUILD=' in x))
    same=get('same_pass')
    show('same_pass',same,lambda i,x:14<=i<=34)
    route.update(pins=pins,roots=roots,build=raw(cur,'BUILD'))
    code=('# Generated constants from the original program only. In-domain use only.\n'
          +'ROUTE='+repr(route)+'\n').encode('utf8')
    with (D/'origins_i.py').open('xb') as f:
        f.write(code)
    check('route readback',sha(code),sha((D/'origins_i.py').read_bytes()))
    print('RESULT: PASS',file=o)
with (D/'records/origins.txt').open('x',encoding='utf8',newline='\n') as o:assemble()
