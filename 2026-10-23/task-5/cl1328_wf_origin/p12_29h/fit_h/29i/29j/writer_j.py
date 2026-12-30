"""Only ordinary code, not a generated config, ledger, package payload or history."""
import ast,hashlib,io,json,re,zipfile
from pathlib import Path
D=Path(__file__).resolve().parent
T=D.parents[4]
FILES={
 "16": [
  "cl1328_wf_origin/p12_29h/wire29h.py",
  "b382422f40fe5c7412f467861f8bad19a5566bc87201fc6acc067c0a6fa8853d"
 ],
 "26": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/ledger.py",
  "8431f58f99064b6e1d3dca65127cad87a85e7b612b36478864d5d481aee85c7a"
 ],
 "32": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/wfledger/adapter.py",
  "21667517778d004a03a2e67f6e2786f31e92441c798369b063903fa6b03b5e6a"
 ],
 "41": [
  "cl1329_keyan11/deep_1225/deep_02.py",
  "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
 ],
 "58": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "68": [
  "cl436_womd_reader_implementation/k31_cl1027/wf/WF.md",
  "76fc5a15cc131aabf8af7e2005a42cfc53fe1e6507d31132955cbb2d32bd3988"
 ],
 "88": [
  "cl1307_wf_womd_origin/origin.py",
  "ee8c18bd9d31771118ab35bf8cd8c74acc6843c4c4adcd2f0b470179ba9df1db"
 ],
 "94": [
  "cl1327_wf_origin/r3/COLD27.sh",
  "08bd55753b10b07ef177b036914f8d6784d598d2421a1ed6f2217c96b1d2ab07"
 ],
 "97": [
  "cl1306_keyan10/APPLICATIONS_CL1306_r2.md",
  "14bef71e2570765a37fc8279ea17eaf363b4a718ec1ccb6da63b9f18f9d2c98e"
 ],
 "99": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/cl1038/make_main_release.py",
  "3d76d496af28dc76c54338d9e4e97d196029b9c88b2692c0a2584e62ad44170f"
 ],
 "100": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/cl1162_home/make_main_release.py",
  "1ed667a7a86634c6f3dac2241d2f256cddf39bec9b65f0d1c110aa7ceb180b80"
 ],
 "103": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/origins_i.py",
  "1951cdbeeba26ba9347da99e8bcabc2f51073086c63523c609c4e9db2fadf392"
 ],
 "135": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/records/config_chain.txt",
  "97efb40ccf5bd7e16179493be823cb8b0c2fcfe421b2b64930c1ec23336def32"
 ],
 "147": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/waiter.py",
  "62bdb63a13bf573dbb77aed633a79ac496a4d9a007f25f692406ee4da1c9d06c"
 ],
 "148": [
  "cl992_wayformer_womd_training_package/s3_exec/p6_p7_cl1020/code/p7g/action_ledger.py",
  "d46f53970b7158bdbadc3b3b8026f8ce6948fe63c1cd33aef6d10cf50905a001"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(label,want,got):
    ok=want==got
    print(label,'expected',want,'observed',got,'MATCH' if ok else 'HOLD',file=o,flush=True)
    if not ok:raise SystemExit(2)
def source(i):
    f,h=FILES[str(i)]
    b=(T/f).read_bytes()
    check('source '+str(i),h,sha(b))
    return b.decode('utf-8-sig')
def field(s,name):
    return ast.literal_eval(next(n.value for n in ast.parse(s).body if isinstance(n,ast.Assign)
                            and getattr(n.targets[0],'id','')==name))
def dict_call(nodes,line):
    rec=[n for n in ast.walk(nodes) if isinstance(n,ast.Call) and
         isinstance(n.func,ast.Name) and n.func.id=='dict' and n.lineno==line]
    check('single constructor '+str(line),1,len(rec))
    check('not supplied by a mapping '+str(line),0,len(rec[0].args))
    return {q.arg:ast.unparse(q.value) for q in rec[0].keywords}
def keys(tree,line):
    rows=[node for node in ast.walk(tree) if isinstance(node,ast.Dict) and node.lineno==line]
    check('single literal '+str(line),1,len(rows))
    return [None if k is None else k.value for k in rows[0].keys]
def usages(label,program):
    nested=[]
    def base(n):
        fields=[]
        while isinstance(n,ast.Subscript):
            part=n.slice
            fields.insert(0,part.value if isinstance(part,ast.Constant) and type(part.value) is str else '*')
            n=n.value
        return n,fields
    tree=ast.parse(program)
    for n in ast.walk(tree):
        if isinstance(n,ast.Subscript):
            root,tail=base(n)
            if isinstance(root,ast.Name) and root.id in ('f','F','head','spec','model'):
                nested.append((n.lineno,root.id,tuple(tail)))
        if isinstance(n,ast.Constant) and n.value=='F.json':
            print('F literal',label,n.lineno,file=o)
    for line,name,chain in sorted(set(nested)):
        if all(re.fullmatch(r'[A-Za-z0-9_.*-]+|ledger/(?:INDEX|HEADER).json',v) for v in chain):
            print('literal-access-only',label,line,name,'/'.join(chain),file=o)
    return nested
def run():
    s={int(i):source(i) for i in FILES}
    for i in (147,148):
        f,h=FILES[str(i)]
        check('nominated original P7 C97 '+str(i),True,('T5\\'+f.replace('/','\\')+' | '+h) in s[97])
    public=ast.parse(s[148])
    start=dict_call(public,180)
    check('START ordered keys','pid time params params_sha256'.split(),list(start))
    print('START binding',start,file=o)
    head=dict_call(public,151)
    check('outer HEADER ordered keys',('kind seed model windows actions actions_by_kind ledger_index_sha256 '
        'action_cache_index_sha256 reference_seal_sha256 s0_against_segment_1 forward_and_write_seconds '
        'params_sha256 code device_name peak_allocated_bytes peak_reserved_bytes finished').split(),list(head))
    print('outer selected source expressions',{k:head[k] for k in ('seed','model','ledger_index_sha256','action_cache_index_sha256','params_sha256')},file=o)
    refs=next(ast.literal_eval(a.value) for a in ast.walk(public) if isinstance(a,ast.Assign) and a.lineno==161)
    check('seal names only',['START.json','HEADER.json','S0_COMPARISON.json','ledger/HEADER.json','ledger/INDEX.json'],refs)
    check('seal member keys',['bytes','sha256'],list(dict_call(public,165)))
    check('seal outer',['status','files','shards','time'],list(dict_call(public,168)))
    h=dict_call(ast.parse(s[26]),36)
    check('ledger HEADER keys','schema packing batch_size model cache_sha256 code_sha256 K slots store'.split(),list(h))
    print('ledger HEADER origin',h,file=o)
    a=ast.parse(s[32])
    main=keys(a,41)
    extra=keys(a,71)
    check('base identity fields','checkpoint_sha256 epoch config_sha256 source_sha256 model'.split(),main)
    check('adapter identity extension',[None,'device','precision','deterministic','torch'],extra)
    check('adapter expands initial identity','identity',next(ast.unparse(n.values[0]) for n in ast.walk(a) if isinstance(n,ast.Dict) and n.lineno==71))
    check('model fields match frozen input check',sorted(main+extra[1:]),sorted(s[16].splitlines()[230].split('"')[1].split()))
    for i in (99,100,147,148):
        writes=[node.lineno for node in ast.walk(ast.parse(s[i])) if isinstance(node,ast.Constant)
                and type(node.value) is str and 'F.json' in node.value]
        print('literal F.json line numbers in original launch/writer code',i,writes,file=o)
    # Only new boundary: literal field use outside previous grep. Do not list or read other members.
    config=field(s[103],'ROUTE')
    raw=field(s[94].splitlines()[13],'RAW')
    def ordinary(name):
        h,hexdata=raw[name]
        b=bytes.fromhex(hexdata)
        check('package ref '+name,True,sha(b)==h)
        return b
    mb=ordinary('FILES.json')
    pins=json.loads(mb)
    check('same manifest and configuration link',True,sha(mb)==config['manifest_pin'] and
          pins['F.json']==config['pins']['F']==config['config_pin'])
    examples={}
    with zipfile.ZipFile(io.BytesIO(ordinary('WF_O_ENTRY.zip'))) as z:
        for name in ('parent.py','run.py'):
            b=z.read(name)
            check('ordinary member '+name,True,sha(b)==pins[name])
            examples[name]=b.decode('utf8')
    examples['receipts.py']=ordinary('receipts.py').decode('utf8')
    for j in (16,41,58,88):examples['C'+str(j)]=s[j]
    usages_by_name={n:usages(n,src) for n,src in examples.items()}
    for n,src in examples.items():
        for lineno,line in enumerate(src.splitlines(),1):
            if len(line)<200 and re.search(r'(?:\bset\((?:f|F|head)\)|\bexact\((?:f|F|head)\b|\bf\x5b.*(?:device|params|time|header)|\[\x27params\x27\]\s*==)',line):
                print('projection',n,lineno,re.sub(r'[0-9a-fA-F]{24,}','<ref>',line.strip()),file=o)
    print('Only P7 producers have exact field lists here. A P7 seal map is not a closed F.header schema. A params digest is not proof about F.params type. No F member read.',file=o)
    print('RESULT: PASS',file=o)
with (D/'records/writer_j.txt').open('x',encoding='utf8',newline='\n') as o:run()
