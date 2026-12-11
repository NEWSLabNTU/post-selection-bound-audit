"""CL514 section 6.4: the M_Y files now on 241 = the bytes pinned here.  Expected values come only from local pinned files.

usage: python -I -B verify_my_241.py COLLECTED"""
import base64, importlib.util, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
spec = importlib.util.spec_from_file_location('cl417_lib', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl417_lib.py'))
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)
R = L.Report()
files, links, other, h5, formal, paths, smokes = {}, {}, [], {}, {}, {}, []
seal = end = watchers = None
for ln in L.rd(sys.argv[1]).decode('utf-8', 'replace').splitlines():
    p = ln.split('|')
    if p[0] == 'FILE':
        files[p[3]] = (p[1], int(p[2]))
    elif p[0] == 'LINK':
        links[p[3]] = (p[1], p[2])
    elif p[0] == 'OTHER':
        other.append(ln)
    elif p[0] == 'H5':
        h5[p[4]] = (p[1], p[2], p[3])
    elif p[0] == 'FORMAL_LIST':
        formal[p[2]] = p[1]
    elif p[0] == 'PATH':
        paths[p[1]] = p[2]
    elif p[0] == 'SMOKE':
        smokes.append(p[1])
    elif p[0] == 'SEAL':
        seal = base64.b64decode(p[1])
    elif p[0] == 'WATCHERS':
        watchers = p[1]
    elif p[0] == 'QUERY_END':
        end = p[1]
if end is None or seal is None:
    print('RESULT ERROR incomplete collector output')
    sys.exit(20)

y = L.p1()['M_Y']
want_inputs = {'inputs/data/h5_trainorder/%s/file_list.pkl' % r: f['file_list_sha256'] for r, f in y['roots'].items()}
want_inputs['inputs/frozen/frozen_h_manifest.jsonl'] = y['frozen_manifest_sha256']
new = L.rd(L.OUT + L.MY_ID + '/start_241.sh', L.MY_START).decode('utf-8')
old_path = L.C + 'launch/out_watch/241/00000000_04_00.0/%s/start_241.sh' % L.MY_ID
pinned = L.manifest(L.rd(L.C + 'SHA256SUMS_CL417_LAUNCH.txt').decode('utf-8'))
old = L.rd(old_path, pinned['./' + old_path[len(L.C):]]).decode('utf-8')
for cid, d, script in (('M1', 'my_r2', new), ('M2', 'my', old)):
    got = {k[len(d) + 1:]: v[0] for k, v in files.items() if k.startswith(d + '/')}
    R.same(cid + 'a', '%s input files = sealed result M_Y, none more or less' % d, [(k, want_inputs.get(k), got.get(k)) for k in sorted(set(want_inputs) | set(got))])
    want = {a[len(L.H) + 1:]: (b, 'resolves') for a, b in (ln.split() for ln in L.block(script, 'LINK_EOF') if ln.strip())}
    have = {k: v for k, v in links.items() if k.startswith(d + '/')}
    R.same(cid + 'b', '%s links = the pinned start script' % d, [(k, want.get(k), have.get(k)) for k in sorted(set(want) | set(have))])
R.same('M3', 'no other kind of entry in my and my_r2', [('other entries', [], other)])
prefix = re.search(r"SEAL_my_inputs\.sha256` `([0-9a-f]{8})", L.rd(L.C + 'REPORT_CL417_STAGE_A.md').decode('utf-8')).group(1)
sealed = {(k[2:] if k.startswith('./') else k): v for k, v in L.manifest(seal.decode('utf-8')).items()}
want_seal = {k[len('inputs/'):]: v for k, v in want_inputs.items()}
R.same('M4', 'stage A seal file: reported SHA, and its content = the sealed result',
       [('seal sha prefix', prefix, L.sha(seal)[:8])] + [(k, want_seal.get(k), sealed.get(k)) for k in sorted(set(want_seal) | set(sealed))])
stat = {}
for ln in L.rd(L.C + 'launch/h5_stat_243.txt', 'eb26eae393d6277ad0c44aebdfe6e6c7ae15db598376654587bdbced29a8afb3').decode('utf-8').splitlines():
    s, m, name = ln.split()
    stat[name] = (s, m)
R.same('M5', '20 H5 on evo: size and mtime = 243 originals', [(k, stat.get(k), h5.get(k, ())[:2]) for k in sorted(set(stat) | set(h5))], 'not re-hashed')
want = {ln.split()[1]: ln.split()[0] for ln in L.block(new, 'FL_EOF') if ln.strip()}
R.same('M6', '20 formal file lists on evo = the pinned start script', [(k, want.get(k), formal.get(k)) for k in sorted(set(want) | set(formal))])

want = {}
for bus in ('00000000_02_00.0', '00000000_04_00.0'):
    for rid in (L.MY_ID,) + tuple('cl417-my-smokeb%d-s20261007-v1' % i for i in (1, 2, 3)):
        rel = 'launch/out_watch/241/%s/%s/start_241.sh' % (bus, rid)
        want['ctl/watch/scripts/%s/%s/start_241.sh' % (bus, rid)] = pinned['./' + rel]
for rid in (L.MY_ID,) + L.SMOKE_IDS:
    want['ctl/watch3/scripts/00000000_04_00.0/%s/start_241.sh' % rid] = L.sha(L.rd(L.OUT + rid + '/start_241.sh'))
got = {k: v[0] for k, v in files.items() if k.endswith('/start_241.sh')}
R.same('M7', 'every M_Y start script under ctl = local pinned bytes', [(k, want.get(k), got.get(k)) for k in sorted(set(want) | set(got))])
inst = L.manifest('\n'.join(L.block(L.rd(L.C + 'launch/install_watch3_241.sh', 'ae7ad32ef91dd51032439e44d7b913c68c1c75eab8b26779e7a8e2b98c8ea24c').decode('utf-8'), 'SHA_EOF')))
R.same('M8', 'installed watchers = local bytes', [
    ('v1', L.sha(L.rd(L.C + 'launch/watch_241.py')), files.get('ctl/watch/watch_241.py', ('',))[0]),
    ('v2', L.sha(L.rd(L.C + 'launch/watch_241_v2.py')), files.get('ctl/watch2/watch_241_v2.py', ('',))[0]),
    ('v3', inst['watch_241_v3.py'], files.get('ctl/watch3/watch_241_v3.py', ('',))[0]),
    ('v3 pins', inst['SCRIPT_SHA256.json'], files.get('ctl/watch3/SCRIPT_SHA256.json', ('',))[0])])

B1 = 'cl417-my-smokeb1-s20261007-v1'
src = L.C + 'launch/out_watch/241/00000000_02_00.0/%s/' % B1
b1 = L.rd(src + 'start_241.sh', pinned['./' + src[len(L.C):] + 'start_241.sh']).decode('utf-8')
pairs = [('smoke dirs', ['smoke/my_b1'], smokes)]
for ln in L.block(b1, 'SHA_EOF'):
    if ln.strip():
        h, n = ln.split(None, 1)
        pairs.append((n, h, files.get('smoke/my_b1/code/' + n, ('',))[0]))
pairs.append(('config', L.sha(L.run_config(src + 'job_payload.json', src + 'job.json')), files.get('smoke/my_b1/code/configs/%s.json' % B1, ('',))[0]))
R.same('M9', "start check b1's deployed files = its pinned start script", pairs, "its outputs and logs not compared")

built = L.jload(L.REBUILD + 'built/BUILT.json')
want = {'bin/diag_init.py': L.DIAG_SHA, 'inputs/my.json': built['runs']['my']['input_sha256']}
want.update({'src/' + n: h for n, h in L.entry_shas().items()})
out = L.rd(L.REBUILD + 'B.stdout.txt').decode('utf-8')
for tag, name in (('STATE_FILE', 'initial_model_state.pt'), ('PARAM_FILE', 'param_sha.json')):
    want['runs/my/nocuda/' + name] = re.search(r'^%s\|my\|([0-9a-f]{64})$' % tag, out, re.M).group(1)
got = {k[len('rebuild_cl526_01/'):]: v[0] for k, v in files.items() if k.startswith('rebuild_cl526_01/')}
R.same('M10', "the rebuild's program, sources, M_Y input and outputs = this evening's", [(k, want.get(k), got.get(k)) for k in sorted(set(want) | set(got))])
R.same('M11', 'nothing of the M_Y start exists yet and no watcher runs',
       [(p, 'absent', paths.get(p)) for p in ('my_r2/code', 'my_r2/runtime', 'my_r2/prestart', 'smoke/my_r2_b2', 'smoke/my_r2_b3', 'ctl/watch4')] + [('watchers', '0', watchers)])
print('collected until', end)
sys.exit(R.end())
