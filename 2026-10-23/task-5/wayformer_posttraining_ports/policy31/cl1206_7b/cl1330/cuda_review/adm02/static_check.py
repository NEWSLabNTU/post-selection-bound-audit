"""Static file checks only. No project import or execution."""
import ast,difflib,hashlib
from pathlib import Path as P
Z=P(__file__).resolve().parent
out=(Z/'records/static.txt').open('x',encoding='utf8')
def eq(n,a,b):
    print(n,'observed',a,'expected',b,file=out,flush=True)
    if a!=b:raise ValueError(n)
def sha(b):return hashlib.sha256(b).hexdigest()
pins="""effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4  entry_adm02.py
2d1404c64921003e76b9ed703f1af569df6773d733c23af21ddb65839818bc38  admit_pc_adm02.py
9965e84ee8e4ccb9be44c0d0088ef9d178a1f789216cf12423fca19fdad73540  dispatch_adm02.py
300ed2a48973efa90bcde991764db6800834a01b3732c4c5d63d7355c260fd40  unused06.sh
cc6ccc6dfe2a81f52bbb8c51f94cefacc48161a8984bc82fd33065de6a7c82f8  status06.sh
33187ef65e7fe673b2410973cc6cb9ba4514419f3cbf0d485ead7a67964552a9  first06.sh
aae948c5c1be6ba313b20c621a8923372f7079e2353f4a390773f2dc102309a2  close06.sh
626e353287cef1074c16410a41932738f6340a192e09273c5038d433e67559c4  unused07.sh
ab0a3ec2ebe9fee41a93fbdd0fca1206ebc85af36129a2d3beb42e6768556c93  status07.sh
7861eb26f85e85a849d78f7224d17eb61f275674a25e9a812b06f57ebdbfd257  first07.sh
939fa1b078ae88fc015378cd0ced9a4fc63e41225c28b4e3e0f84175686e486a  close07.sh
0d1114132424f507727daeb236a7c582f07278ebe3a590de458df832af15fbf1  unused08.sh
5e654e1db5fe1bdc8a43b0f4fec8c98e43be5e61a865a6c64b3be05d6de1329f  status08.sh
c0bc8997d979112050af0ff63aabd2a1f4f1840ec0184191e9ac849a6e6f9009  first08.sh
0ed2b817342bb0a45c3197ce13ac717fafa74daeaa52394a6ee4f5a5a50b02ef  close08.sh"""
delta=[]
for row in pins.splitlines():
    h,n=row.split('  ')
    b=(Z/n).read_bytes()
    eq(n,sha(b),h)
    text=b.decode()
    py=text if n.endswith('.py') else text.split("<<'WFCODE'\n")[1].split('\nWFCODE')[0]
    t=ast.parse(py,n)
    if n=='dispatch_adm02.py':
        job=next(node.value.value for node in t.body if isinstance(node,ast.Assign) and isinstance(node.targets[0],ast.Name) and node.targets[0].id=='job')
        ast.parse(job)
        eq('job entry',job.count('effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'),1)
    if n.endswith('.sh') or n=='dispatch_adm02.py':
        eq(n+' new pin',py.count('effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'),2 if n=='dispatch_adm02.py' else 1)
        eq(n+' prior entry',py.count('entry_r3.py'),0)
    parent=n.replace('_adm02','')
    if n=='entry_adm02.py':parent='entry_r3.py'
    if n.startswith('unused'):parent=n.replace('.sh','_r3.sh')
    if not n.startswith('status'):
        old=(Z.parent/parent).read_bytes()
        delta.extend(difflib.unified_diff(old.decode().splitlines(True),text.splitlines(True),parent,n))
    else:delta.extend(difflib.unified_diff([],text.splitlines(True),'/dev/null',n))
def functions(p):
    text=p.read_bytes().decode()
    return {n.name:ast.get_source_segment(text,n) for n in ast.walk(ast.parse(text)) if isinstance(n,ast.FunctionDef)}
before=functions(Z.parent/'entry_r3.py')
after=functions(Z/'entry_adm02.py')
for k in ['admin','resource30','credit30','available30','directory','read','store','live','module','execute_approved']:
    eq(k,sha(after[k].encode()),sha(before[k].encode()))
for n,h in [('entry_r3.py','f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a'),('dispatch.py','c18e597f6d81b01c2eec39702bfb768adc9a422539ea9aad30e09554068af717'),('admit_pc.py','2827f5568e417b1a3cfc285461cc0eda38d18294b031afb0baef146e754bcf15')]:
    eq(n,sha((Z.parent/n).read_bytes()),h)
eq('files',len(pins.splitlines()),15)
with (Z/'CANDIDATES.sha256').open('x',encoding='ascii',newline='\n') as f:f.write(pins+'\n')
with (Z/'ADMIN.diff').open('x',encoding='utf8',newline='\n') as f:f.writelines(delta)
print('RESULT: PASS static only',file=out)
print('STATIC ONLY',sha((Z/'CANDIDATES.sha256').read_bytes()),sha((Z/'ADMIN.diff').read_bytes()))
