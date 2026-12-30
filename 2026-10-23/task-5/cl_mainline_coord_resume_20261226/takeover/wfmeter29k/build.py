"""PC renderer. Exact fixed scope. Never connects to a host."""
from pathlib import Path
import hashlib
B=Path(__file__).resolve().parent
SITE=Path('cl1328_wf_origin/p12_29h/fit_h/29i/29k')
def sha(b):return hashlib.sha256(b).hexdigest()
def read(p,h):
 data=p.read_bytes()
 if sha(data)!=h:raise ValueError(p.name)
 return data.decode('ascii')
def make():
 old=read(B.parent/'abmeter29k/r4/meter.in','565cdb36866b1b346f117edaa0a18f44995f5becdc20b66354de746023570406')
 worker='74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577'
 runtime='e7c04c383dfe1503ca6dfeb24529d1290af8b709107ea5b17d00416343579a3e'
 stage='91d6144546573582bc5edbd9e3b80b4b0f60d1f78f42206e7792e98e4b384299'
 read(SITE/'worker_wf_k.py',worker)
 listing=read(SITE/'WF_29K_RUNTIME.tsv',runtime).splitlines()
 rows=read(SITE/'WF_29K_STAGE.tsv',stage).splitlines()
 assert len(rows)==33 and len(listing)==32
 assert [r.split('\t')[1:] for r in rows[1:-1]]==[r.split('\t') for r in listing[1:]]
 assert rows[-1].split('\t')[1:]==[(SITE/'WF_29K_RUNTIME.tsv').as_posix(),runtime]
 assert rows[-2].split('\t')[1:]==[(SITE/'worker_wf_k.py').as_posix(),worker]
 def section(a,b):return old[old.index('def '+a+'('):old.index('def '+b+'(')]
 p=(B/'wf.in').read_text(encoding='ascii')
 head,p=p.split('### python ###\n')
 p=p.replace('__PINS__',repr((worker,runtime,stage)))
 common,launch=p.split('### launch ###\n')
 common=common.replace('### util ###',section('need','save')+section('get','running')+section('inspect_end','status'))
 launch=launch.replace('### save ###',section('save','get'))
 poll=common+'\nexit_code(status)\n'
 start=common+launch+'\nexit_code(start)\n'
 for script in (poll,start):compile(script,'wf','exec')
 return {n:(head+c+'WF_ADMIN\n').encode('ascii') for n,c in [('start.sh',start),('status.sh',poll)]}
if __name__=='__main__':
 for name,raw in make().items():
  p=B/name
  with p.open('xb') as f:f.write(raw)
  assert p.read_bytes()==raw
  print(name,len(raw),sha(raw))
