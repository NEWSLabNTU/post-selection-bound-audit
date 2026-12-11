nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
nice -n 19 /mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/bin/python -B - <<'PY'
import base64,hashlib,importlib.metadata,json,pathlib,sys
code=pathlib.Path('/home/thsxw/cl131/cl196_womd_stage0')
names=['supp01_plan1_started.txt','supp01_plan1_tensorflow.log','supp01_plan1_scenarionet.log','supp01_plan1_acceptance.log','supp01_plan1_freeze.txt',
       'supp01_plan2_started.txt','supp01_plan2_conda.log','supp01_plan2_tensorflow.log','supp01_plan2_scenarionet.log','supp01_plan2_acceptance.log','supp01_plan2_freeze.txt',
       'supp01_proto_started.txt','supp01_proto_install.log','supp01_proto_compile.log','pip_freeze_supp01_final.txt','compiled_proto/causal_labels.proto','compiled_proto/causal_labels_pb2.py']
for name in names:
    data=(code/name).read_bytes()
    print('ENV_FILE_JSON '+json.dumps(dict(name=name,sha256=hashlib.sha256(data).hexdigest(),base64=base64.b64encode(data).decode())))
metadata=dict(python=sys.version,packages={name:importlib.metadata.version(name) for name in ['tensorflow-cpu','protobuf','numpy','scenarionet','metadrive-simulator','grpcio-tools']},
              scenarionet_direct_url=json.loads(importlib.metadata.distribution('scenarionet').read_text('direct_url.json')))
assert metadata['scenarionet_direct_url']['vcs_info']['commit_id']=='d4acdb5f5a844744fc85cb2dc3880d7d4a6eb170'
print('ENV_METADATA_JSON '+json.dumps(metadata))
PY
