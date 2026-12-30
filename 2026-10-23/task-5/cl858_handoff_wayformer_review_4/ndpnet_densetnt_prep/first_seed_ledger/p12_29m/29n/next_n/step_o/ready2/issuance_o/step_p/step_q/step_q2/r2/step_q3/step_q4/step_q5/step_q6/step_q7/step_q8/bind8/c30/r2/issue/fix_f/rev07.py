from pathlib import Path
from hashlib import sha256
import difflib
D=Path(__file__).resolve().parent
W=D.parents[3]
def h(b):return sha256(b).hexdigest()
def src(p,pin):
    b=p.read_bytes()
    assert h(b)==pin
    return b.decode()
def save(p,b):
    if p.suffix=='.py':compile(b,str(p),'exec')
    with p.open('xb') as f:f.write(b)
    assert p.read_bytes()==b
    print(p.name,h(b))
    return h(b)
old=src(D/'public07.txt','05d81d92245fee4f43c6e8de0985544badf0e766a6fbd55372c0c49d589d3bb4')
pins=old.split(' | ')
def derive(file,new,k,changes):
    a=b=src(W/file,pins[k])
    for x,y in changes:
        assert b.count(x)==1
        b=b.replace(x,y)
    save(D/(new+'.diff'),''.join(difflib.unified_diff(a.splitlines(True),b.splitlines(True),file,new)).encode())
    return save(W/new,b.encode())
m=derive('foreground07.py','foreground07h.py',2,[
('def install07(F,outer,*,sealed','def install07(F,outer,*,rows,sealed'),
("""    control=sealed['extra']
    need(control[0]>=9834496 and control[1]>=124,'increment')""","""    # K.verify returns the full gross. U.reserve's extra excludes K's nine baseline inodes.
    need(rows==dict(other_control=(9969664,135168,135,11),other_private=(65536,0,5,0))
         and growth==committed_growth==(10035200,140),'increment')"""),
('entry_pair=install07(F,outer,**args)',"entry_pair=install07(F,outer,rows=a['rows'],**args)")])
p=derive('pack07.py','pack07h.py',1,[('foreground07.py','foreground07h.py'),('dispatch07.ps1','dispatch07h.ps1'),(pins[2],m)])
e=derive('dispatch07.ps1','dispatch07h.ps1',0,[('pack07.py','pack07h.py'),(pins[1],p)])
save(D/'public07h.txt',(' | '.join([e,p,m,*pins[3:]])).encode())
