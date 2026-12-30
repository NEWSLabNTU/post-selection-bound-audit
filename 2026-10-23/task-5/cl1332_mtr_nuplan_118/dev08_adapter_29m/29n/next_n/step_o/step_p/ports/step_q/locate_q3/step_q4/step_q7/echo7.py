# Local diagnosis. The original wrapper and the issued command are not invoked.
from pathlib import Path
import hashlib,sys,ast
from types import SimpleNamespace
S=Path(__file__).resolve()
W=S.parent
def digest(b):return hashlib.sha256(b).hexdigest()
with (W/'records'/'echo7_raw.txt').open('x',encoding='utf8') as trace:
    def log(*a):print(*a,file=trace,flush=True)
    def eq(k,x,y):
        log(k,"observed=",x,"expected=",y)
        if x!=y:raise ValueError(k)
    eq('before',digest(S.read_bytes()),sys.argv[1])
    try:
        wrap=(W.parents[10]/'cl131_post_seed2_tools/phase_b/ssh_log.py').read_bytes()
        eq('wrapper',digest(wrap),'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
        tree=ast.parse(wrap)
        body=next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='main').body
        selected=[n for n in body if n.lineno in (57,58)]
        eq('exact statements',[(n.lineno,n.end_lineno,type(n).__name__) for n in selected],
           [(57,57,'Expr'),(57,57,'Expr'),(58,58,'Expr')])
        for n in selected:log('ORIGINAL',n.lineno,ast.get_source_segment(wrap.decode(),n))
        log('PLATFORM',sys.platform,sys.executable,sys.stdout.encoding,sys.stdout.isatty())
        log('RAW line 49',wrap.decode().splitlines()[48])
        log('RAW line 53',wrap.decode().splitlines()[52])
        for b in (b'{}\n',b'{}\r\n'):
            log('SYNTHETIC pre-write',b.hex(),repr(b))
            ns=dict(sys=sys,so=b,se=b'',n=1,a=SimpleNamespace(host='10.4.42.241'),rc=0)
            exec(compile(ast.Module(body=selected,type_ignores=[]),'<stdout_only>','exec'),ns)
            sys.stdout.flush()
    finally:
        eq('after',digest(S.read_bytes()),sys.argv[1])
