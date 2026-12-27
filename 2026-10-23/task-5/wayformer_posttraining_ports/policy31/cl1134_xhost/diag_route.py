from pathlib import Path
Q=Path(__file__).resolve().parent
T=Q.parents[2]
f=next((T/'cl1134_dispatch_wf_nuplan_xhost_step2_118_243').glob('DISPATCH*.md'))
for l in f.read_text(encoding='utf8').splitlines():
    if ' | sha | ' in l:
        p=T/l.split(' | ')[2][3:]
        print(l,p.name,p.exists(),(p.parent/('CLAIMS_'+p.stem+'.txt')).exists(),p.read_text(encoding='utf8').splitlines()[0])
print((Q/'route_a01.py').read_text(encoding='utf8').splitlines()[23])
