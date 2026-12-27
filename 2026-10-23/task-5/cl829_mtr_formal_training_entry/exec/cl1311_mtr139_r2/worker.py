"""One fresh interpreter per phase. No external paths or unbound worker mode."""
import os,sys,importlib
from pathlib import Path
from site139 import Site,base,CODE,stop_check
from pair139 import A,B,FILES,INPUT,need,four,read,digest,encode,create,bind,produce,original_readback
from placement import Layout
from evidence import sha_file

def run(s,role,phase):
    site=Site(s,role)
    top=base(s)
    start=site.start
    root=Layout(start['site']['plan']['paths'])
    runtime=A if s=='07' else B
    need(os.getppid()==start['parent'] and Path.cwd()==runtime)
    need(role in ('formal','certificate') and phase in ('produce','original_readback'))
    key=role+'_'+phase
    task=read(top/(key+'.task'))
    need(task==dict(parent=os.getppid(),stage=key,start=sha_file(top/'START.json')))
    sys.path.insert(1,str(runtime))
    prod=importlib.import_module('production_s'+s)
    need(Path(prod.__file__)==runtime/('production_s'+s+'.py'))
    bindings=(CODE/'BINDINGS.tsv').read_bytes()
    if phase=='produce':
        formal=read(top/'formal.json')['pins'] if role=='certificate' else None
        produce(site,s,role,prod,bindings,root,formal)
        pins={f:sha_file(root/role/f) for f in FILES[:3]}
    else:
        bind(site,s,role,prod,bindings)
        prev=read(top/(role+'_produce.done'))
        need(prev['pins']=={f:sha_file(root/role/f) for f in FILES[:3]})
        pins=original_readback(prod,root,role)
        need(all(pins[k]==v for k,v in prev['pins'].items()))
    stop_check(s)
    create(top/(key+'.done'),encode(dict(task=task,pid=os.getpid(),pins=pins,environment=site.environment_digest(s),
        runtime_end=sha_file(root/role/'RUNTIME_END.json'))))
if __name__=='__main__':
    run(*sys.argv[1:])
