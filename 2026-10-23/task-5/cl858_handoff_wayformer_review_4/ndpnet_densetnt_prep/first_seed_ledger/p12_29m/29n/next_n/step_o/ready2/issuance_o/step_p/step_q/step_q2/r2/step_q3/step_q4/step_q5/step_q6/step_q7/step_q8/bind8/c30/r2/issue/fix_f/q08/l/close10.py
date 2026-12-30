"""Read back ordinary evidence only. Does not invoke any reviewer or issuer."""
import re,json,sys,hashlib
from pathlib import Path
D=Path(__file__).resolve().parent
def need(x):
    if not x:raise ValueError
def read(p):
    need(p.is_file() and p.resolve()==p)
    return p.read_bytes()
def h(b):return hashlib.sha256(b).hexdigest()
release=D/'c'
s=read(release/'manifest.txt')
need(h(s)=='6df8b06d0d460cb75f48b6720bcf3c369eb0ef35266c345a7bd56b114d112968')
names=[row.split() for row in s.decode().splitlines()]
need([n for n,pin in names]==['dispatch10.ps1','pack10.py','foreground10.py','image10.json','join10.py'])
for n,pin in names:need(h(read(release/n))==pin)
line=next(json.loads(v)['payload'] for i,v in enumerate(open(sys.argv[1],'rb'),1) if i==17706)
need(line['type']=='function_call_output' and line['name']=='send_message_to_thread')
need(all(x in str(line['output']) for x in ('01a278fd-4f4d-72d1-9018-7cd1f5bd5826','01a279ce-2ada-7b43-a86a-dfd5b1985e6f','01a2c591-4419-7351-bead-d168c8044222','科研十一确认本代清单','同意','reviewer30','独核一次','P12_ND_29Q10_E30L','join10.py',h(s)[:8]+'…'+h(s)[-5:])))
print('Local session line 17706, controller relay of independent approval matches the shortened reference to the fully pinned five, epoch and single review')
need(h(read(D/'hold10.ps1'))=='32160d47200864cb03c6ba91d18544ff1b449101e3d87e641ba3f115dc6fabc8')
need(h(read(D/'custody10.py'))=='0ac242b42ea96c9880ac2cf87f7ca6919ac611e5f4d0a325bd0497bad6f079a5')
lines=read(D/'records/hold10.txt').decode('utf-8-sig').splitlines()
need(lines[-1]=='RESULT: PASS' and not any('STOP' in r for r in lines))
for n,word in [(41,'independent reviewer30 and actual receipts'),(49,'two originals'),(50,'CP ordered triple'),(51,'five and partial desk')]:
    fact=word+' observed MATCH expected MATCH'
    need(lines[n-1]==fact and lines.count(fact)==1)
need(lines[18]==lines[57]=='unused observed=True expected=True' and lines[26]=='no-command observed=True expected=True')
need(lines[55]==lines[56]=='stable observed=True expected=True')
print('review, originals, CP, five, partial desk, custody stability and unused status matched')
total=[0,0]
for i,name in enumerate(['other_control','other_private'],51):
    need(sum(s.startswith(name+' ') for s in lines)==1)
    a,b,c,d,u,v=map(int,re.fullmatch(name+r' gross_bytes (\d+) reflected_bytes (\d+) gross_nodes (\d+) reflected_nodes (\d+) net (\d+) (\d+)',lines[i]).groups())
    need(a-b==u>0 and c-d==v>0)
    print(name,a,b,c,d)
    total[0]+=u
    total[1]+=v
print('net bytes and nodes',*total)
print('administrative readback only, no debit or launch')
