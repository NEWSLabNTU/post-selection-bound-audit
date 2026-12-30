from pathlib import Path
import hashlib,ast,datetime
here=Path(__file__).resolve().parent
def show(name):
    path=here/name
    print(name,hashlib.sha256(path.read_bytes()).hexdigest())
    return path.read_text('utf8').splitlines()
for line in show('records/p38.txt'):
    if any(s in line for s in (' acted ','negative one gain bit','input ','38 PASS',' executed displacement',' act n',' gain n','source plan38')):print(line)
print('Timer before failure')
for line in show('records/b2/timing.txt'):
    if 'source ' in line or 'fourfit.' in line:continue
    print(line)
print('Code and expression at exception')
for name,idx in [('paired_b2.py',[190,222,251]),('base.py',[125]),('timing_b2.py',[20,31,43])]:
    body=show(name)
    for k in idx:print(k,body[k-1])
    if name=='paired_b2.py':
        node=ast.parse(body[221].strip().split('negative_cost=')[1].split(',')[0],mode='eval')
        print(ast.dump(node))
    if name=='base.py':
        for k,line in enumerate(body,1):
            if 'act=np.zeros' in line:print(k,line)
print('Directory listing sorted((here / "records/b2").iterdir())')
for path in sorted((here/'records/b2').iterdir()):print(path.name,path.stat().st_size)
print('Evidence snapshot',datetime.datetime.now().astimezone())
