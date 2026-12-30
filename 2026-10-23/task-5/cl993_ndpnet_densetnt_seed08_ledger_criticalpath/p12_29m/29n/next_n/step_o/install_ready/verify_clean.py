"""Only the new boundary. No deployment. No shell command run."""
from pathlib import Path
import ast,copy,sys,difflib,subprocess
P=Path(__file__).resolve().parent
O=P.parent
sys.path[:0]=[str(P),str(O)]
import build_clean as b
from verify_control_o import sample,t,e,ck,rejected,inert,get
from fixture_o import FS
def change(old,new):
    before=(O/old).read_text('utf8').splitlines()
    after=(P/new).read_text('utf8').splitlines()
    print('\n'.join(difflib.unified_diff(before,after,old,new,n=0,lineterm='')))
class Names(FS):
    def __init__(self):
        super().__init__()
        self.walk=[]
        self.late=False
    def listdir(self,fd):
        path=self.handles[fd][0]
        self.walk.append(path)
        assert path.startswith(self.home+'/') and len(self.walk)<=130
        names=[n.rsplit('/',1)[1] for n in self.nodes if n.rsplit('/',1)[0]==path]
        if self.late and len(self.walk)==130:names.append('late.py')
        return names
def main():
    change('control_o.py.in','control_clean.py.in')
    change('build_control_o.py','build_clean.py')
    v,(table,items)=inert(get())
    f=Names()
    with v['Tree'](f) as tree:
        sizes=v['spec'](table)
        tree.parents()
        tree.dirs(sizes,True)
        dirs={f.handles[d][0] for d in tree.d.values()}
        receipt=e.raw(dict(parent=list(tree.pkey),root=list(tree.keys['']),t5=list(tree.keys['t5']),
            files=56,directories=65,bytes=418877,manifest=v['TABLE'],state='SOFTWARE_READ_BACK'))+b'\n'
        for name,data in items:tree.create(name,data)
    f.writes.clear()
    a=sample()
    c=e.raw(a)
    cmd=b.render(receipt=receipt,receipt_pin=b.sha(receipt),install_pin='5abdb8d1329171b305f37c89b5bfae8b83ebe9fc5a13cfd4ffe2a05915f3e66b',
        control=c,control_pin=b.sha(c),python_pin=a['interpreter'],grant=a['grant'],generation=a['generation'],
        confirmed_row=('DenseTNT',86400,34359738368,t-100,t+500),now_ns=t)
    test=subprocess.run(['C:/Program Files/Git/bin/bash.exe','--noprofile','--norc','-n','-s'],input=cmd,capture_output=True)
    ck('syntax of changed command',(test.returncode,len(test.stdout),len(test.stderr)),(0,0,0))
    lead,body=cmd.split(b" -IBS - <<'DT29O_CONTROL'\n")
    defs,tail=body.split(b'\nraise SystemExit(control_main(PACKAGE))\nDT29O_CONTROL\n')
    ck('entry unchanged',lead.removesuffix(b.old.PYTHON.encode('ascii'))+tail==b.old.render(v['ROOT'],c,b.sha(c),a['interpreter'],t),True)
    q={'__name__':'probe'}
    exec(compile(ast.parse(defs,feature_version=(3,10)),'<definitions>','exec'),q)
    tab,out,ctrl,meta=map(bytes.fromhex,q['PACKAGE'])
    def apply(g):q['commit'](g,lambda:t,tab,out,ctrl,q['json'].loads(meta))
    good=copy.deepcopy(f)
    apply(good)
    ck('only declared directories twice',len(good.walk)==130 and set(good.walk[:65])==set(good.walk[65:])==dirs,True)
    ck('one control',len(good.writes),1)
    home=v['ROOT']
    for name,kind in [('root-extra',home.rsplit('/',1)[0]+'/late.so'),('top-level',home+'/shadow.py'),
                      ('compiled',home+'/'+v['REL']+'/__pycache__'),('sibling',home+'/'+v['REL']+'/meter.py'),
                      ('late',None)]:
        g=copy.deepcopy(f)
        if kind:g.add(kind,0o100600)
        else:g.late=True
        rejected(name,lambda:apply(g),'unexpected-entry')
        ck(name+' not opened, writes, handles',(kind not in g.reads,len(g.writes),len(g.handles)),(True,int(not kind),0))
    print('CLEAN TREE DELTA PASS')
if __name__=='__main__':main()
