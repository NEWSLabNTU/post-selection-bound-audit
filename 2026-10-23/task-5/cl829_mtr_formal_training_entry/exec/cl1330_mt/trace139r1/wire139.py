"""One original custody transport. Separate invocations only after actual handoff and approvals."""
from pathlib import Path
import sys,types,hashlib,os,re,json,datetime
W=Path(__file__).resolve().parent
L=W.parent/'link08prod'
TAG='trace139r1_'
MT=W.parents[3]/'cl1330_keyan10/mt'
CONTACT='7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
def need(ok):
    if not ok:raise ValueError('transport')
def sha(b):return hashlib.sha256(b).hexdigest()
def verified(path,pin):
    b=path.read_bytes()
    need(sha(b)==pin)
    return b
def transport():
    mod=types.ModuleType('original_contact')
    mod.__file__=str(L/'contact08.py')
    exec(compile(verified(L/'contact08.py',CONTACT),mod.__file__,'exec'),mod.__dict__)
    return mod.deliver
def command():
    # Only lock, handback and system-resource functions. No scientific entry or selection.
    b=(W/'bound.py').read_text('utf8')
    b='def need(b):\n    if not b:raise ValueError("state")\n'+b[b.index('import os,sys,socket,stat'):b.index('def save(')]
    old=(W/'terminal07.py').read_text('utf8')
    old=old[:old.index('def verify(')]+old[old.index('LOCKS={'):]
    ram=(W/'budget30.py').read_text('utf8').split('def credit30')[0]
    core=(W/'sharing139.py').read_text('utf8').split('def ticket(')[0]
    code="""set -eu
test "$(id -un)" = thsxw
test "$(hostname)" = newslab-server139
/usr/bin/python3 -IBS - <<'ADMIN'
import sys,types
def module(name,src):
    m=types.ModuleType(name)
    sys.modules[name]=m
    exec(compile(src,name,'exec'),m.__dict__)
"""
    for name,data in [('bound',b),('terminal07',old),('budget30',ram)]:
        code+=f'module({name!r},{data!r})\n'
    return code+core+"""
try:
    result=observe()
except BaseException:
    result=dict(state='STOP')
sys.stdout.buffer.write(enc(result))
if result['state']=='STOP':sys.exit(1)
ADMIN
"""
def receipt(tag,cmd,stdin):
    def raw(ext):return (L/(TAG+tag+'.'+ext)).read_bytes()
    need(raw('cmd')==cmd.encode() and raw('input.sha256')==sha(stdin).encode() and raw('err')==b'')
    lo,hi,rc=json.loads(raw('status'))
    begin,end=map(datetime.datetime.fromisoformat,(lo,hi))
    need(type(rc) is int and rc==0 and begin.tzinfo and end.tzinfo and begin<=end)
    return raw('out')
def issue_payload(approved,review,review_sha,slot,slot_sha):
    sys.path.insert(0,str(W))
    import dispatch30 as dispatch
    from bound import OWNER,REQUEST
    need(sha((W/'FILES').read_bytes())==approved)
    docs={'request':verified(MT/'DECISION_07B.md',REQUEST),'owner':verified(MT/'OWNER08P_r2.txt',OWNER),
          'handoff':verified(MT/'DIAG07_HANDOFF.md','aab43cfd8174cdce744d1af29c082d550d7867550f8cc99bfc9126174694bf38'),
          'review':verified(Path(review),review_sha)}
    b=receipt('admit',command(),b'')
    script,files=dispatch.make(docs,approved,slot_sha,verified(Path(slot),slot_sha),b)
    need(files['FILES']==(W/'FILES').read_bytes() and b'\r' not in script)
    return script,sha(files['order'])
def collect_cmd(order):
    need(re.fullmatch('[0-9a-f]{64}',order))
    source=verified(W/'collect30.py','0b9646f0928407d623593c5650a0b1e432deed3c5525cf57aeaf2d3a0fd5d352').decode()
    return f"set -eu\n/usr/bin/python3 -IBS - 07 {order} <<'RECEIPT'\n"+source+"\nRECEIPT\n"
def main(op,pin,*args):
    need(__debug__ and sys.flags.isolated and sys.dont_write_bytecode)
    manifest=verified(W/'REVIEW.sha256',pin)
    for line in manifest.decode().splitlines():
        h,n=line.split('  ')
        need(n==Path(n).name)
        verified(W/n,h)
    need(command().encode()==(W/'admit.cmd').read_bytes())
    if op=='admit':
        need(not args)
        transport()(TAG+'admit',command())
    elif op=='issue':
        payload,order=issue_payload(*args)
        print('order',order,flush=True)
        result=transport()(TAG+'issue','/bin/bash --noprofile --norc -s',payload)
        need((order+'  order').encode() in result.splitlines() and b'SUBMITTED' in result.splitlines())
    elif op=='collect':
        order,label=args
        need(re.fullmatch('[0-9]{2}',label))
        need((order+'  order').encode() in (L/(TAG+'issue.out')).read_bytes().splitlines())
        transport()(TAG+'collect'+label,collect_cmd(order))
    else:raise ValueError('operation')
if __name__=='__main__':main(*sys.argv[1:])
