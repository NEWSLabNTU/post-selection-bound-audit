"""CL514 section 6.4, M_Y pre-start check.  Local; no server.  Expected, written before the run:

  P1  today's generator gives, byte for byte, the pinned files of M_Y and of its two start checks;
  P2  M_Y's payload = M_X v2's with exactly the arm-specific substitutions, and exactly the 17 listed keys differ;
  P3  M_Y's effective config (what the job's run_config writes) = M_X v2's deployed config with exactly those substitutions,
      and exactly the 15 listed keys differ;
  P4  application, root record and job.json likewise;
  P5  of the differing config keys, lines 692-698 read only exp_name and cache_path;
  P6  every filtered-list SHA M_Y would use is the sealed result's M_Y one, and none is M_X's.

usage: python -I -B check_my_prestart.py REGEN_DIR"""
import copy, importlib.util, json, os, re, sys

sys.stdout.reconfigure(encoding='utf-8', newline='\n')
spec = importlib.util.spec_from_file_location('cl417_lib', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cl417_lib.py'))
L = importlib.util.module_from_spec(spec)
spec.loader.exec_module(L)

regen = sys.argv[1].replace('\\', '/').rstrip('/') + '/241/00000000_04_00.0/'
R = L.Report()
pins = {L.MY_ID: L.MY_START, L.SMOKE_IDS[0]: '68b5b75248b2c90504f38a7c4ea7b64c8ced3ca44f0cdc7f262da96644bb65e4',
        L.SMOKE_IDS[1]: '7f7dc4f901621da1a1ccff2ad44bb83d8d1206403f3374f87ae737a020f8b418'}
pairs = []
for rid in sorted(pins):
    pairs.append((rid + ' pinned start script', pins[rid], L.sha(L.rd(L.OUT + rid + '/start_241.sh'))))
    for n in ('job_payload.json', 'job.json', 'formal_application.json', 'frozen_roots.json', 'start_241.sh', 'MADE.json'):
        pairs.append(('%s/%s' % (rid, n), L.sha(L.rd(L.OUT + rid + '/' + n)), L.sha(L.rd(regen + rid + '/' + n))))
pairs += [('payload pin', L.MY_PAYLOAD, L.sha(L.rd(regen + L.MY_ID + '/job_payload.json'))), ('job pin', L.MY_JOB, L.sha(L.rd(regen + L.MY_ID + '/job.json')))]
R.same('P1', "regenerated with today's generator = pinned bytes (M_Y, smoke b2, smoke b3)", pairs)

blobs = L.saved_blobs()
arms = L.p1()
y, x = arms['M_Y'], arms['M_X']
M = L.OUT + L.MY_ID + '/'
pl_x, pl_y = json.loads(blobs['v2.payload'].decode('utf-8')), L.jload(M + 'job_payload.json', L.MY_PAYLOAD)
if L.sha(blobs['v2.payload']) != L.MX_PAYLOAD or L.sha(blobs['v2.config']) != L.MX_CONFIG:
    sys.exit('STOP: M_X v2 saved payload or config')
n, bad = L.deep(L.my_payload_expected(pl_x, y), pl_y)
R.check('P2a', 'payload M_Y = payload M_X v2 + arm substitutions, every leaf', n, bad)
n, bad = L.deep(pl_x, pl_y)
found = L.keyset(bad)
R.check('P2b', 'payload keys that differ = the 17 listed', len(L.PAYLOAD_KEYS | found), sorted(found ^ L.PAYLOAD_KEYS), '%d differing leaves of %d' % (len(bad), n))

cfg = L.run_config(M + 'job_payload.json', M + 'job.json')
R.same('P3a', "effective config: the job rule gives the config that was rebuilt on 241", [('config sha', L.MY_CONFIG, L.sha(cfg)), ('rebuild copy', L.MY_CONFIG, L.sha(L.rd(L.REBUILD + 'built/wrapped/my.json')))])
app, roots = L.rd(M + 'formal_application.json'), L.rd(M + 'frozen_roots.json')
cfg_x, cfg_y = json.loads(blobs['v2.config'].decode('utf-8')), json.loads(cfg.decode('utf-8'))
n, bad = L.deep(L.my_config_expected(cfg_x, y, L.sha(app), L.sha(roots)), cfg_y)
R.check('P3b', 'effective config M_Y = deployed config M_X v2 + arm substitutions, every leaf', n, bad)
n, bad = L.deep(cfg_x, cfg_y)
found = L.keyset(bad)
R.check('P3c', 'config keys that differ = the 15 listed', len(L.CONFIG_KEYS | found), sorted(found ^ L.CONFIG_KEYS), '%d differing leaves of %d' % (len(bad), n))

code = L.H + '/my_r2/code'
a = json.loads(blobs['v2.application'].decode('utf-8'))
a['runs'][0].update(run_identity=L.MY_ID, output_dir=L.H + '/my_r2/runtime/' + L.MY_ID)
a['runs'][0]['controlled_stop']['control_path'] = code + '/control/%s.stop_request.json' % L.MY_ID
n, bad = L.deep(a, json.loads(app.decode('utf-8')))
R.check('P4a', 'formal application = M_X v2 + identity and paths', n, bad)
fr = json.loads(blobs['v2.frozen_roots'].decode('utf-8'))
for r in fr['roots']:
    r['file_list_sha256'] = y['roots'][r['root_id']]['file_list_sha256']
    r['acceptance']['basis']['path'] = code + '/frozen/FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
n, bad = L.deep(fr, json.loads(roots.decode('utf-8')))
R.check('P4b', 'frozen root record = M_X v2 + filtered-list SHAs and path', n, bad)
jj = json.loads(blobs['v2.job'].decode('utf-8'))
jj['job_payload_sha256'] = L.MY_PAYLOAD
jj['frozen_sha'] = {'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md': L.ADDENDUM, 'formal_application.json': L.sha(app),
                    'frozen_h_manifest.jsonl': y['frozen_manifest_sha256'], 'frozen_roots.json': L.sha(roots)}
n, bad = L.deep(jj, L.jload(M + 'job.json', L.MY_JOB))
R.check('P4c', "job.json binds exactly M_Y's files", n, bad)

read = L.keys_read_692_698()
hit = L.read_and_different(L.keyset(L.deep(cfg_x, cfg_y)[1]))
R.check('P5', 'differing keys read at lines 692-698 = exp_name, cache_path', len(read), sorted(hit ^ L.READ_AND_DIFFERENT), '%d key paths read' % len(read))

text = L.rd(M + 'start_241.sh', L.MY_START).decode('utf-8')
in_script = {ln.split()[1].split('/')[-2]: ln.split()[0] for ln in L.block(text, 'AL_EOF') if ln.strip()}
pairs = [('roots in script', sorted(y['roots']), sorted(in_script))]
by_pl = {r['root_id']: r for r in pl_y['roots']}
by_fr = {r['root_id']: r for r in json.loads(roots.decode('utf-8'))['roots']}
for rid, f in sorted(y['roots'].items()):
    want = f['file_list_sha256']
    pairs += [(rid + ' payload', want, by_pl[rid]['file_list_sha256']), (rid + ' root record', want, by_fr[rid]['file_list_sha256']),
              (rid + ' start script', want, in_script.get(rid)), (rid + ' h_count', f['h_count'], by_pl[rid]['h_count'])]
w = y['frozen_manifest_sha256']
pairs += [('manifest payload', w, pl_y['cl417']['filtered_frozen_h_manifest_sha256']), ('manifest job.json', w, L.jload(M + 'job.json')['frozen_sha']['frozen_h_manifest.jsonl']),
          ('manifest config', w, cfg_y['fields']['frozen_h_manifest']['value']['sha256']),
          ('manifest start script', [w], re.findall(r'if \[ "\$fm" != "([0-9a-f]{64})" \]', text)),
          ('samples', y['N'], pl_y['samples']), ('sum of h_count', y['N'], sum(r['h_count'] for r in pl_y['roots']))]
R.same('P6a', "filtered-list SHAs and counts = the sealed result's M_Y", pairs)
xs = {f['file_list_sha256'] for f in x['roots'].values()} | {x['frozen_manifest_sha256']}
same_as_x = [rid for rid, f in sorted(y['roots'].items()) if f['file_list_sha256'] == x['roots'][rid]['file_list_sha256']]
print('INFO roots whose filtered list is identical in both arms (no deletion differs there): %s' % (same_as_x or 'none'))
R.check('P6b', "the M_Y manifest is not M_X's", 1, [w] if w in xs else [])
print('INFO steps per epoch %d, in 100 epochs %d' % (-(-y['N'] // 128), -(-y['N'] // 128) * 100))
sys.exit(R.end())
