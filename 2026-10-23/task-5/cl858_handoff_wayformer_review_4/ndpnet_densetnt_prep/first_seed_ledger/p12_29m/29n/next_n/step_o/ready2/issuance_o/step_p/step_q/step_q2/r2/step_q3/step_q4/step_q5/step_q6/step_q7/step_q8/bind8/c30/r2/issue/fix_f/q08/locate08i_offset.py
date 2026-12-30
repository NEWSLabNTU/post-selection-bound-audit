"""Read-only classification. No call to the wrapper or target."""
import sys,json,hashlib,types
from pathlib import Path
def check(ok):
    if not ok:raise ValueError
def read(f,pin):
    check(f.resolve(strict=True)==f and f.stat().st_nlink==1)
    b=f.read_bytes()
    check(hashlib.sha256(b).hexdigest()==pin)
    return b
def diagnosis():
    top=Path(json.load(sys.stdin))
    w=top/'ssh_log.py'
    data=read(w,'a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2')
    m=types.ModuleType('bound_admin')
    m.__file__=str(w)
    exec(compile(data,str(w),'exec',dont_inherit=True),vars(m))
    check(m.LOG==top/'ssh_log' and not list(m.LOG.iterdir()))
    mark=json.loads((top/'P12_ND_29Q08.consumed').read_bytes())
    check(mark[2:5]==['P12_ND_29Q08','P12_ND_29Q_AUDIT08',1])
    text=read(top/'request.sh',mark[8]).decode('utf8','replace')
    print('host_allowed','10.4.42.241' in m.HOSTS)
    print('denied_word',bool(m.DENY.search(text)))
    print('removal_refusal',any(not all(any(t.startswith(p) for p in m.ALLOWED_RM) for t in r.split()[1:] if not t.startswith('-')) for r in m.RM.findall(text)))
    import ast
    here=Path(__file__).resolve().parent
    p=types.ModuleType("binder")
    p.__file__=str(here/'pack08i.py')
    exec(compile(read(Path(p.__file__),'0dd0026ce2ac8bb4830605956cbf29813d5a835c33887e0b469af7a4173bb295'),p.__file__,'exec',dont_inherit=True),vars(p))
    check(mark[6]=='e24b7bd8c66f10de0bd0894f9c21e6ff8acfc459dc051b5d9117cabd88a6e49f')
    check(read(top/'command.guard',mark[8])==text.encode())
    src,sw,pins=p.original()
    key='side/worker_q3.py'
    raw=sw[key]
    tree=ast.parse(raw)
    assignment,=[node for node in tree.body if isinstance(node,ast.Assign) and node.targets[0].id=='BLOCK']
    check(assignment.lineno==10 and assignment.end_lineno==14 and assignment.value.func.id=='frozenset')
    literals=[n for n in ast.walk(assignment) if isinstance(n,ast.Constant) and n.lineno==11 and isinstance(n.value,str)]
    check(all(isinstance(n,ast.Constant) for n in assignment.value.args[0].elts))
    check(any(isinstance(n,ast.If) and n.lineno==39 and n.body[0].lineno==40 and isinstance(n.body[0],ast.Return) and n.body[0].value.elts[0].value=='block' for n in ast.walk(tree)))
    tail='    result=run(values,'+ascii(sw)+','+ascii(pins)+')'
    check(text.count(tail)==1 and text.count(ascii(raw))==1)
    start=text.index(ascii(raw))
    found=list(m.DENY.finditer(text))
    check(found)
    regions=set()
    for n in literals:
        a=n.value
        part=raw.splitlines()[10][n.col_offset:n.end_col_offset]
        check(ast.literal_eval(part.decode())==a)
        for m0 in m.DENY.finditer(a):
            # A full BLOCK literal is unique. Its unbounded prefix also occurs in a longer name.
            prefix=ascii(raw)
            check(len(list(m.DENY.finditer(prefix)))==1)
            offset=sum(map(len,raw.splitlines(True)[:10]))+n.col_offset+1
            leading=ascii(raw[:offset])[:-1]
            check(prefix.startswith(leading))
            loc=start+len(leading)
            check(text[loc:loc+len(a)]==a)
            regions.add((loc+m0.start(),loc+m0.end()))
    print('wrapper checks all occurrences in request')
    print('BLOCK event literal only',set(v.span() for v in found)==regions)
    print('hits outside verified worker literal',any(v.span() not in regions for v in found))
    print('hits outside worker image',any(not(start<=v.start()<start+len(ascii(raw))) for v in found))
    print('log_empty',not list(m.LOG.iterdir()))
if __name__=='__main__':
    try:diagnosis()
    except BaseException as e:
        print('diagnosis stopped',type(e).__name__)
        sys.exit(1)
