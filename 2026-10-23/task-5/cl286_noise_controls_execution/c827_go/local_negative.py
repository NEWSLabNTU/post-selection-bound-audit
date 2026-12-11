"""Falsify the F3 witness checker locally without code or data from a real run."""
from copy import deepcopy
from verify_f3 import verify
from pathlib import Path
import json
identity=dict(run_id='truth_run_01',freeze_sha256='f',bindings_sha256='b',mode='truth')
payload=dict(child_exitcode=1,role='A1',status='completed')
env=dict(identity,payload_sha256='A',payload=payload)
exchange=dict(identity=identity,generation=1,existed_before=False,acknowledged={'number':1},received_sha256='A',published_sha256='A')
initial=dict(launch=dict(identity,request='first'), terminal=dict(identity,generation=1,status='ack_timeout'),first=exchange,receipt=env,actual=payload,actual_sha256='A',spawn=[{'role':'A1'}])
completed=dict(launch2=dict(identity,request='next'),terminal2=dict(identity,generation=2,status='completed'),replay=dict(generation=2,role='A1',run_id=identity['run_id']),second=dict(exchange,generation=2,existed_before=True),receipt=env,actual=payload,actual_sha256='A',spawn=[{'role':'A1'}])
assert verify(initial,completed)=='A'
checked=[]
for key, section, field, bad in [
        ('generation','terminal2','generation',1),('branch','replay','generation',1),
        ('rebuild','second','received_sha256','B'),('previous_envelope','second','existed_before',False),
        ('exit','actual','child_exitcode',None),('duplicate_spawn',None,'spawn',[{'role':'A1'},{'role':'A1'}])]:
    after=deepcopy(completed)
    mutate=after if section is None else after[section]
    if bad is None:del mutate[field]
    else:mutate[field]=bad
    try:verify(initial,after)
    except (KeyError,AssertionError):checked.append(key)
    else:raise AssertionError(key)
print(json.dumps(dict(positive=True,rejected=checked)))
