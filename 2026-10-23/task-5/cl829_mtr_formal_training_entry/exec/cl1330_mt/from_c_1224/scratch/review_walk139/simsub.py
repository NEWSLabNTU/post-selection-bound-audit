"""Applies walk139/common.Sub with a Linux root to every program that the synthetic host would hold and runs the same check as foreign()."""
import sys,re,json
from pathlib import Path
E=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec');M=E/'cl1330_mt';W139=M/'tail08/walk139'
sys.path.insert(0,str(W139))
import common
root='/home/thsxw/MT_CL1330_08B_WALK_a1/w/one';W='/home/thsxw/MT_CL1330_08B_WALK_a1/exec/cl1330_mt/tail08/walk139'
LIBS={root+'/vt/thsxw_mtr_womd07_139_20261210/runtime/lib/1':'%064x'%1,root+'/lib/libtorch_cuda.so':'e'*64}
lines={'site139.py':[("def verify_build(s):\n    root=A if s=='07' else B\n","def verify_build(s):\n    return '"+'0'*64+"';root=A if s=='07' else B\n"),
        ("def admit(s):\n    top=base(s)\n","def admit(s):\n    top=base(s);disk=lambda *a:10**12;validate_wd=lambda:10**12\n")],
    'evidence.py':[("def mapped_libraries():\n    # Hash each mapped","def mapped_libraries():\n    return "+repr(LIBS)+" # Hash each mapped")]}
numbers={5858:32,3150786:588,3247:6,148468:200,11603:588,931:156}
def foreign(name,t):
    top=root+'/'
    for m in re.finditer(r'/(?:home/thsxw|mnt/wd/thsxw|var/tmp)(?![A-Za-z0-9_])',t):
        if not (t.startswith(W+"'",m.start()) or t.startswith(top,m.start()) or t.startswith(root+"'",m.start()) or t.startswith(root+'"',m.start())):
            print('HIT',name,repr(t[max(0,m.start()-30):m.start()+70]))
out=Path(sys.argv[1]);out.mkdir(exist_ok=True)
sub=common.Sub(root,{},numbers,lines)
names=[l.split('  ')[1] for l in (M/'link08prod/overlay/PACKAGE.sha256').read_text().splitlines()]
for n in names:
    src=M/'link08prod/overlay'/n
    p=src if src.exists() else E/'cl1311_mtr139_r2'/n
    if n=='worker.py' or not n.endswith(('.py','.sh')):continue
    b=sub(n,p.read_bytes(),n.endswith('.sh'));(out/n).write_bytes(b);foreign(n,b.decode())
    if n.endswith('.py'):compile(b,n,'exec')
numbers.update({4021607:3999111,3217429:3999222})
B08=M/'tail08/b08_r2';sys.path.insert(0,str(B08));import wire08b
s2=common.Sub(root,{},numbers);s3=common.Sub(root,{},numbers,lines)
for n in wire08b.OWN+('receive08b.py',):
    b=s2(n,(B08/n).read_bytes());(out/('b_'+n)).write_bytes(b);foreign(n,b.decode())
for n,(f,h) in wire08b.ORIGINAL.items():
    b=s3(n,(f/n).read_bytes());(out/('o_'+n)).write_bytes(b);foreign('orig '+n,b.decode())
t=s2('wire08b.py',(B08/'wire08b.py').read_bytes(),True).decode()
for a,b,k in (("(E/'cl1311_mtr139_r2',","(D.parent/'original',",7),("(L/'overlay',","(D.parent/'original',",2),("(M/'receive08',","(D.parent/'original',",1)):
    print(a,t.count(a),k);t=t.replace(a,b)
(out/'b_wire08b.py').write_bytes(t.encode());foreign('wire',t);compile(t,'wire','exec')
for s in (sub,s2,s3):
    for n,d in s.log:print(n,json.dumps(d))
