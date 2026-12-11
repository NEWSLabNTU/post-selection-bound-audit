from pathlib import Path
import hashlib,json,difflib
D=Path(__file__).resolve().parent
C=D.parent.parent/'amendment04_revision12_candidate/amendment04'
original=C/'tests/test_capacity_revision12.py'
old=original.read_text(encoding='utf-8')
new=old.replace('sys.path.insert(0, str(Path(__file__).resolve().parents[1]))',
    'sys.dont_write_bytecode = True\nfrom instrumentation import install_scope, operations, record_identity, record_receipt\ninstall_scope()\nsys.path.insert(0, '+repr(str(C))+')')
new=new.replace('    observe(case + " final status",','    record_receipt(receipt, case)\n    observe(case + " final status",',1)
head,main=new.split('if __name__ == "__main__":\n',1)
new=head+'if __name__ == "__main__":\n    record_identity(truth, runtime)\n    with operations():\n'+''.join('    '+line if line.strip() else line for line in main.splitlines(True))
with (D/'observe_full.py').open('x',encoding='utf-8') as f:f.write(new)
with (D/'OBSERVATION.diff').open('x',encoding='utf-8') as f:f.write(''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),str(original),'observe_full.py')))
ins=(D.parent/'s3_diag_01/instrumentation.py').read_text(encoding='utf-8')
ins=ins.replace('def record_receipt(receipt):','def record_receipt(receipt, case):').replace("save('ipc_receipt.json',receipt)","save('ipc_'+case+'.json',receipt)")
with (D/'instrumentation.py').open('x',encoding='utf-8') as f:f.write(ins)
pres=(D.parent/'s3_diag_01/preserve.py').read_text(encoding='utf-8')
with (D/'preserve.py').open('x',encoding='utf-8') as f:f.write(pres)
for name in ('observe_full.py','instrumentation.py','preserve.py','OBSERVATION.diff'):
    print(name,hashlib.sha256((D/name).read_bytes()).hexdigest())
