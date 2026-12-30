from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "782": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_offset_28f\\REPORT_AB_WOMD_OFFSET_28F.md",
    "07f7d5373740af2bc76a91e9721c21348553d094d899f83bf9efd3ea798c9b77"
  ],
  "783": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_offset_28f\\CLAIMS_REPORT_AB_WOMD_OFFSET_28F.txt",
    "e30a51f1ea76e825ea2aabbc4172a9bff00dddadd7315813e2bb74e92ff30582"
  ],
  "784": [
    "cl_mainline_coord_resume_20261226\\takeover\\records/ab_path_note_28f.txt",
    "1d20691fa50b8f2be7fc7e7904925a4da3f4ce8b96539e7aac255bdbd2054be8"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


import difflib
t=Path(__file__).resolve().parents[2]
out=script.parent/'AB_OFFSET_28F_COORD_PATHS.md'
diff=script.parent/'records'/'ab_paths_28f.diff'
before=v[782].splitlines(True)
fail=v[783].splitlines()
print('original diagnostic')
error=[s for s in fail if ' ERROR ' in s]
for e in error:print(e)
check('root syntax refusals',len(error),18)
check('first result',fail[-1],'RESULT: REFUSE')
after=[]
n=0
for line in before:
    if not re.match(r'^C\d+ \| ',line):
        after.append(line)
        continue
    code,typ,f,h=line.rstrip('\n').split(' | ')
    check(code+' type',typ,'sha')
    check(code+' prefix',f[:3],'T5/')
    check(code+' error',error[n].startswith(code+' ERROR FileNotFoundError:') and repr(str(t/f)) in error[n],True)
    target=(t/f[3:]).resolve(strict=True)
    check(code+' path',str(target.relative_to(t)).replace('\\','/'),f[3:])
    check(code+' content',sha(target.read_bytes()),h)
    after.append(line.replace(f,f.replace('/','\\')))
    n+=1
check('correspondence count',n,18)
check('body byte-equivalent',''.join(before).partition(chr(96)*3+'claims')[0]==''.join(after).partition(chr(96)*3+'claims')[0],True)
print('draft SHA',sha(''.join(after).encode()))
with diff.open('x',encoding='utf8',newline='\n') as g:g.writelines(difflib.unified_diff(before,after,fromfile='CL436 draft',tofile=out.name))
with out.open('x',encoding='utf8',newline='\n') as g:g.writelines(after)
check('readback',sha(out.read_bytes()),sha(''.join(after).encode()))
check("post",sha(script.read_bytes()),sys.argv[1])
