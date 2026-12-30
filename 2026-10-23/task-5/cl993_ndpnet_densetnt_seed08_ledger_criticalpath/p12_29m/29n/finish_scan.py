"""Independent 29N static annotation. No execution of the old files."""
import ast
import json
from pathlib import Path
from hashlib import sha256
D=Path(__file__).resolve().parent.parent/'numpy_init_01'

def check(k,g,w):
    print(k,'observed=',g,'expected=',w,flush=True)
    if g!=w:
        raise ValueError(k)

def blob(name,pin):
    b=(D/name).read_bytes()
    check(name,sha256(b).hexdigest(),pin)
    return b

scanner=blob('delta_scan.py','8b57dc6008b7ad5ce9297a03b24584f7e35526416000552d23c22621e2203ed9').decode('utf8')
before=blob('records/delta_scan.pre','d81a5bbc61158b59dc99fae22cf0e7370e26557f1b87d2b77d364b04bfde07b4')
failed=blob('records/delta_scan.post','cab01e733b2f3cc26772d85768b4f09122d0d683580638e6b7609f036613ec65').decode('utf8').splitlines()
log=json.loads(blob('records/visible.json','f5c826c39262f816be4713f55992ebc4f0f3d2f6e088fbe2bdf8f8032df448c2'))
check('previous cutoff',failed[28],'listing 8 observed= [] expected= []')
check('previous refusal',failed[32],"init_only.py external calls observed= [(51, 'start')] expected= []")
check('previous exit',failed[39],'exit observed=1 expected=0')
check('commands from previous cutoff',len(log['commands']),8)
check('static binding',sha256(scanner.split('for name,want')[1].split("    check(name+' external calls'")[0].encode()).hexdigest(),
      sha256(Path(__file__).read_text(encoding='utf8').split('\nfor name,want')[1].split('    # Preserve both')[0].encode()).hexdigest())
for name,want in [('init_only.py','bfe6b01c384c704c52b20a0a8e3350cf11649e308b9ba998d55ab3d93227727e'),('step0.py','cca126bc7cebc7997f1ba7a4daa797381c55a0eeafd020e9f4f609effad308eb')]:
    data=(D/name).read_bytes()
    check('source '+name,sha256(data).hexdigest(),want)
    root=ast.parse(data)
    direct=[]
    for node in ast.walk(root):
        if not isinstance(node,ast.Call):
            continue
        f=ast.unparse(node.func)
        if f.rsplit('.',1)[-1] in {'open','unlink','remove','rename','replace','rmtree','write_text',
             'write_bytes','rmdir','write','mkdir','chmod','chown','system','exec','eval','send',
             'socket','push','connect','Popen','run','spawn','start','import_module','kill','urlopen',
             'glob','rglob','iterdir','listdir','scandir','run_path','setprofile','addaudithook'}:
            direct.append((node.lineno,f,ast.unparse(node)))
        if f.endswith(('.read_bytes','.exists')):
            print(name,'named reads',node.lineno,f)
    print(name,'calls needing context',direct)
    # Preserve both the original hit and the original failed expectation.
    if name=='init_only.py':
        check('original match order and arguments',direct,
              [(51,'start','start()'),(45,'runpy.run_path',"runpy.run_path(str(SCRIPT), run_name='__main__')")])
        print('unchanged original test (remains rejected):',[(n,f) for n,f,s in direct if f!='runpy.run_path'],'vs []')
        fn,=[n for n in root.body if isinstance(n,ast.FunctionDef) and n.name=='start']
        check('unique declaration',(fn.lineno,len(fn.decorator_list),ast.unparse(fn.args)),(25,0,''))
        check('imports',[(a.name,a.asname) for n in ast.walk(root)
              if isinstance(n,(ast.Import,ast.ImportFrom)) for a in n.names],
              [('hashlib',None),('os',None),('Path',None),('runpy',None),('sys',None),('numpy.ma','ma')])
        check('candidate names',sorted((n.id,n.lineno,type(n.ctx).__name__) for n in ast.walk(root)
              if isinstance(n,ast.Name) and n.id in ('start','runpy')),
              [('runpy',45,'Load'),('start',51,'Load')])
        check('unique site',ast.unparse(root.body[-1]),"if __name__ == '__main__':\n    start()")
        check('target inside declared function',
              [(n.lineno,ast.unparse(n.func)) for n in ast.walk(fn) if isinstance(n,ast.Call)
              and ast.unparse(n.func)=='runpy.run_path'],[(45,'runpy.run_path')])
        print('51 start(): local function defined 25, no arguments, no alias, no external dispatch')
        print('45 runpy.run_path: original verifier called in process, origin checked separately')
        entry=[s for n,f,s in direct if f=='runpy.run_path']
        check('entry expression',entry,["runpy.run_path(str(SCRIPT), run_name='__main__')"])
        check('entry target',[ast.unparse(node.value) for node in root.body if isinstance(node,ast.Assign)
             and isinstance(node.targets[0],ast.Name) and node.targets[0].id=='SCRIPT'],["ORIGINAL / 'verify_m.py'"])
        check('entry pin',sha256((D.parent/'verify_m.py').read_bytes()).hexdigest(),'c3279501f6535ffe65fdb4d6b1e4e7d0bfb2b0a612d15e70c8c519c2226ba4e3')
    else:
        check(name+' external calls',[(n,f) for n,f,s in direct if f!='runpy.run_path'],[])
        check('no nested entry',direct,[])
check('role count',len(log['roles']),57)
for row in log['roles']:
    print(*row,sep='\t')
print(log['coverage'])
print('29N STATIC ANNOTATION COMPLETE; PREVIOUS SCAN REMAINS FAILED')
