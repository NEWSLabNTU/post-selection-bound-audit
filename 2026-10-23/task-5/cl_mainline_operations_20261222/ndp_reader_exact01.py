from pathlib import Path
import ast,hashlib,json
D=Path(__file__).resolve().parent
T=D.parent
P=T/'cl1330_keyan10/ndp/s5_staged/code/'
r=T/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp_t1_pc/entry30/entry30.py'
h=lambda b:hashlib.sha256(b).hexdigest()
raw=(P/'code.json').read_bytes()
v=json.loads(raw)
assert len(v)==63 and raw==json.dumps(v,separators=(',',':'),sort_keys=True).encode()+b'\n'
a=ast.parse(r.read_bytes())
assert [ast.literal_eval(n.value) for n in a.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)=='READER']==[h(raw)]
print('entry30.py READER',h(raw),'members',len(v))
for path,hx in v.items():
 f=P/'tree'/path
 assert f.resolve(strict=True).is_relative_to(P.resolve()) and h(f.read_bytes())==hx
for file in ('cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py','cl1330_keyan10/ndp/s5_staged/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py','cl1330_keyan10/ndp/s5_staged/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/paper29.py','cl1330_keyan10/ndp/s5_staged/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/executed29.py'):
 f=T/file
 keys=[k for k,sha in v.items() if sha==h(f.read_bytes())]
 print(file,h(f.read_bytes()),len(f.read_text('utf8').splitlines()),keys)
 if f==T/'cl436_womd_reader_implementation/k31_cl1027/cl1330_ndp/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py':assert not keys
 else:assert len(keys)==1
assert h((T/'cl1330_keyan10/ndp/s5_staged/code/tree/cl436_womd_reader_implementation/k31_cl1027/cl1257_main/main.py').read_bytes())=='1a9be9f7bae5addb99ca37fe9ed6a2d0048704c01a48b14bfac489f73344c598'
print('PASS 63/63, source linkage only. No approval or execution of reader.')
