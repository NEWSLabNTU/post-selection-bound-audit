"""The source and record lines the CL521 report cites, printed from SHA-bound files.  A listing: no verdict.

usage: python -I -B list_cited_lines.py"""
import hashlib, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
T5 = 'D:/Codex/2026-10-23/task-5/'


def load(rel, want=None):
    with open(T5 + rel, 'rb') as f:
        data = f.read()
    got = hashlib.sha256(data).hexdigest()
    if want and got != want:
        sys.exit('STOP: %s is %s' % (rel, got))
    print('## %s sha256=%s%s' % (rel, got, ' (bound)' if want else ' (no manifest used)'))
    return data.decode('utf-8', 'replace').split('\n')


def manifest(rel, want):
    out = {}
    for ln in load(rel, want):
        if ln.strip():
            h, n = ln.split(None, 1)
            out[n.lstrip('*').strip()] = h
    return out


def show(lines, *ranges):
    for a, b in ranges:
        for i in range(a, b + 1):
            print('  %5d | %s' % (i, lines[i - 1].rstrip()[:260]))
        print('   --')


M117 = manifest('cl117_port_entry/DELIVERY_MANIFEST_CL117.sha256', 'aa431b9fb3e9ef9fb5d74d17d84798c40cc6aa3400bacce162802656798d7464')
M128 = manifest('cl128_seed2_launch_241/SHA256SUMS_CL128.txt', 'bf5eeb3b1b5a9ee6285ffb1d0024ccac76fc41baa0c386a5a905f9d5d4b46e81')
E = 'rev11/src/'
show(load('cl117_port_entry/' + E + 'entry_config.py', M117[E + 'entry_config.py']),
     (30, 35), (105, 116), (319, 322), (402, 408), (463, 468), (508, 508), (539, 541), (614, 619))
show(load('cl117_port_entry/' + E + 'train_entry.py', M117[E + 'train_entry.py']),
     (186, 188), (314, 315), (385, 386), (575, 582), (699, 700), (709, 712), (818, 821), (843, 855))
show(load('cl117_port_entry/' + E + 'entry_samples.py', M117[E + 'entry_samples.py']), (119, 121))
t = 'rev11/tests/test_launcher_spec.py'
show(load('cl117_port_entry/' + t, M117.get(t)), (826, 829))
show(load('cl123_seed2_139_prep/REPORT_CL123.md'), (80, 81), (156, 156))
show(load('cl117_port_entry/REPORT_CL117.md', M117.get('REPORT_CL117.md')), (79, 80))
job = load('cl417_exposure_retraining/launch/job_formal_local.py', 'a85d4d20af7cbe8af762a93c7770564a80494d8bd482c35ac987870bb3f8e533')
show(job, (921, 921), (1014, 1014))
s = 'formal_241_corun/out/formal-s20261007-v1/start_241.sh'
show(load('cl128_seed2_launch_241/' + s, M128.get(s)), (8685, 8685))
R = 'rev11/tests/real_chain/unitraj/models/'
for rel, want in ((R + 'autobot/autobot.py', 'ab3e1f1ef9b6859536c90eb6d817a854dd25780f3cc9b27f86cf0c22cb24a431'),
                  (R + 'base_model/base_model.py', '86ff41e6f2826fa075c4543ca590658ca7c0792dd1d7b20f5e3424c15fde2e65')):
    text = '\n'.join(load('cl117_port_entry/' + rel, want))
    for key in ('exp_name', 'cache_path', 'save_hyperparameters'):
        print('   occurrences of %-22s %d' % (key, len(re.findall(key, text))))
load('cl117_port_entry/sandbox/diag_init.py', M117['sandbox/diag_init.py'])
print('listing_end')
