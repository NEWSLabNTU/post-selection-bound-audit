from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)

import ast,difflib
a=rec/'plan28.py'
orig=a.read_bytes()
ck('old',sha(orig),'a41c0ead89dc03c43aec197fe8227d19ae62a584223e265f65373f0e9bc2e835')
ck('reason',sha((rec/'EDITOR_REASON_28.txt').read_bytes()),'ecf9d12e558428cfe0e21574c999ead1ffce011e33250177d96a13cfc7e68910')
prefix,last=orig.decode('utf8').rstrip('\n').rsplit('\n',1)
start="write_doc('PLAN_REMAINING_28',"
ck('format',last.startswith(start) and last.endswith(')'),True)
data=json.loads(last[len(start):-1])
new=prefix+'\n'+start+'\n'+''.join('    '+ascii(data[i:i+55])+'\n' for i in range(0,len(data),55))+')\n'
ck('ASCII',new.isascii(),True)
ck('text and arguments preserved',ast.literal_eval(ast.parse(new).body[-1].value.args[1])==data,True)
ck('full syntax and comparisons',ast.dump(ast.parse(new))==ast.dump(ast.parse(orig.decode('utf8'))),True)
diff=''.join(difflib.unified_diff(orig.decode('utf8').splitlines(True),new.splitlines(True),'plan28.py','assemble_text28.py'))
for f,b in [(rec/'editor28.diff',diff.encode()),(rec/'assemble_text28.py',new.encode('ascii'))]:
    with f.open('xb') as w:w.write(b)
    ck(f.name,sha(f.read_bytes()),sha(b))
ck('old after',sha(a.read_bytes()),sha(orig))
ck('after',sha(src.read_bytes()),sys.argv[1])
