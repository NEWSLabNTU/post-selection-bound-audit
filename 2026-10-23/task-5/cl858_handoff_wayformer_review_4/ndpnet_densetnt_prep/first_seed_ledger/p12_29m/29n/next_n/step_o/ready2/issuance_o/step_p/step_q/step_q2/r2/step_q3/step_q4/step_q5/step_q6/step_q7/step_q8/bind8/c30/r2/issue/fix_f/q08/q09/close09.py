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
release=D/'candidate_30J'
s=read(release/'manifest.txt')
need(h(s)=='4cb5153e43edd84e46f50bac19ae6ad2df83e0852e90cea704d3be14beda1030')
names=[row.split() for row in s.decode().splitlines()]
need([n for n,pin in names]==['dispatch09.ps1','pack09.py','foreground09.py','image09.json','join09.py'])
for n,pin in names:need(h(read(release/n))==pin)
line=next(json.loads(v)['payload'] for i,v in enumerate(open(sys.argv[1],'rb'),1) if i==16650)
need(line['type']=='function_call_output' and line['name']=='send_message_to_thread')
need(all(x in str(line['output']) for x in ('01a278fd-4f4d-72d1-9018-7cd1f5bd5826','01a279ce-2ada-7b43-a86a-dfd5b1985e6f','msg_09e58929644ac06c016b3498602cb087d0b77782fc114f58d6','独核通过','reviewer30','核准','一次','P12_ND_29Q09_E30J',h(s))))
print('Local session line 16650, controller relay of independent approval matches the current five, epoch and single review')
need(h(read(D/'hold09.ps1'))=='088458995191d29f3447b2521b0faaec004a0a9b8518537814f0543c2ef53088')
need(h(read(D/'custody09.py'))=='77c2f7d95cb70dfa34f89bde2437078ad0b9c39f70ff967c87d7b8999fd6a8ae')
lines=read(D/'records/hold09.txt').decode('utf-8-sig').splitlines()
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
