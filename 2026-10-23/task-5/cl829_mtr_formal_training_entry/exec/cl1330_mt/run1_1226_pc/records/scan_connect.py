from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])


def get(n,h):
 b=(rec/n).read_bytes()
 ck(n,sha(b),h)
 return json.loads(b)
r=get('current_original_scope.json','27c3f494c85305f911715b2fcc2da747513d0449d03737eb50cfb6fb27e6e692')
first=get('connect01_session_page1.json','3218b74a87df141a7f8dfaad26e36bc11dddb07e81837cff3e7af8ee7dac7b26')
ev=r['events']
ck('original slice',ev[-len(first['events']):]==first['events'],True)
ck('IDs',len(set(x['id'] for x in ev)),74)
pat=re.compile(r'(?i)\b(?:Remove-Item|Move-Item|Clear-Content|Set-Content|Stop-Process|Start-Process|erase|unlink|rmdir|rmtree|truncate|rm|mv|sudo|pkill|kill|del|os\.replace|os\.rename|shutil\.move|git\s+(?:clean|reset|push))\b|(?<![<>])>(?![=>])')
def scan(name,body):
 hits=[(i,m.group()) for i,x in enumerate(body.splitlines(),1) for m in pat.finditer(x)]
 say('scan',name,hits)
for i,x in enumerate(ev):
 if x['type']=='fileChange':
    for y in x['changes']:say('file',i,y['kind'],y['path'])
 else:
    cmd=x['command']
    say('tool',i,x['exitCode'],cmd)
    scan(i,cmd)
    if x['exitCode']:say('nonzero',i,x['exitCode'],cmd.splitlines()[2:4])
for path in [home/'connect0.py',rec/'admin_connect.py',home/'dry26.py',home/'main_mock26.py',home/'pc_index26.py',home/'carrier26_r2.py',rec/'zero3.py',rec/'cursor_diag.js',rec/'cursor_fix.js',root/'cl131_post_seed2_tools/phase_b/ssh_log.py',mt/'pc_prep_1226_b/admin241.sh']:
 scan(path,path.read_text('utf8'))
for p in ['prepare','1','2']:
 f=rec/('admin_connect_'+p+'.txt')
 lines=f.read_text('utf8').splitlines()
 say('premise #1',f,len(lines),sha(f.read_bytes()),lines[-1])
 if p=='prepare':
    for line in lines:
        if re.match(r'C\d+ D:\\',line):say('premise #1',line.split(' observed ')[0])
for n in [12683,12684]:
 d=root/'cl131_post_seed2_tools/phase_b/ssh_log'/(str(n)+'_10.4.42.241')
 for f in ('request.txt','stdout.txt','stderr.txt','meta.json'):
    b=(d/f).read_bytes()
    say('premise #1',d/f,len(b.splitlines()),sha(b))
    if f=='meta.json':say(json.loads(b))
say('Scope: Connect01 original turn as at original cursor. Commands and fileChange only, not arbitrary file opens. Manual tail: local API shape inspection, page1 and first error record via add + hash, no SSH. New turn: date/hash, zero3, cursor_diag, cursor_fix and scan_connect local only; additive writes to records; current-thread API read only. No omitted station actions. PC #2 fixture inputs and outputs listed by PC_WIRE26.tsv and PC_WIRE26 from pc_index26.txt; mock files written only below records/dry26. Scripted copy of C61 only, not called in original turn.')
ck('after',sha(src.read_bytes()),sys.argv[1])
