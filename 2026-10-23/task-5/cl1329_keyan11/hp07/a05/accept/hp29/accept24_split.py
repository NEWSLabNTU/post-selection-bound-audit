"""HP07 only. The coordinator receives a verified event from the existing 241 parent.
No study paths, registry re-entry, self-declared receipt, or issuer in the guest."""
import os, time, hashlib, resource, sys
from types import ModuleType

OWNER='aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d'
PINS={'registry24':'fd22ecf02f87c84588d431d4042f89098ba5670ee0a2b82a0f6da8b1c6d460ee',
      'host24_r2':'108ae4d02ea97ba3aee702829ab3a7257da24f6795fb6df3d8508e458f25d35a',
      'prepare24_split':'b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff',
      'split24':'64298a7cba3ce354ba66c353165f76794afc8cf0cded2c4316c4763ca5f8d903',
      'bound24_r2':'5480fd24118e536b7c0e8cb1b6aa7a6bd01fa2dc956eab06dccc8fd6ec6cd62a'}
def need(v):
    if not v:raise RuntimeError('HP07 HOLD')
def digest(data):return hashlib.sha256(data).hexdigest()
def receive(assets,site,schedule,originals,lease):
    # Verified in-process event only. Caller authenticates the original records,
    # the orchestration code and this release. No synthetic live facts.
    need(sys.flags.isolated and sys.dont_write_bytecode and __debug__)
    resource.setrlimit(resource.RLIMIT_CORE,(0,0))
    os.umask(0o077)
    need({k:digest(v) for k,v in assets.items()}==PINS)
    need(digest(originals['owner'])==OWNER)
    need(digest(originals['site'])==site.release_pin and digest(originals['schedule'])==schedule.sha256)
    need(lease.parent==os.getpid() and lease.authority=='01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
    need(lease.confirmed('HP07-a05',OWNER,site.release_pin,schedule.sha256) is True)
    need(schedule.assigned==site.run=='HP07-a05' and schedule.uninterrupted is True)
    need(schedule.start_ns<=time.time_ns() and not site.compute_pids)
    until=min(site.valid_until_ns,schedule.end_ns,lease.until_ns)
    need(time.time_ns()+schedule.full_run_ns<=until)
    def load(key):
        m=ModuleType(key)
        exec(compile(assets[key],key+'.py','exec',dont_inherit=True),vars(m))
        return m
    host=load('host24_r2')
    bundle=assets['bound24_r2']
    plan=host.Bound(bundle).assets['PLAN.tsv']
    registry=load('registry24').Registry(plan,site.release_pin,schedule.sha256,until)
    record,assessment=load('prepare24_split').prepare(host,bundle,registry,site,schedule)
    result=load('split24').execute(host,registry,record,assessment,bundle)
    need(registry.phase=='accounted' and result['state']=='ACCOUNTED_ONLY')
    return result,digest(registry.records['close'])
