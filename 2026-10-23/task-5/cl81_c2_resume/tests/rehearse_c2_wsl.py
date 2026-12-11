"""CL v0.81 P2: WSL dry run of the REAL v4 driver (567968a6) against the C-2 draft config -- no server.

Reuses the stage-B3 / stage-C rehearsal tooling unchanged (rehearse_stage_b3_wsl.setup: real 11 code files + 4
inputs, real cross_stage_ledger.py, venv-style interpreter with the numpy stand-in; rehearse_stage_c_wsl.FAKE: a
ledger socket that answers `status` only and logs every request).  Two cases, both expected to refuse:
  1. the C-2 draft as derived (resume.start = batch 2): `run ... train-s02-batch-0002 train-s02-batch-0001` must stop
     in load_config before any ledger call or write;
  2. the same with resume.start put back to batch 9 (only here): load_config and check_code pass, the driver asks the
     ledger for `status` once and refuses at its own start_problems (START_REFUSED_<run>.json, exit 3).
The fake P tree is removed afterwards."""
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
C2 = HERE.parent
V4 = Path(r'D:\Codex\2026-10-23\task-5\cl75_driver_v4')
sys.path[:0] = [str(V4 / 'stage_b3'), str(V4 / 'stage_c')]
import rehearse_stage_b3_wsl as RB3  # noqa: E402
import rehearse_stage_c_wsl as RCW  # noqa: E402

T, P, SERVER_P = RB3.T, RB3.P, RB3.SERVER_P


def run_driver(cfg, cfg_bytes, name, with_ledger):
    path = '%s/%s' % (cfg['control_dir'], name)
    RB3.wsl('cat > %s' % path, stdin=cfg_bytes)
    sha = hashlib.sha256(cfg_bytes).hexdigest()
    cmd = '%s -B -I %s/serial_driver.py run %s %s train-s02-batch-0002 train-s02-batch-0001' % (cfg['python'], cfg['code_dir'], path, sha)
    if with_ledger:
        RB3.wsl('cat > %s/fake_ledger_c.py' % T, stdin=RCW.FAKE.encode())
        RB3.wsl('cat > %s/fake_ledger_c.json' % T, stdin=json.dumps({'path': cfg['endpoint']['path'], 'log': T + '/ledger_ops.jsonl',
                                                                      'status': RCW.status_fixture(cfg)}).encode())
        sh = ('#!/bin/bash\nrm -f %s/ledger_ops.jsonl\npython3 %s/fake_ledger_c.py %s/fake_ledger_c.json &\nL=$!\nsleep 1\n'
              '%s\nrc=$?\nsleep 1\nkill $L\nexit $rc\n' % (T, T, T, cmd))
    else:
        sh = '#!/bin/bash\nrm -f %s/ledger_ops.jsonl\n%s\n' % (T, cmd)
    RB3.wsl('cat > %s/case.sh' % T, stdin=sh.encode())
    cp = RB3.wsl('bash %s/case.sh' % T, timeout=600)
    ops = [json.loads(l) for l in RB3.wsl('cat %s/ledger_ops.jsonl 2>/dev/null' % T).stdout.decode().splitlines() if l.strip()]
    return cp.returncode, cp.stdout.decode()[-3000:], cp.stderr.decode()[-3000:], ops


def main():
    out = {}
    payload, cfg = RB3.setup()
    c2 = json.loads((C2 / 'SERIAL_CONFIG_C2_DRAFT.json').read_bytes())
    c2_raw = (C2 / 'SERIAL_CONFIG_C2_DRAFT.json').read_bytes().replace(SERVER_P.encode(), P.encode())
    before = RB3.tree_hash(P)
    rc, so, se, ops = run_driver(cfg, c2_raw, 'serial_config_c2.json', with_ledger=False)
    mid = RB3.tree_hash(P)
    out['case1_c2_as_derived'] = {'returncode': rc, 'stderr_tail': se, 'stdout_tail': so, 'ledger_ops': ops,
                                  'refused_in_load_config': 'resume start must be the registered train-s02-batch-0009' in se,
                                  'no_ledger_call': ops == [],
                                  'tree_changed_only_by_the_added_config_file': before != mid}
    alt = json.loads(c2_raw)
    alt['resume']['start'] = 'train-s02-batch-0009'
    alt_raw = json.dumps(alt, sort_keys=True, indent=1, ensure_ascii=False).encode('utf-8')
    rc2, so2, se2, ops2 = run_driver(cfg, alt_raw, 'serial_config_c2_start9.json', with_ledger=True)
    listing = RB3.wsl('ls %s' % cfg['control_dir']).stdout.decode().split()
    refused = [n for n in listing if n.startswith('START_REFUSED_')]
    rtext = RB3.wsl('cat %s/%s' % (cfg['control_dir'], refused[0])).stdout.decode() if refused else ''
    problems = json.loads(rtext)['problems'] if rtext else []
    out['case2_start_put_back_to_9'] = {
        'returncode': rc2, 'ledger_ops': ops2, 'start_refused_file': refused, 'problems_head': problems[:3],
        'problem_count': len(problems),
        'dev_coverage_problem': 'dev-v1: earlier batch neither COMMITTED-checked nor ACCEPTED in the config' in problems,
        'first_problem_is_start': bool(problems) and problems[0].startswith('start train-s02-batch-0002 is not the registered resume start'),
        'ledger_status_only': bool(ops2) and all(o == {'op': 'status'} for o in ops2), 'stderr_tail': se2[-800:]}
    RB3.wsl('rm -rf %s' % T)
    c1, c2_ = out['case1_c2_as_derived'], out['case2_start_put_back_to_9']
    ok = (c1['returncode'] != 0 and c1['refused_in_load_config'] and c1['no_ledger_call']
          and c2_['returncode'] == 3 and c2_['first_problem_is_start'] and c2_['dev_coverage_problem'] and c2_['ledger_status_only'])
    out['status'] = 'PASS (快照演练 / 夹具测试通过: v4 refuses C-2 in WSL)' if ok else 'FAIL'
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
