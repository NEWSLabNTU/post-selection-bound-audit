"""HP07 only. The coordinator receives a verified event from the existing 241 parent.
No study paths, registry re-entry, self-declared receipt, or issuer in the guest."""
import os, time, hashlib, resource, sys
from types import ModuleType

OWNER='aaa216b6e4dc8b6c129a557554d48b14fc43b9cf1c7a064c81ac0c8992d6a11d'
PINS={'registry24':'74c176a1f374d8a81100a4c7181200188acecf70e782ca3c611d8fbedea9cac3',
      'host24_r2':'3b09f811103fd1231a99b3ddd2e9178075c727eff16beaaa37e50b6cd7a0c1d3',
      'prepare24_split':'b6cfad06422b48c5409f44ac9dc53d768622fcecf260944c0b5194cc7acb80ff',
      'split24':'c37edea1a79c7a92766f63961beee75d7a248f5ac1f324a6320412ecf1346ff6',
      'bound24_r2':'a69755258250571ad2c844eee452f323c5941d00f5e6db20eb5e6d85cc077c28'}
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
    need(lease.confirmed('HP07-a01',OWNER,site.release_pin,schedule.sha256) is True)
    need(schedule.assigned==site.run=='HP07-a01' and schedule.uninterrupted is True)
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
