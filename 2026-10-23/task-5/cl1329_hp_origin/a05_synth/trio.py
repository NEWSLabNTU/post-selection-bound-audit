"""Isolated synthetic-only test. No import of a registration or dispatch entry point."""
import os,sys,json,hashlib,socket,traceback
from pathlib import Path
from types import SimpleNamespace as NS
root=Path(sys.argv[1])
sys.path[:0]=[str(root),str(root/'combo05.zip')]
import hp07_fd as fd
raw=(root/'synthetic.json').read_bytes()
r=json.loads(raw)
fd.bind_synthetic(r)
fd.attach(os.dup(0),r,hashlib.sha256(raw).hexdigest())
os.close(0)
os.open('/dev/null',os.O_RDONLY)
import combo05 as c
from cl131 import common as com, model_adapter as ma
from cl1307_hp_heldout import sources,weights
from cl1307_keyan10.hp import controller,ledger
from cl1307_keyan10.hp.receipt import wire
assert c.GRANT==ledger.GRANT==r['grant'] and r['run']==sources.RUN=='SYNTHETIC_ONLY'
assert not any(os.path.exists(row[2]) for row in r['objects'] if row[0]=='pair')
for seed,row in zip(c.SEEDS,r['objects'][15:]):
 assert row[1]=='weight_'+str(seed)
 weights.PINS[seed]['checkpoint_sha256']=row[3]
assert c.SEEDS==fd.SEEDS
H=c.digest
def checks(plans):
 return [H(c.transport.encode(p[3])) for p in plans]
def work(site,seed,remote):
 try:
  ws,a=site.pack.inputs
  plans=c.preflight(seed,ws,a)
  site.report_cpu_match_and_block(seed,c.ROSTER,checks(plans))
  pin=ledger.pin(seed)
  header=dict(run_id='SYNTHETIC_ONLY',global_step=0,epoch_completed=100,checkpoint_sha256=pin.checkpoint_sha256,
              config_fingerprint=pin.config_fingerprint,autobot_sha256=ma.AUTOBOT_SHA256,matmul_precision='highest',deterministic=True)
  ad=weights.load(site,NS(MA=ma,COM=com),pin,header)
  assert site.attest_runtime(seed,ad)
  print('strict synthetic weights.load / GPU before',seed,flush=True)
  keys={w.key:p[1] for w,p in zip(ws,plans)}
  dest=c.receipt.Restricted(site.fd,seed,c.GRANT,ws,keys)
  red=c.reducer.Reducer(seed,c.ROSTER,dest)
  sink=c.observe.Stream(red)
  extra=c.policy.execute(c.m,ad,seed,ws,a,plans,sink,c.ACT.ridge)
  expected=[156,3,156,extra]
  assert sink.count==expected and ad.items==318+extra
  red.finish(expected)
  assert site.verify_frozen_runtime(seed,ad) and site.record_model_completion(seed,ad.identity,ad.calls,ad.items)
  terminal=c.transport.send(remote,seed,c.ROSTER,c.GRANT,sink.paths)
  site.seal_child_summary(seed,terminal,expected,red)
  print('verified paired counts',seed,expected,'forward calls',ad.calls,'items',ad.items,flush=True)
 except BaseException:
  traceback.print_exc()
  raise
def main():
 site=controller.Site(r,root,{k:H((root/k).read_bytes()) for k in ['trio.py','combo05.zip','hp07_fd.py']})
 site.fd=os.open(fd.BASE,os.O_RDONLY|os.O_DIRECTORY)
 site.domain=fd.BASE
 site.gpu={'minimum':27<<30}
 site.counter=ledger.Counter(site.fd)
 io1=sources.Once(site,com,'H')
 for phase,item,path,sha,n in r['objects'][:15]:
  assert io1.read(item,path,sha)==('SYNTHETIC-ONLY-'+item[9:]).encode()
 data={};expected={};paths={}
 try:
  for seed in c.SEEDS:
   ws,a=c.make_inputs(seed)
   expected[seed]=checks(c.preflight(seed,ws,a))
   data[seed],remote=socket.socketpair()
   site.register_pair(seed,data[seed],remote)
   with remote:site.start_projected_cpu(work,seed,remote,NS(authorised_roster=c.ROSTER,inputs=(ws,a)))
  for seed,task in site.tasks.items():
   assert task.preflight_result().h_trajectory_digests==expected[seed] and site.cpu_only_since_start(task.ref)
  assert site.confirm_all_three_historical_checks() and site.device_clear()
  site.ready=True
  print('synthetic three forked CPU checks closed before GPU',flush=True)
  for seed,task in site.tasks.items():
   task.authorize_device_once()
   with data[seed] as link:received,digest=c.transport.receive(link,seed,c.ROSTER,c.GRANT,dict(zip([w for w,_,_ in c.ROSTER],expected[seed])))
   assert task.reconcile_terminal(digest,0)
   paths.update(received)
  assert site.original_exits_and_eof_bound(c.SEEDS) and site.counters_reconciled()
  reports=c.observe.aggregate(paths,c.ROSTER,list(c.ROSTER))
  assert len(reports)==6 and site.commit_restricted_summary_only(reports)
  print('transport, reducer, terminal, aggregate PASS',len(paths),len(reports),[i['exit'] for i in site.completed.values()],flush=True)
 finally:
  site.stop()
  fd.control.close()
main()
