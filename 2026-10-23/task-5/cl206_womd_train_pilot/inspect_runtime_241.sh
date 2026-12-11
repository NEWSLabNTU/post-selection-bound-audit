nvidia-smi
set -eu
export CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1
python3 -B - <<'PY'
import pathlib,json,hashlib,base64
p=pathlib.Path('/mnt/evo/thsxw/womd_train/pilot')
if (p/'raw_verification.json').exists(): print('RAW_RESULT', (p/'raw_verification.json').read_text())
root=pathlib.Path('/mnt/evo/thsxw/unitraj_av2_v1/isolation/task_E_read_acceptance_v0_10/source/UniTraj_dea7c744_worker_patch')
for path in [root/'unitraj/datasets/base_dataset.py',root/'unitraj/configs/config.yaml',root/'unitraj/configs/method/autobot.yaml',pathlib.Path('/home/thsxw/unitraj_formal/code/task_CL129_formal_s20261008/entry_samples.py')]:
    b=path.read_bytes(); print('SOURCE_JSON',json.dumps(dict(path=str(path),sha256=hashlib.sha256(b).hexdigest(),base64=base64.b64encode(b).decode())))
site=pathlib.Path('/mnt/evo/thsxw/womd_probe/env_stage0_py39_plan2/lib/python3.9/site-packages')
for path in sorted(site.glob('scenarionet*.dist-info/direct_url.json')): print('SCENARIONET_INSTALL',path.read_text())
for path in [site/'scenarionet/converter/utils.py',site/'scenarionet/converter/waymo/utils.py',site/'metadrive/scenario/scenario_description.py']:
    if path.exists():
        lines=path.read_text().splitlines(); print('CONVERTER_SOURCE',str(path),hashlib.sha256(path.read_bytes()).hexdigest())
        for i,l in enumerate(lines):
            if 'update_summaries' in l or 'def save' in l:
                print('\n'.join('%d: %s'%(j+1,lines[j]) for j in range(max(0,i-4),min(len(lines),i+25))))
PY
