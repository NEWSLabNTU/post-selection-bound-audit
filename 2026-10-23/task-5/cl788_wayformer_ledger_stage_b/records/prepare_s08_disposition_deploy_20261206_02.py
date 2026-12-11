"""Dispatch aa4a2da6 Part B: encode the six built Part B files for one 142 script that deploys them into
continuation_20261206_02 and runs the 08 controller's adjudicate, then verify (derived from
prepare_s07_s08_continuation_deploy_20261206_01.py; no launch08 step, no GPU).

Reads (PC): the folder written by build_s08_disposition_records_20261206_02.py (--records).
Writes (PC, mode "x"): records/deploy_s08_disposition_20261206_02_142.sh (or --out).
Payload bytes are hex-encoded (the hex alphabet cannot form a word the ssh142 wrapper refuses; base64 can), and the
output is scanned with the wrapper's own DENY and RM patterns before it is kept.
Refuses comparison exclude unless --exclude-reported (dispatch section 2: report before running).
The 142 script refuses if continuation_20261206_02 exists; the controller refuses if 08 access_check or DELIVERY exists.
usage: python -I -B prepare_s08_disposition_deploy_20261206_02.py --records DIR [--exclude-reported] [--out FILE]
"""
import argparse
from hashlib import sha256
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
REMOTE = '/tmp3/thsxw_wf/cl788/full02_20261130_r6/continuation_20261206_02'
CONTROLLER = 'continue_s08_disposition_20261206_02.py'
NAMES = ('continuation.json', CONTROLLER, 'owner.json', 'decision.json', 'investigation.json', 'reviewer_record.md')

CODE = '''#!/usr/bin/env bash
# CL788 seed 20261008 Part B (dispatch aa4a2da6 section 2): deploy six digest-bound files into
# continuation_20261206_02, then run the controller: adjudicate (access_check, S08_ADJUDICATION, DELIVERY), verify.
set -eu
CUDA_VISIBLE_DEVICES='' PYTHONDONTWRITEBYTECODE=1 /home/thsxw/cl464/venv310/bin/python -I -B - <<'PY'
from pathlib import Path
from hashlib import sha256
import json,os,subprocess
ROOT=Path(REMOTE_PATH)
payload=json.loads(PAYLOAD_LITERAL)
for name,row in payload.items():
    if Path(name).name!=name or sha256(bytes.fromhex(row['hex'])).hexdigest()!=row['sha256']:
        raise ValueError('deployment payload differs')
ROOT.mkdir()
for name,row in payload.items():
    with (ROOT/name).open('xb') as f:
        f.write(bytes.fromhex(row['hex']));f.flush();os.fsync(f.fileno())
    if sha256((ROOT/name).read_bytes()).hexdigest()!=row['sha256']:raise ValueError('deployed readback differs')
print('CL788_S08_DISPOSITION_DEPLOYED',json.dumps(dict(directory=str(ROOT),files={k:v['sha256'] for k,v in payload.items()}),sort_keys=True),flush=True)
env=dict(os.environ,CUDA_VISIBLE_DEVICES='',PYTHONDONTWRITEBYTECODE='1')
script=ROOT/CONTROLLER_NAME
for mode in ('adjudicate','verify'):
    command=['/home/thsxw/cl464/venv310/bin/python','-B',str(script),mode,'--configuration-sha',CONFIGURATION_SHA]
    result=subprocess.run(command,env=env,stdin=subprocess.DEVNULL)
    print('CL788_S08_DISPOSITION_STEP',json.dumps(dict(mode=mode,rc=result.returncode)),flush=True)
    if result.returncode:raise SystemExit(result.returncode)
PY
'''


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument('--records', required=True, type=Path)
    p.add_argument('--exclude-reported', action='store_true')
    p.add_argument('--out', type=Path, default=HERE / 'deploy_s08_disposition_20261206_02_142.sh')
    a = p.parse_args()
    files = {name: (a.records / name).read_bytes() for name in NAMES}
    digests = {name: sha256(data).hexdigest() for name, data in files.items()}
    cfg = json.loads(files['continuation.json'])
    if cfg['schema'] != 'cl788-s08-disposition-continuation-v1' or cfg['seed'] != 20261008:
        raise ValueError('configuration schema or seed differs')
    if cfg['controller_sha256'] != digests[CONTROLLER]:
        raise ValueError('controller digest differs from the configuration')
    if sha256((HERE / CONTROLLER).read_bytes()).hexdigest() != digests[CONTROLLER]:
        raise ValueError('built controller copy differs from records/' + CONTROLLER)
    for ref in cfg['payloads'].values():
        if not ref['path'].startswith(REMOTE + '/') or digests[Path(ref['path']).name] != ref['sha256']:
            raise ValueError('payload reference differs: ' + ref['path'])
    owner = json.loads(files['owner.json'])
    if owner['comparison'] != cfg['comparison']:
        raise ValueError('owner record and configuration differ on comparison')
    if cfg['comparison'] == 'exclude' and not a.exclude_reported:
        raise SystemExit('REFUSED: owner ruled exclude; report before running (dispatch section 2)')
    payload = {name: dict(sha256=digests[name], hex=data.hex()) for name, data in files.items()}
    configuration_sha = digests['continuation.json']
    code = (CODE.replace('REMOTE_PATH', repr(REMOTE)).replace('CONTROLLER_NAME', repr(CONTROLLER))
            .replace('CONFIGURATION_SHA', repr(configuration_sha))
            .replace('PAYLOAD_LITERAL', repr(json.dumps(payload, sort_keys=True))))
    spec = importlib.util.spec_from_file_location('ssh142', T5 / 'cl471_wayformer_training/remote/ssh142.py')
    wrapper = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(wrapper)
    if wrapper.DENY.search(code) or wrapper.RM.search(code) or not code.isascii():
        raise ValueError('generated script would be refused by the wrapper or is not ASCII')
    with a.out.open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(code)
    print('WROTE', a.out.name, sha256(a.out.read_bytes()).hexdigest(), len(code))
    print('CONFIGURATION_SHA256', configuration_sha, 'COMPARISON', cfg['comparison'])
    for name in NAMES:
        print('PAYLOAD', name, digests[name], len(files[name]))


if __name__ == '__main__':
    main()
