#!/usr/bin/env python3
"""WSL-only check of what Windows cannot show: on POSIX the launcher replaces itself (same PID, no parent left for the ledger's
reference scan), and Python 3.10's orig_argv is compared for real.  Standard library only; a probe stands in for train_entry.py,
in a temporary copy.  Synthetic, local, and no statement about the server.

run in WSL: python3 -B tests/wsl_launcher_check.py"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'src')
sys.path.insert(0, SRC)
sys.dont_write_bytecode = True

import entry_launcher as launcher  # noqa: E402

PROBE = '''import entry_env
STARTUP = entry_env.capture_startup()
import json, os, sys
try:
    record = entry_env.check_startup(STARTUP, sys.argv[sys.argv.index('--config-sha256') + 1], {'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}, 'segment')
    print(json.dumps({'pid': os.getpid(), 'ok': True, 'orig_argv': STARTUP['orig_argv'], 'flags': STARTUP['flags'], 'env': STARTUP['env']['CUBLAS_WORKSPACE_CONFIG'], 'heavy': STARTUP['heavy_modules_at_first_line']}))
except entry_env.LauncherMismatch as exc:
    print(json.dumps({'pid': os.getpid(), 'ok': False, 'problems': exc.problems}))
'''


def main():
    results = {}
    with tempfile.TemporaryDirectory(prefix='cl94w') as d:
        code = os.path.join(d, 'code')
        os.makedirs(code)
        for name in ('entry_launcher.py', 'entry_env.py', 'entry_determinism.py'):
            shutil.copy(os.path.join(SRC, name), code)
        with open(os.path.join(code, 'train_entry.py'), 'w', encoding='utf-8') as handle:
            handle.write(PROBE)
        purelib = os.path.join(d, 'purelib')
        os.makedirs(purelib)
        for name in launcher.ACCEPTED_PTH:
            with open(os.path.join(purelib, name), 'w', encoding='utf-8') as handle:
                handle.write('# synthetic, not on a site path\n')
        fields = {'interpreter_path': {'value': os.path.realpath(sys.executable)},
                  'site_pth_bindings': {'value': {'purelib': purelib, 'files': {n: launcher.sha256_file(os.path.join(purelib, n)) for n in launcher.ACCEPTED_PTH}}},
                  'entry_code_sha256': {'value': {'train_entry.py': launcher.sha256_file(os.path.join(code, 'train_entry.py'))}},
                  'required_process_env': {'value': {'CUBLAS_WORKSPACE_CONFIG': ':4096:8'}}}
        config = os.path.join(d, 'c.json')
        with open(config, 'w', encoding='utf-8') as handle:
            json.dump({'fields': fields}, handle)
        sha = launcher.sha256_file(config)
        args = '--mode segment --config %s --config-sha256 %s' % (config, sha)
        env = {k: v for k, v in os.environ.items() if k not in ('CUBLAS_WORKSPACE_CONFIG', launcher.RECORD_VARIABLE)}

        done = subprocess.run(['sh', '-c', 'echo $$; exec %s -B -I -S %s %s' % (sys.executable, os.path.join(code, 'entry_launcher.py'), args)],
                              capture_output=True, text=True, env=env, timeout=60)
        shell_pid, payload = done.stdout.splitlines()[0], json.loads(done.stdout.splitlines()[-1])
        results['launcher_replaces_itself_same_pid'] = str(payload['pid']) == shell_pid
        results['entry_accepts_launched_process'] = payload['ok'] is True
        results['orig_argv_read_for_real'] = (payload.get('orig_argv') or [None, None])[1] == '-B'
        results['variable_set_before_interpreter'] = payload.get('env', {}).get('value') == ':4096:8'
        results['normal_site_flags'] = payload.get('flags', {}).get('no_site') == 0

        direct = subprocess.run([sys.executable, '-B', os.path.join(code, 'train_entry.py')] + args.split(), capture_output=True, text=True, env=env, timeout=60)
        out = json.loads(direct.stdout.splitlines()[-1])
        results['no_launcher_refused'] = out['ok'] is False and 'launcher did not run' in out['problems'][0]

        child, child_env, _record = launcher.build(args.split(), env, code)
        bad = [child[0], '-B', '-S'] + child[2:]
        out = json.loads(subprocess.run(bad, capture_output=True, text=True, env=child_env, timeout=60).stdout.splitlines()[-1])
        results['dash_S_refused'] = out['ok'] is False and any('no_site' in p for p in out['problems'])
        results['dash_S_also_seen_in_orig_argv'] = any('interpreter arguments' in p for p in out['problems'])

        changed = dict(child_env, CUBLAS_WORKSPACE_CONFIG=':16:8')
        out = json.loads(subprocess.run(child, capture_output=True, text=True, env=changed, timeout=60).stdout.splitlines()[-1])
        results['variable_changed_refused'] = out['ok'] is False

    print(json.dumps(results, indent=1, sort_keys=True))
    return 0 if all(results.values()) else 1


if __name__ == '__main__':
    sys.exit(main())
