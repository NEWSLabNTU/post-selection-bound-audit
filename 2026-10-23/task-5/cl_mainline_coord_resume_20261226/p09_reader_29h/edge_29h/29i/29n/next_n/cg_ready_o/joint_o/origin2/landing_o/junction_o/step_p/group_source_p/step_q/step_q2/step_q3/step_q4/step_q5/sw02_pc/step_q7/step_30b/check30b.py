"""New PC-only pure checks. No service activation, identity, signed response or socket."""
import ast
import hashlib
import re
import types
from pathlib import Path
root=Path(__file__).resolve().parent
rec=root/'records'
sha=lambda data:hashlib.sha256(data).hexdigest()
with (rec/'check30b.txt').open('x',encoding='utf8') as out:
    def check(name,got,want):
        print(name,'observed',got,'expected',want,file=out,flush=True)
        if got!=want:
            raise ValueError(name)
    inputs=(rec/'inputs.txt').read_text(encoding='utf8').splitlines()
    hashes={}
    for row in inputs[:27]:
        n,kind,h,path=row.split(' ',3)
        n=int(n)
        raw=Path(path).read_bytes()
        hashes[n]=sha(raw)
        check(n,hashes[n],h)
        if n in (2,8,10,12,14):
            lines=raw.decode('utf-8-sig').splitlines()
            check(('receipt',n),lines[1],'draft sha256 after fill: '+hashes[n-1])
            check(('result',n),lines[-1],'RESULT: PASS')
    source=(root/'services30b.py').read_bytes()
    check('frozen bytes',sha(source),hashes[26])
    m=types.ModuleType('offline_read')
    exec(compile(source,'services30b.py','exec'),m.__dict__)
    def pair(name,call,yes,no):
        def run(args):
            try:
                call(*args)
            except m.Stop:
                return 'refused'
            return 'accepted'
        check(name+' positive',run(yes),'accepted')
        check(name+' negative',run(no),'refused')

    def sequence(role,parent_before,child,parent_after):
        def names(side,items):
            return [(side,item,0) if type(item) is str else (side,*item) for item in items]
        want=names('parent',parent_before)+names('child',child)+names('parent',parent_after)
        changed=want.copy()
        changed[-1]=('child',want[-1][1],want[-1][2])
        pair(role,m.same,(list(m.events(role)),want),(list(m.events(role)),changed))
        check(role+' length',len(list(m.events(role))),len(want))
    sequence('control',['source_history','isolation','reserve'],
             ['isolation','fit','open']+[('fetch',i+1) for i in range(2915)]+
             [('audit',2915),('put',2915),('seal',2915)],['close','account','commit'])
    sequence('observer',['source_history','isolation','projection'],['isolation','one_transfer'],
             ['check_withdrawal','account','check_archive'])
    sequence('vault',[],['one_write_readback','withdraw_first'],['archive_once'])
    # Intentionally outside any usable request namespace. No service or acting peers.
    tag=sha(b'pc-only')
    form=dict(version='CG_DEV_ONLY_2',role='offline',op='paper',pid=1,scope={},nonce=tag,body={})
    raw=m.wire(form)
    args=(raw,'offline','paper',1,{})
    pair('replay',m.decode,args+(set(),),args+({tag},))
    pair('framing',m.decode,args+(set(),),(raw+b' ',)+args[1:]+(set(),))
    pair('eof',m.packet_ok,(b'x',[],0),(b'',[],0))
    pair('truncation',m.packet_ok,(b'x',[],0),(b'x',[],1))
    pair('ancillary',m.packet_ok,(b'x',[],0),(b'x',[1],0))
    pair('budget',m.packet_ok,(b'x'*32768,[],0),(b'x'*32769,[],0))
    pair('ordinal',m.stage_body,(tag,2,dict(entry=tag,ordinal=2)),(tag,2,dict(entry=tag,ordinal=3)))
    note=dict(entry='paper',pid=None,identity=[1,2,3,4,5],creates=1,readbacks=1,
              written=tag,readback=tag,handles_closed=True)
    pair('read count',m.one_read,(note,'paper',None,tag),(dict(note,readbacks=2),'paper',None,tag))
    pair('read digest',m.one_read,(note,'paper',None,tag),(dict(note,readback=sha(b'x')),'paper',None,tag))
    hold=dict(entry='paper',pid=None,identity=note['identity'],blocked=True,handles_closed=True,no_regrant=True)
    rest=('paper',None,note['identity'])
    pair('regrant',m.excluded,(hold,)+rest,(dict(hold,no_regrant=False),)+rest)
    pair('open handle',m.excluded,(hold,)+rest,(dict(hold,handles_closed=False),)+rest)
    pair('exit',m.closed_row,('paper',None,dict(entry='paper',pid=None,exit=0)),
         ('paper',None,dict(entry='paper',pid=None,exit=1)))
    path=rec/'append.bin'
    with path.open('xb+',buffering=0) as stream:
        m.append_sync(stream.fileno(),b'first\n')
        m.append_sync(stream.fileno(),b'second\n')
    pair('journal bytes',m.same,(path.read_bytes().hex(),b'first\nsecond\n'.hex()),
         (path.read_bytes().hex(),b'first\nseconD\n'.hex()))
    # Only test control flow on the frozen code. No domain callbacks are invoked.
    tree=ast.parse(source)
    defs={n.name:n for n in ast.walk(tree) if isinstance(n,ast.FunctionDef)}
    def ordered(name,items):
        seq=sorted((n.lineno,ast.unparse(n.func)) for n in ast.walk(defs[name]) if isinstance(n,ast.Call))
        seen=[key for _,key in seq if key in items]
        altered=list(items)
        altered[-1]='absent'
        pair(name+' order',m.same,(seen,items),(seen,altered))
    ordered('vault',['self.site.lease','one_read','self.site.exclude','excluded','self.move',
                     'self.site.confirm_move','self.lock','self.move','self.site.confirm_archive'])
    ordered('session',['receive','decode','site.active','dispatch','site.publish',
                       'sockets[side].send','site.closed'])
    ordered('serve',['site.arm','Ledger','session','site.finish','site.hold'])
    for row in inputs:
        if row.startswith('>'):
            check(row,re.findall(r'\b(rm|mv|del|rmdir|Remove-Item|Move-Item|Stop-Process)\b',row,re.I),[])
    for name,code in [('service',source),('check',Path(__file__).read_bytes())]:
        calls=sorted({ast.unparse(n.func) for n in ast.walk(ast.parse(code)) if isinstance(n,ast.Call)})
        print(name,'direct calls',calls,file=out)
        check(name+' destructive direct calls',[c for c in calls if re.search(
            r'\b(unlink|rmtree|rename|remove|replace|kill|chmod|chown|truncate)\b',c)],[])
    print('PC only. No running domain, identity, grant, protected operation or operational receipt.',file=out)
