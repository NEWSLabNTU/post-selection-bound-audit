"""Prepare and check future authority bytes without materializing active authority."""
from pathlib import Path
import datetime,hashlib,json,sys
R=Path(__file__).resolve().parent;T=R.parents[1]
S=T/'cl286_noise_controls_execution/c849/s9_ack_contract_01'
sys.dont_write_bytecode=True
from activate_authorization import activated_bytes,within
p=json.loads((R/'AUTHORIZATION_S10_PENDING.json').read_bytes());body=activated_bytes(p);digest=hashlib.sha256(body).hexdigest()
sys.path.insert(0,str(S));import driver_contract as d
class Future:
    def is_file(self):return True
orig_sha,orig_obj=d.sha,d.obj
d.sha=lambda path:digest if isinstance(path,Future) else orig_sha(path)
d.obj=lambda path:json.loads(body) if isinstance(path,Future) else orig_obj(path)
now=datetime.datetime.now(datetime.timezone.utc)
approved=d.authority(Future(),digest,S/'LOCAL_CONTINUATION_S9.json',now)
assert p['approved'] is False and approved['expires_at_utc']==p['expires_at_utc']
end=datetime.datetime.fromisoformat(p['expires_at_utc'])
within(p,end-datetime.timedelta(microseconds=1))
try:within(p,end)
except ValueError as e:assert str(e)=='original window closed'
else:raise AssertionError('expiry accepted')
assert not (R/'AUTHORIZATION_S10_ACTIVE.json').exists()
absent=['future_ssh_records','future_records']
assert all(not (S/x).exists() for x in absent)
for case in ['F4b','F4c','F4d','F4e','F4old']:
    assert not (T/'cl286_noise_controls_execution'/('c849'+case)).exists()
with (R/'AUTHORIZATION_ACTIVATED_SHA256.txt').open('x',encoding='ascii') as f:f.write(digest+'\n')
result=dict(passed=True,pending_approved=p['approved'],active_file_created=False,authority_validated_at_utc=now.isoformat(),activated_sha256=digest,original_expiry=p['expires_at_utc'],exact_expiry_rejected=True,new_wrapper_destinations_absent=absent,local_case_roots_absent=['F4b','F4c','F4d','F4e','F4old'],source_sha256={n:hashlib.sha256((R/n).read_bytes()).hexdigest() for n in ['AUTHORIZATION_S10_PENDING.json','activate_authorization.py']})
with (R/'AUTHORIZATION_CHECKS.json').open('x',encoding='utf8') as f:json.dump(result,f,indent=2)
print(json.dumps(result))
