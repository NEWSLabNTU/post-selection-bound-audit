"""Line locations from the approved software only. No import/exec of production code."""
import ast,base64,hashlib,io,json,re,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[1]
P={"6":["cl1329_keyan11/deep_1225/deep_02.py","72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"],"11":["cl1329_keyan11/b2_1226/b2_item4b_01.py","b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"],"17":["cl1328_keyan10/wf/cpu28/inactive28.sh","7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2"],"18":["cl1328_wf_origin/grant28.py","78860cbb12665c2dd04b5a98c8534b1432338d62aa5200083d927d10b957b9cb"],"20":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py","8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"],"21":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],"22":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],"23":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p5x/build_candidates_wf.py","d97014797459471ad88ed13f330d043dfe0838f5b864cc14a2f42036cbde5bf0"],"26":["cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/adapter.py","21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"],"27":["cl1329_keyan11/deep_1225/sec4/deep_sec4_01.py","e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,want,got):
    print(k,'expected',want,'observed',got,'MATCH' if got==want else 'HOLD',file=o,flush=True)
    if got!=want:raise SystemExit(2)
def show(k,b,pat):
    for n,line in enumerate(b.decode('utf8').splitlines(),1):
        if len(line)>285 or not re.search(pat,line,re.I):continue
        if re.search('/home/|/mnt/|credential|password|secret|token|PRIVATE KEY|[a-z0-9+/]{95}',line,re.I):continue
        print(k,n,re.sub(r'[a-fA-F0-9-]{20,}','<pin>',line),file=o)
def run():
    data={}
    for k,(p,h) in P.items():
        data[k]=(T/p).read_bytes()
        check('C'+k+' source',h,sha(data[k]))
    check('S4 binding in b2',True,sha(data['27']).encode() in data['11'])
    check('WF reader binding in b2',True,sha(data['6']).encode() in data['11'])
    outer=base64.b64decode(data['17'].split(b"<<'STAGE24'")[1].splitlines()[1],validate=True)
    with zipfile.ZipFile(io.BytesIO(outer)) as z:
        code=json.loads(z.read('wf24/WF21.json'))['code']
        tree=z.read('wf24/WF21_tree.zip')
    check('software mapping',81,len(code))
    focus=('features.py','same_pass.py','physical.py','receipts.py','independent.py','bound.py','native.py','operator_main.py','site_calls.py','inputs.py','cl243_core.py','cl244_core.py','cl298_core.py','cl259_core.py','facts.py','sources.py','history.py','order.py','config.py','adapter.py','ledger.py','storage.py')
    with zipfile.ZipFile(io.BytesIO(tree)) as z:
        for k in sorted(code):
            if not k.endswith('.py'):continue
            print('program',k,file=o)
            if k.split('/')[-1] not in focus:continue
            b=z.read(k)
            check(k+' code map',True,sha(b)==code[k])
            for n in ['20','21','22','26']:
                if k.split('/')[-1]==P[n][0].split('/')[-1]:
                    print('comparison of software only C'+n,sha(b)==P[n][1],file=o)
            if k.endswith(('/features.py','/physical.py','/same_pass.py','/receipts.py')):
                show(k,b,r'.')
            else:
                show(k,b,r'fold|predict|feature|speed|history|roster|source_ids|action_cache|cache_ids|menu\(|\bF\b|F_PIN|F_bytes|ledger|index_sha|(?:obj_trajs|input_sha|v0|accepted|anchor|cache_sha|full_actions|recording_id)')
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/source29h.txt').open('x',encoding='utf8',newline='\n') as o:run()
