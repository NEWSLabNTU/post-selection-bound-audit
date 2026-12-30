"""Receipt-only PC review, no site effects."""
from pathlib import Path
import ast,hashlib,json,re
from datetime import datetime
here=Path(__file__).resolve().parent
r=here/'records'
def check(tag,a,b):
    print(tag,'observed',a,'expected',b,flush=True)
    if a!=b:raise ValueError(tag)
def sha(v):return hashlib.sha256(v).hexdigest()
def lines(v):return v.decode('utf-8-sig').splitlines()
rows=lines((r/'inputs').read_bytes())
data={}
for row in rows[:27]:
    i,tag,h,p=row.split(' ',3)
    i=int(i)
    data[i]=Path(p).read_bytes()
    check(i,sha(data[i]),h)
check('pre',lines(data[22])[-1],'12886')
check('err',data[23],b'')
cmd=[x for x in lines(data[1]) if x.startswith('python -B ')]
check('call',[x[2:] for x in rows if x.startswith('> python -B ')],cmd)
check('LF',(len(data[10]),len(lines(data[10])),data[10].count(b'\r')),(25451,80,0))
check('script SHA',sha(data[10]),'742875d28afbddcb56f62032f74725ae88589b76b474b84e291e7932db9a84cd')
check('wrapper CRLF',data[24]==data[10].replace(b'\n',b'\r\n'),True)
check('log converted length',len(data[24]),len(data[10])+data[10].count(b'\n'))
m=json.loads(data[25])
check('err bytes',len(data[27]),0)
check('meta',m,dict(n=12886,host='10.4.42.241',start=m['start'],end=m['end'],
                   request_sha256=sha(data[10]),rc=0,stdout_sha256=sha(data[26]),stderr_sha256=sha(data[27])))
t0,t1=[datetime.fromisoformat(m[k]) for k in ('start','end')]
check('window',datetime.fromisoformat('2026-12-30T11:58:00+08:00')<=t0<=t1<datetime.fromisoformat('2026-12-30T12:58:00+08:00'),True)
check('timezone',all(m[k].endswith('+08:00') for k in ('start','end')),True)
o=json.loads((r/'outer.json').read_bytes())
check('outer',o['exit_code'],0)
check('transcript',o['output'].splitlines(),lines(data[26])+['','[ssh_log] #12886 host=10.4.42.241 rc=0'])
ident=json.loads(data[26])['identity']
check('identity form',type(ident) is list and len(ident)==2 and all(type(x) is int and x>0 for x in ident),True)
check('device',ident[0],2065)
check('distinct identity',ident[1] in (36447877,36447878,36447904,36448164),False)
prior='193075c968d7e5adfbdfbfadd7d0078296e4d743494d2f5a9c9d54a3d4033d88'
source='077ce03045789ee410caed0ce90b1de54cb0240061635dc0822acdb314573a38'
check('prior binding',prior.encode() in data[16],True)
check('host binding',source.encode() in data[1],True)
expected=dict(kind='CL812_SWG_ONLY',code=[2065,36447878],root=[2065,36447877],
        oversight=[2065,36447904],identity=ident,uid=1000090,prior=prior,source=source,
        loader=sha(data[18]),path='/home/thsxw/wf_cg_dev_29o_a01/P09F.zip',size=len(data[13]),sha256=sha(data[13]))
check('canonical frame',data[26],(json.dumps(expected,sort_keys=True,separators=(',',':'))+'\n').encode('ascii'))
for row in rows:
    if row.startswith('>'):
        check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
for name,raw in [('pre',data[20]),('post',Path(__file__).read_bytes()),('wrapper',data[9]),('request',b'\n'.join(data[10].splitlines()[4:-1]))]:
    names=sorted({ast.unparse(n.func) for n in ast.walk(ast.parse(raw)) if isinstance(n,ast.Call)})
    print(name,names)
    check(name,[n for n in names if n.split('.')[-1] in ('remove','unlink','rmtree','rename','chmod','chown','truncate','kill','move')],[])
print('Only SWG receipt. No activation.')
