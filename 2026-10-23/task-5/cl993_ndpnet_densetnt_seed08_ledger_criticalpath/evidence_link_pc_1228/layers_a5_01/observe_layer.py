from pathlib import Path
import ast,hashlib,sys
orig=Path(__file__).resolve().parent.parent/'test_ack28_r2.py'
raw=orig.read_bytes()
print('local source',hashlib.sha256(raw).hexdigest())
if hashlib.sha256(raw).hexdigest()!='59a70ae06ecac5532ae6f46284edcaf75c31e3ac12c3d4fbd85d18af0a110bad':
    raise SystemExit(2)
# Only local definitions. Never load the old top-level acceptance loops.
tree=ast.parse(raw)
tree.body=[n for n in tree.body if n.lineno<163]
scope={'__file__':str(orig)}
exec(compile(tree,'<r2 definitions>','exec'),scope)
def note(frame,event,arg):
    if frame.f_code.co_filename=='<r2 definitions>':
        name=frame.f_code.co_name
        f=frame.f_locals
        line=frame.f_lineno
        if event=='call' and name in ('original','synthetic','read'):
            print('call',name,'line',line,'input',f.get('case',f.get('i',getattr(f.get('self'),'kind',None))))
        if event=='line' and name=='synthetic' and line==117:
            print('inner rc',f.get('rc'),'reads',f['dev'].reads,'closed',not f['dev'].refs,'outputs',len(f['lines']))
        if event=='exception' and arg[0] is AssertionError:
            print('unwind',name,line)
        if event=='line' and name=='original' and line>=147:
            print('packaging line',line)
    return note
port=scope['Port']('timeout')
port.locked=True
try:
    sys.settrace(note)
    port.original([sys.executable,'-B','WRAPPER','fake.241','--script','SHAM','--timeout','160'])
except AssertionError:
    print('observed local assertion')
finally:
    sys.settrace(None)
print('virtual call entered',port.called,'returned bytes assigned',hasattr(port,'data'),'metadata created',hasattr(port,'meta'),'wrapper return created',hasattr(port,'p'))
for n in (117,118,146,147,149):
    print('line',n,raw.decode().splitlines()[n-1].strip())
