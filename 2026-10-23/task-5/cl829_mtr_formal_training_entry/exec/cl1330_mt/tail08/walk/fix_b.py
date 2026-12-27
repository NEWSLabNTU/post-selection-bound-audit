from pathlib import Path
W=Path(__file__).resolve().parent
def once(p,a,b):
    s=(W/p).read_text(encoding='utf-8');assert s.count(a)==1,(p,a,s.count(a));(W/p).write_bytes(s.replace(a,b).encode())
# The small host has 32 windows; window 3 has five actions and may carry no event at all, so its last count is 0 and the row list decides.
once('run08b.py',"HOLD=seen['hold_sha'] or '0'*64,","HOLD=sha(enc(dict(category='ValueError',parent=json.loads((root/'h/MT139-CL1311-08-a01/PARENT').read_bytes())))),")
once('cases08b.py',"os.rename(p,q/(name.replace(' ','_')+'_'+p.name[-3:]))","os.rename(p,q/(name.replace(' ','_')+('_out' if p==OUT else '_job')))")
once('cases08b.py',"finally:clear(f'{i:02}_{name}');c.back()","finally:\n            c.back();clear(f'{i:02}_{name}')")
print('ok')
