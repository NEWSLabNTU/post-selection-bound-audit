"""CL587, before anything is sent: does E5 ("every compared checkpoint: 0 differences" under the registered deep_compare and VOLATILE_PATHS)
match the files?  Prints, from the files themselves:
  1. VOLATILE_PATHS of compare_runs.py (9b7b89ca...);
  2. BINDING_OUT of entry_checkpoint.py (decoded from the approved arm script; same file as M_X v2 runs) and whether exp_name, cache_path,
     h5_path_map, train_roots are in it;
  3. the lines that put the binding into every checkpoint's cl89_meta (entry_checkpoint.py) and binding_config_sha256's definition;
  4. how the job builds the entry's values (job_formal_local.py: values = PAYLOAD['common'] + run fields);
  5. the CONFIG_DIFF_restart_r2.json entries for mx under .common (old = v1, new = v2).
Raw values only.  usage: python -I -B check_e5_premise.py"""
import hashlib, json, re, sys

T5 = 'D:/Codex/2026-10-23/task-5/'
C = T5 + 'cl417_exposure_retraining/'
DEC = C + 'checks/20261123_cl574/records/decoded_01/'
FILES = {'compare_runs': (T5 + 'cl117_port_entry/rev11/src/compare_runs.py', '9b7b89cae402987851f33df12a0b2bcf426bba74669db3a2a59cc420a390e5c5'),
         'entry_checkpoint': (DEC + 'entry_checkpoint.py', 'c9ab6d4a26f023afb3ddd7f59bc6f078eb9613efb12c69ed9aea8e1036bfe400'),
         'job': (DEC + 'job_formal_local.py', 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533'),
         'config_diff': (C + 'launch/CONFIG_DIFF_restart_r2.json', '7fff7fcd4fb01a9031580a2108637592562a85a8fd1e9f4ae017da575675fb9f')}
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
txt = {}
for k, (p, h) in FILES.items():
    with open(p, 'rb') as f:
        b = f.read()
    got = hashlib.sha256(b).hexdigest()
    print('SHA %s %s %s' % ('OK' if got == h else 'DIFFERS', got, p))
    if got != h:
        sys.exit(3)
    txt[k] = b.decode('utf-8')
lines = {k: v.split('\n') for k, v in txt.items()}


def show(k, a, b):
    for n in range(a, b + 1):
        print('  %s:%d | %s' % (k, n, lines[k][n - 1]))


print('== 1 VOLATILE_PATHS')
show('compare_runs', 23, 23)
print('== 2 BINDING_OUT')
show('entry_checkpoint', 34, 38)
m = re.search(r"^BINDING_OUT = \((.*?)\)  #", txt['entry_checkpoint'], re.S | re.M)
out = re.findall(r"'([a-z_]+)'", m.group(1))
for key in ('exp_name', 'cache_path', 'h5_path_map', 'train_roots', 'output_dir', 'write_domain', 'run_identity'):
    print('  %s in BINDING_OUT: %s' % (key, key in out))
print('== 3 the binding in cl89_meta, and its definition')
show('entry_checkpoint', 249, 251)
show('entry_checkpoint', 336, 343)
print('== 4 the entry values the job writes')
show('job', 382, 383)
print('== 5 CONFIG_DIFF_restart_r2.json, mx, keys under .common')
for e in json.loads(txt['config_diff'])['mx']:
    if e['key'].startswith('.common.'):
        print('  %s | old %s | new %s' % (e['key'], json.dumps(e['old'])[:120], json.dumps(e['new'])[:120]))
print('premise_end')
