"""Seed 08, attempt a0002 (142 GPU1, from scratch): write the configuration, application, registration list, attempt record and launcher.
Base of the configuration is seed 08's own candidate (775b3004...), edited as text so that every other byte stays; the two device values are
read from seed 07's candidate (395e9358...).  Base of the launcher is launch_07_a0001.py, which ran seed 07 on the same card.  Sends nothing.
usage: python -B tools/build_control.py"""
import difflib
import hashlib
import json
import sys
from pathlib import Path

N = Path(__file__).resolve().parents[1]
X = N.parent
CFG = X / 'nuplan_mig08_acceptance_20261206/configs/r2'
LAU = X / 'mtr0708_chains_20261212/launchers/launch_07_a0001.py'
OWNER = X.parents[1] / 'cl_mainline_mtr_nuplan08_gpu1_20261219/OWNER_MTR08_GPU1_AND_WF_MIG_20261219.txt'
OUT = N / 'package/control'
sha = lambda b: hashlib.sha256(b).hexdigest()
R = '/tmp3/thsxw_mtr_formal'
ID = 'cl829-mtr-nuplan-s20261008'
OLD, NEW = ID + '-a0001', ID + '-a0002'
OLD_CTRL, CTRL = R + '/control/' + ID, R + '/control/' + ID + '-gpu1'
NAMES = {'config': 'MTR_NUPLAN_S20261008_A0002.json', 'application': 'application_s08_a0002.json', 'registration': 'registration_s08_a0002.json',
         'launcher': 'launch_08_a0002.py', 'record': 'NEW_ATTEMPT_RECORD_s08_a0002.json'}


def load(path, want):
    raw = path.read_bytes()
    if sha(raw) != want:
        sys.exit('REFUSED: input differs ' + str(path))
    return raw.decode('utf-8')


def rep(text, old, new):
    if text.count(old) != 1:
        sys.exit('REFUSED: %d matches of %r' % (text.count(old), old))
    return text.replace(old, new)


def write(kind, text):
    path = OUT / NAMES[kind]
    with open(path, 'xb') as h:
        h.write(text.encode('utf-8'))
    print(sha(path.read_bytes()), NAMES[kind])
    return sha(path.read_bytes())


base = load(CFG / 'MTR_NUPLAN_S20261008_CANDIDATE.json', '775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc')
seven = json.loads(load(CFG / 'MTR_NUPLAN_S20261007_CANDIDATE.json', '395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4'))['fields']
app = load(CFG / 'application_s08_a0001.json', '94924fa073a88e8f396027dce0579ea6ec2866a0533f4329b6deb3ea753b0208')
reg = load(CFG / 'registration_s08.json', '79eb7f8a7c9e7e0c886ff6a0abb4590aab7615ff2d46eb1859a9a7787dced19a')
lau = load(LAU, '28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a')
old = json.loads(base)['fields']

app = rep(app, '"%s/runs/%s"' % (R, OLD), '"%s/runs/%s"' % (R, NEW))
app = rep(app, '"run_identity": "%s"' % OLD, '"run_identity": "%s"' % NEW)
app = rep(app, OLD_CTRL + '/controlled_stop.json', CTRL + '/controlled_stop.json')
app_sha = write('application', app)
reg = rep(reg, '    "%s"\n' % OLD, '    "%s",\n    "%s"\n' % (OLD, NEW))      # same form as registration_a0002.json of seed 06
reg_sha = write('registration', reg)

c = base
c = rep(c, '"value": "%s"' % old['gpu_bus_id']['value'], '"value": "%s"' % seven['gpu_bus_id']['value'])
c = rep(c, old['required_process_env']['value']['CUDA_VISIBLE_DEVICES'], seven['required_process_env']['value']['CUDA_VISIBLE_DEVICES'])
c = rep(c, OLD_CTRL + '/controlled_stop.json', CTRL + '/controlled_stop.json')
c = rep(c, OLD_CTRL + '/application_s08_a0001.json', CTRL + '/' + NAMES['application'])
c = rep(c, '94924fa073a88e8f396027dce0579ea6ec2866a0533f4329b6deb3ea753b0208', app_sha)
c = rep(c, '"value": "%s/runs/%s"' % (R, OLD), '"value": "%s/runs/%s"' % (R, NEW))
c = rep(c, '"value": "%s"' % OLD, '"value": "%s"' % NEW)
c = rep(c, OLD_CTRL + '/mount_lost_a0001.json', CTRL + '/mount_lost_a0002.json')
c = rep(c, OLD_CTRL + '/registration_s08.json', CTRL + '/' + NAMES['registration'])
c = rep(c, '79eb7f8a7c9e7e0c886ff6a0abb4590aab7615ff2d46eb1859a9a7787dced19a', reg_sha)
c = rep(c, '"path": "/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008"', '"path": "/home/thsxw/labdrive_home/mtr_formal/nuplan/20261008/a0002"')
cfg_sha = write('config', c)

s = lau
s = rep(s, 'CL829 nuPlan 07 control entry.', 'CL829 nuPlan 08 control entry, attempt a0002 on GPU1 from scratch.')
s = rep(s, "ID = 'cl829-mtr-nuplan-s20261007'", "ID = '%s'" % ID)
s = rep(s, "CTRL = ROOT / 'control' / ID\n", "CTRL = ROOT / 'control' / (ID + '-gpu1')\n")
s = rep(s, "ATTEMPT = ID + '-a0001'", "ATTEMPT = ID + '-a0002'")
s = rep(s, "CTRL / 'MTR_NUPLAN_S20261007_CANDIDATE.json'", "CTRL / '%s'" % NAMES['config'])
s = rep(s, '395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4', cfg_sha)
s = rep(s, "ROOT / 'tmp-n07-a1'", "ROOT / 'tmp-n08-a2'")
compile(s, 'launcher', 'exec')
lau_sha = write('launcher', s)
owner = OWNER.read_bytes()
write('record', json.dumps({
    'schema': 'mtr08-new-attempt-record-v1', 'identity': ID, 'attempt': NEW, 'seed': 20261008, 'reason': '负责人决定换卡并从头训',
    'is_infrastructure_interruption': False, 'flow': 'train', 'start': 'epoch 0, step 0; no checkpoint is loaded',
    'owner_words': owner.decode('utf-8'), 'owner_words_sha256': sha(owner),
    'card': {'before': '142 GPU0 MIG 7g.40gb', 'now': '142 GPU1, whole A100-PCIE-40GB, the card of seeds 06 and 07'},
    'previous_attempt': {'attempt': OLD, 'ended': 'controlled stop after epoch 1 of 40, 2026-12-13 22:25', 'kept': 'run folder, epoch-1 checkpoint, its lab-drive copy and all records, read-only',
                         'used': 'not resumed, not evaluated, not compared'},
    'config_sha256': cfg_sha, 'application_sha256': app_sha, 'registration_sha256': reg_sha, 'launcher_sha256': lau_sha}, indent=1, sort_keys=True, ensure_ascii=False) + '\n')
(N / 'records/LAUNCHER_DIFF_07_08a2.txt').write_text('\n'.join(difflib.unified_diff(lau.splitlines(), s.splitlines(), 'launch_07_a0001.py', NAMES['launcher'], n=0, lineterm='')) + '\n', encoding='utf-8')
print('BUILT')
