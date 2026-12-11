"""CL999B supplement 02 item 8, on 241: the protected build receipt receipt/build_receipt_cl999b.json, made from existing
outputs and file digests only (the H5 digests are taken from the bytes stage; no H5 is opened or reread here).
usage: python -I -B pb_build_receipt.py build MODE ROOT JOBDIR WRITER_PY OUT
         MODE rehearsal | production; ROOT the 241 build root; JOBDIR = ROOT/run; reads ROOT/from243/{receipt243.json,
         scene_sums.txt, identity_sha256.txt, coverage.out, list_recording_ids.json}, ROOT/inputs/plan/{manifest.json,
         plan_a.json}, ROOT/inputs/{protected_eligibility_param_v1.py, eligibility_v1_0_1.py, registered_counts.py},
         ROOT/h5/build_receipt.json, ROOT/safe/safe_keys.json, JOBDIR/{mcheck.out, bytes.out, elig.out}
       python -I -B pb_build_receipt.py check RECEIPT
Field names are fixed (supplement 02 item 8 table; the CL999A loader reads them by name). build refuses an existing OUT
and stops (exit 2) when a 243 digest does not match the pulled file, the two H5 builds differ, the manifest check or the
eligibility counts are missing. check prints how many of the fixed fields are present and exits 2 if any is missing.
Both print digests, integers and the host description only.
"""
import hashlib, json, os, re, socket, sys

SCHEMA = 'cl999b-protected-build-receipt-v1'
FIELDS = ['schema', 'mode', 'list_sha256', 'list_rows', 'overlap20_entries', 'overlap20_overlap',
          'input_manifest_sha256', 'input_manifest_rows', 'input_manifest_recordings', 'list_recordings_without_anchors',
          'extracted_paths_sha256', 'scene_sums_sha256', 'coverage_identity_sha256', 'coverage_receipt_sha256',
          'writer_sha256', 'plan_a_sha256', 'writer_build_receipt_sha256',
          'h5_sha256', 'h5_b_sha256', 'provenance_sha256', 'bytes_verdict',
          'eligibility_copy_sha256', 'registered_eligibility_sha256', 'registered_counts_sha256',
          'safe_keys_sha256', 'safe_keys_rows', 'qualified', 'replaceable', 'bit_differences', 'partial_excluded',
          'source_eligibility_failed', 'host', 'inherited_labels']


def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        for c in iter(lambda: f.read(1 << 20), b''):
            h.update(c)
    return h.hexdigest()


def stop(m):
    print('RECEIPT STOP: ' + m); print('RECEIPT VERDICT: FAIL'); sys.exit(2)


def check(path):
    o = json.load(open(path, encoding='utf-8'))
    missing = [k for k in FIELDS if k not in o or o[k] is None]
    bad = o.get('schema') != SCHEMA or o.get('mode') not in ('rehearsal', 'production')
    print('RECEIPT CHECK fields present %d of %d; missing %d; schema and mode %s'
          % (len(FIELDS) - len(missing), len(FIELDS), len(missing), 'bad' if bad else 'ok'))
    ok = not missing and not bad
    print('RECEIPT CHECK VERDICT: %s' % ('PASS' if ok else 'FAIL'))
    return 0 if ok else 2


def build(mode, T, J, writer, out):
    if mode not in ('rehearsal', 'production'):
        stop('mode')
    if os.path.lexists(out):
        stop('output exists')
    F, I = os.path.join(T, 'from243'), os.path.join(T, 'inputs')
    r243 = json.load(open(os.path.join(F, 'receipt243.json'), encoding='utf-8'))
    for k, f in (('scene_sums_sha256', 'scene_sums.txt'), ('coverage_receipt_sha256', 'coverage.out'),
                 ('list_recording_ids_sha256', 'list_recording_ids.json')):
        if r243[k] != sha(os.path.join(F, f)):
            stop('243 digest of %s differs from the pulled file' % f)
    if r243['coverage_identity_sha256'] != open(os.path.join(F, 'identity_sha256.txt'), encoding='utf-8').read().strip():
        stop('243 identity digest differs from the pulled file')
    mc = open(os.path.join(J, 'mcheck.out'), encoding='utf-8').read()
    m = re.search(r'^MANIFEST rows (\d+); recordings (\d+); list recordings (\d+); manifest recordings not in list 0 '
                  r'\(required 0\); list recordings without anchors (\d+); scenes whose digest differs from scene_sums 0', mc, re.M)
    if not m or 'MANIFEST VERDICT: PASS' not in mc:
        stop('manifest check')
    by = open(os.path.join(J, 'bytes.out'), encoding='utf-8').read()
    h = re.search(r'^BYTES 0\.h5: SAME; size \d+ / \d+; sha ([0-9a-f]{64}) / ([0-9a-f]{64})$', by, re.M)
    pv = re.search(r'^BYTES provenance\.jsonl: SAME; size \d+ / \d+; sha ([0-9a-f]{64}) / ([0-9a-f]{64})$', by, re.M)
    if not h or not pv or h.group(1) != h.group(2) or pv.group(1) != pv.group(2):
        stop('bytes stage: 0.h5 or provenance.jsonl not SAME')
    el = json.loads(open(os.path.join(J, 'elig.out'), encoding='utf-8').readline())
    safe_p = os.path.join(T, 'safe', 'safe_keys.json')
    safe = json.load(open(safe_p, encoding='utf-8'))
    man_p = os.path.join(I, 'plan', 'manifest.json')
    man = json.load(open(man_p, encoding='utf-8'))
    plan_a_p = os.path.join(I, 'plan', 'plan_a.json')
    s0 = man['scenes'][0]
    old_prefix = s0['path'][:-len('scenarios/' + s0['export_name'])]
    cpu = next((l.split(':', 1)[1].strip() for l in open('/proc/cpuinfo') if l.startswith('model name')), '')
    import h5py, numpy
    rec = {
        'schema': SCHEMA, 'mode': mode,
        'list_sha256': r243['list_sha256'], 'list_rows': r243['list_rows'],
        'overlap20_entries': r243['overlap20_entries'], 'overlap20_overlap': r243['overlap20_overlap'],
        'input_manifest_sha256': sha(man_p), 'input_manifest_rows': int(m.group(1)),
        'input_manifest_recordings': int(m.group(2)), 'list_recordings_without_anchors': int(m.group(4)),
        'extracted_paths_sha256': r243['extracted_paths_sha256'], 'scene_sums_sha256': r243['scene_sums_sha256'],
        'coverage_identity_sha256': r243['coverage_identity_sha256'], 'coverage_receipt_sha256': r243['coverage_receipt_sha256'],
        'writer_sha256': sha(writer), 'plan_a_sha256': sha(plan_a_p),
        'writer_build_receipt_sha256': sha(os.path.join(T, 'h5', 'build_receipt.json')),
        'h5_sha256': h.group(1), 'h5_b_sha256': h.group(2), 'provenance_sha256': pv.group(1), 'bytes_verdict': 'SAME',
        'eligibility_copy_sha256': sha(os.path.join(I, 'protected_eligibility_param_v1.py')),
        'registered_eligibility_sha256': sha(os.path.join(I, 'eligibility_v1_0_1.py')),
        'registered_counts_sha256': sha(os.path.join(I, 'registered_counts.py')),
        'safe_keys_sha256': sha(safe_p), 'safe_keys_rows': len(safe),
        'qualified': el['qualified'], 'replaceable': el['replaceable'], 'bit_differences': el['bit_differences'],
        'partial_excluded': el['partial_excluded'], 'source_eligibility_failed': el['source_eligibility_failed'],
        'host': {'hostname': socket.gethostname(), 'cpu': cpu, 'python': sys.version.split()[0],
                 'h5py': h5py.__version__, 'numpy': numpy.__version__},
        'inherited_labels': {
            'note': 'labels inherited unchanged from the rehearsed development-set components; not identifiers of '
                    'this build (supplement 02 item 4); the build is identified by the list, root, host and H5 digests',
            'anchor_id_prefix': 'dev15:', 'task_b_csv_name': 'dev_anchors.csv',
            'plan_batch_id': json.load(open(plan_a_p, encoding='utf-8'))['batch_id'], 'writer_old_prefix': old_prefix},
        'build_root': T,
    }
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, 'x', encoding='utf-8') as f:
        json.dump(rec, f, indent=1, sort_keys=True)
    print(json.dumps(rec, indent=1, sort_keys=True))
    print('receipt sha256 %s' % sha(out))
    print('RECEIPT VERDICT: PASS')
    return 0


if __name__ == '__main__':
    if sys.argv[1] == 'check':
        sys.exit(check(sys.argv[2]))
    if sys.argv[1] == 'build':
        sys.exit(build(*sys.argv[2:7]))
    sys.exit(3)
