"""Run the aggregate-mask projection on 118 and save this invocation's local receipt."""
import base64
import datetime
import hashlib
import importlib.util
import json
import subprocess
from pathlib import Path

root = Path(__file__).resolve().parent
t5 = root.parents[2]
transport_file = t5/'cl820_labdrive_loader/exec/transport.py'
spec = importlib.util.spec_from_file_location('cl820_transport', transport_file)
transport = importlib.util.module_from_spec(spec)
spec.loader.exec_module(transport)
source = (root/'training_masks_118.py').read_bytes()
schema = (root.parent/'densetnt/executor/records/scenario_descriptor_set.pb').read_bytes()
clock = lambda: datetime.datetime.now().astimezone().isoformat(timespec='seconds')
receipt = root/('census118_'+datetime.datetime.now().strftime('%Y%m%d_%H%M%S'))
receipt.mkdir()
start = clock()
with (receipt/'card.txt').open('xb') as status:
    subprocess.run(transport.ssh('118',['nvidia-smi']), stdout=status, stderr=subprocess.STDOUT, check=True)
command = ['nice','-n','5','/home/thsxw/cl820/cl823/venv/bin/python','-I','-B','-',base64.b64encode(schema).decode('ascii')]
with (receipt/'stdout.txt').open('xb') as stdout, (receipt/'stderr.txt').open('xb') as stderr:
    result = subprocess.run(transport.ssh('118',command), input=source, stdout=stdout, stderr=stderr)
meta = dict(rc=result.returncode, start=start, end=clock(), input_sha256=hashlib.sha256(source).hexdigest(),
            schema_sha256=hashlib.sha256(schema).hexdigest(), transport_sha256=hashlib.sha256(transport_file.read_bytes()).hexdigest())
for name in ['stdout','stderr']:
    meta[name+'_sha256']=hashlib.sha256((receipt/(name+'.txt')).read_bytes()).hexdigest()
(receipt/'meta.json').write_text(json.dumps(meta, indent=2)+'\n')
print(json.dumps(meta), flush=True)
raise SystemExit(result.returncode)
