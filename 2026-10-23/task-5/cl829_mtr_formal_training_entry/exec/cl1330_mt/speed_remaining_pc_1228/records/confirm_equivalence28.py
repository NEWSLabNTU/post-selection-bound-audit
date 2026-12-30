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
import io,tokenize
a=rec/'plan28.py'
orig=a.read_bytes()
ck('old',sha(orig),'a41c0ead89dc03c43aec197fe8227d19ae62a584223e265f65373f0e9bc2e835')
ck('reason',sha((rec/'EDITOR_REASON_28.txt').read_bytes()),'ecf9d12e558428cfe0e21574c999ead1ffce011e33250177d96a13cfc7e68910')
ck('supplemental reason',sha((rec/'WHY_EXACT_SOURCE_28.txt').read_bytes()),'26d0e78030ffb7a8b358d2e2df71afb301b2786876539858563a307e396ec2dc')
prev=rec/'editor_evidence28.py'
ck('prior checker',sha(prev.read_bytes()),'ccb208d850a9084c635758c55d807851b2b21bd303e3e8af1bd6d252328c918a')
prefix,last=orig.decode('utf8').rstrip('\n').rsplit('\n',1)
start="write_doc('PLAN_REMAINING_28',"
ck('format',last.startswith(start) and last.endswith(')'),True)
data=json.loads(last[len(start):-1])
# Render literal values, not the raw source spellings.
parts=prefix.split('\n')
ck('prefix targets',[j+1 for j,l in enumerate(parts) if not l.isascii()],[40,43])
for n in (40,43):
    line=parts[n-1]
    tokens=tokenize.generate_tokens(io.StringIO(line+'\n').readline)
    which=[x for x in tokens if x.type==tokenize.STRING and not x.string.isascii()]
    ck('string count '+str(n),len(which),1)
    token=which[0]
    ck('raw literal '+str(n),token.string.startswith("r'"),n==43)
    value=ast.literal_eval(token.string)
    rendered=ascii(value)
    ck('exact string '+str(n),ast.literal_eval(rendered),value)
    parts[n-1]=line[:token.start[1]]+rendered+line[token.end[1]:]
prefix='\n'.join(parts)
new=prefix+'\n'+start+'\n'+''.join('    '+ascii(data[i:i+55])+'\n' for i in range(0,len(data),55))+')\n'
ck('ASCII',new.isascii(),True)
ck('text and arguments preserved',ast.literal_eval(ast.parse(new).body[-1].value.args[1])==data,True)
ck('full syntax and comparisons',ast.dump(ast.parse(new))==ast.dump(ast.parse(orig.decode('utf8'))),True)
def args(s):
    call=ast.parse(s).body[-1].value
    return call.func.id,tuple(map(ast.literal_eval,call.args)),call.keywords
ck('call name, all original args, no options',args(new),('write_doc',('PLAN_REMAINING_28',data),[]))
ck('input-output names and literal set',args(new)==args(orig.decode('utf8')),True)
ck('content bytes',sha(args(new)[1][1].encode('utf8')),sha(data.encode('utf8')))
ck('target unused',(home/'PLAN_REMAINING_28.md').exists(),False)
ck('target receipt unused',(home/'CLAIMS_PLAN_REMAINING_28.txt').exists(),False)
ck('verification script',(sha((rec/'verify_remaining28.py').read_bytes())),'5ae8a7167d2df9b7beba70fe8b8a76af87be30a345b1487372fe28c519cc1ae3')
diff=''.join(difflib.unified_diff(orig.decode('utf8').splitlines(True),new.splitlines(True),'plan28.py','write_exact28.py'))
diff2=''.join(difflib.unified_diff(prev.read_text(encoding='utf8').splitlines(True),src.read_text(encoding='utf8').splitlines(True),prev.name,src.name))
for f,b in [(rec/'checker28.diff',diff2.encode()),(rec/'source28.diff',diff.encode()),(rec/'write_exact28.py',new.encode('ascii'))]:
    with f.open('xb') as w:w.write(b)
    ck(f.name,sha(f.read_bytes()),sha(b))
ck('written tree',ast.dump(ast.parse((rec/'write_exact28.py').read_bytes()))==ast.dump(ast.parse(orig.decode('utf8'))),True)
ck('old after',sha(a.read_bytes()),sha(orig))
ck('after',sha(src.read_bytes()),sys.argv[1])
