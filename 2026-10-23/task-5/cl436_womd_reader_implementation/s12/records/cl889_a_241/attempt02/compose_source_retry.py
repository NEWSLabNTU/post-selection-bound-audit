"""Compose one fresh deployment plus the bound retry of the same source stage."""
import hashlib
from pathlib import Path

here = Path(__file__).resolve().parent
deploy = (here / 'DEPLOY_CL889_241_02.sh').read_bytes()
prior_source = (here.parent / 'STAGE_SOURCE_CL889_241.sh').read_bytes()
if hashlib.sha256(deploy).hexdigest() != 'e4d11ca586b26a9c309135c4bbfd7df81cf6894ea785ae29d4efa720e1332fd7':
    raise ValueError('deployment request')
if hashlib.sha256(prior_source).hexdigest() != '85ac5771b46b5fa0fb8511e26bbbfe484cafa8a668932359828ca7a0151b7332':
    raise ValueError('prior source request')
source = prior_source.decode('ascii').replace('/mnt/evo/thsxw/cl436_a_dev35', '/mnt/evo/thsxw/cl436_a_dev35_02')
source = source.replace("'b4ce7e7a4b13aef6cb9a7eee37aeab16928d30428f145b54ff97edc1bc3891ea'", "os.environ['CL889_DEPLOY_SHA']")
source = source.replace('"$2/tools/exec/prepare_a.py"', '"$2/tools/exec/prepare_a_cl889.py"')
prefix = '''CL889_DEPLOY_SHA=$(sha256sum -- /mnt/evo/thsxw/cl436_a_dev35_02/bindings/DEPLOY_RECEIPT.json)
export CL889_DEPLOY_SHA="${CL889_DEPLOY_SHA%% *}"
'''
out = here / 'DEPLOY_AND_STAGE_CL889_02.sh'
with out.open('xb') as w:
    w.write(deploy + prefix.encode('ascii') + source.encode('ascii'))
print(hashlib.sha256(out.read_bytes()).hexdigest())
