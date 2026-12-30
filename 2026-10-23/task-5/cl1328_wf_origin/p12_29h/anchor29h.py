"""Pin the vector of software constants, without exposing the individual values."""
import ast,base64,hashlib,io,json,pathlib,re,zipfile
D=pathlib.Path(__file__).resolve().parent
sources=[["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],["cl1328_keyan10/wf/cpu28/inactive28.sh","7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"],["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py","8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"],["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/adapter.py","21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"]]
def digest(b): return hashlib.sha256(b).hexdigest()
def check(label,want,got):
    print(label,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def source(i):
    p,h=sources[i]
    b=(D.parents[1]/p).read_bytes()
    check('source '+str(i),h,digest(b))
    return b
def const(b,name):
    for x in ast.parse(b).body:
        if isinstance(x,ast.Assign) and getattr(x.targets[0],'id',None)==name:
            return ast.literal_eval(x.value)
def run():
    deep,cold=source(0),source(1)
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(cold.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True))) as z:
        code=json.loads(z.read('wf24/WF21.json'))['code']
        tree=z.read('wf24/WF21_tree.zip')
    with zipfile.ZipFile(io.BytesIO(tree)) as z:
        def src(k):
            p='wf16/'+k+'.py'
            b=z.read(p)
            check(k+' matches original tree',True,digest(b)==code[p])
            return b
        f=const(src('receipts'),'F_PIN')
        c=const(src('physical'),'CI')
        roots=const(deep,'WF_LEDGERS')
        check('first read vs nominated F',True,f==const(deep,'WF_F_PIN'))
        check('two software digests',True,all(isinstance(x,str) and re.fullmatch('[a-f0-9]{64}',x) for x in [f,c]))
        seeds=['20261006','20261007','20261008']
        check('full seeds',seeds,sorted(roots))
        check('three ledger roots',True,len(set(roots.values()))==3 and all(x.startswith('/') and x.endswith('/ledger') for x in roots.values()))
        for k in ('adapter','readers39/cache_build','readers39/cl244_core'):
            for n,line in enumerate(src(k).decode().splitlines(),1):
                if (k=='adapter' and n<=7 or k!='adapter' and re.search(r'^(.*\b(?:CUR|PAST|FRAMES_123|SCORE)\b.*?=|from .* import .*CUR)',line)) and len(line)<150 and not re.search('/home/|/mnt/|[0-9a-f]{24}',line):
                    print(k,n,line,file=o)
        for i in range(2,len(sources)):
            name=sources[i][0].split('/')[-1]
            b=source(i)
            print('prior compiled tree contains same source bytes',name,digest(b) in code.values(),file=o)
        print('composition check value for code only',digest(json.dumps([f,c,roots],sort_keys=True,separators=(',',':')).encode()),file=o)
        print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/anchor.txt').open('x',encoding='utf8',newline='\n') as o:run()
