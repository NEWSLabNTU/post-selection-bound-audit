"""Derive build_inputs_split.py from the delivered build_dev_inputs.py by exact replacements, and write the two fact files and the package.
usage: python -B make_split_builder.py        refuses to overwrite"""
import hashlib
import io
import json
import shutil
import tarfile
from pathlib import Path

H = Path(__file__).resolve().parent.parent
DEV = H.parent / 'mtr_dev_input_20261212'
sha = lambda b: hashlib.sha256(b).hexdigest()
src = (DEV / 'tools/build_dev_inputs.py').read_bytes()
assert sha(src) == '5287d048b3225b1b8057ac62f489ffeacab11444411948754f13a48fcac03599'
t = src.decode('utf-8')


def sub(a, b):
    global t
    if t.count(a) != 1:
        raise SystemExit('%d matches: %r' % (t.count(a), a[:90]))
    t = t.replace(a, b)


sub('"""MTR nuPlan development inputs for every registered window: scene store on 241 -> accepted single-window entry -> one input per window.\n',
    '"""MTR nuPlan inputs of one split (dev | heldout) for every window of its scene manifest; derived from build_dev_inputs.py 5287d048.\n\n'
    'Differences: the window list, its order and the window ids come from the scene manifest alone; the member reference is the 14-slot AutoBot\n'
    'cache of the split (first 14 objects and the set of all objects); a held-out build needs a release file named by digest in the registration and\n'
    'opens nothing before that check; standard output carries counts and digests only.\n')
sub('usage (see FACTS for every path and digest):\n  build_dev_inputs.py run --facts F --facts-sha256 H --registration R --registration-sha256 H --select a1|fixed32|all --out DIR [--workers N]\n'
    '  build_dev_inputs.py packet --facts F --facts-sha256 H --out DIR        (the raw packet of a1 through the same code on this machine)\n'
    'Out: windows/<window_id>/{history.npz,INPUT.json}, WINDOWS.jsonl, RESULT.json.  A window that differs from its references stops the run.\n',
    'usage: build_inputs_split.py --facts F --facts-sha256 H --registration R --registration-sha256 H --select fixed32|all --out DIR [--workers N]\n'
    'Out: windows/<window_id>/{history.npz,INPUT.json}, WINDOWS.jsonl, RECEIPT.json.  A window that differs from its reference stops the run.\n')
sub("BLOCKED = re.compile(r'truth|sealed|heldout|held_out|confirmation|judge?ment', re.I)\n",
    "BLOCKED = {'dev': re.compile(r'truth|sealed|heldout|held_out|confirmation|judge?ment', re.I), 'heldout': re.compile(r'truth|sealed|confirmation|judge?ment', re.I)}\n"
    "EVENT = {'dev': 'MTR nuPlan development input build, not a read', 'heldout': 'MTR nuPlan held-out input build, not a read'}\n")
sub("    if '/' in name or not row['path'].endswith('/scenarios/' + name) or BLOCKED.search(row['path']):\n",
    "    if '/' in name or not row['path'].endswith('/scenarios/' + name):\n")
sub("    if path.parent != root / 'scenarios' or BLOCKED.search(str(path)):\n", "    if path.parent != root / 'scenarios' or BLOCKED[G['facts']['split']].search(str(path)):\n")
a, z = t.index('def compare_rows(arrays, cache_file, want):\n'), t.index('def write_window(directory, arrays, meta):\n')
t = t[:a] + '''def window_key(row):
    key = {'recording_id': row['recording_id'], 'anchor_us': int(row['actual_anchor_timestamp_us']), 'center_id': 'ego'}
    text = json.dumps(key, ensure_ascii=False, allow_nan=False, sort_keys=True, separators=(',', ':'))
    return key, hashlib.sha256(text.encode('utf-8')).hexdigest()


def reference_rows(facts):
    """Object ids of the split's 14-slot cache: composite key -> its index row."""
    root, out = Path(facts['reference_cache']), {}
    raw = (root / 'WINDOWS.jsonl').read_bytes()
    if hashlib.sha256(raw).hexdigest() != facts['reference_windows_sha256']:
        raise ValueError('reference cache index')
    for line in raw.decode('utf-8').splitlines():
        r = json.loads(line)
        out[r['window_id']] = {'meta_file': r['meta_file'], 'meta_sha256': r['meta_sha256']}
    return out


def same_members(slots, cands, ref):
    """The 14-slot predictor sees the same scene: same nearest 14 objects in the same order, same set of all objects."""
    data = (Path(G['facts']['reference_cache']) / ref['meta_file']).read_bytes()
    if hashlib.sha256(data).hexdigest() != ref['meta_sha256']:
        raise ValueError('reference meta digest')
    m = json.loads(data)
    ours = [s for s in slots[1:] if s is not None] + list(cands)
    theirs = [s for s in m['slot_ids'][1:] if s is not None] + list(m['cand_ids'])
    return slots[0] == m['slot_ids'][0] and ours[:14] == theirs[:14] and sorted(ours) == sorted(theirs) and len(set(ours)) == len(ours)


''' + t[z:]
sub("'producer': 'build_dev_inputs.py: run_raw_window.py b08156c4 definitions on the archived development scene, history only',",
    "'producer': 'build_inputs_split.py: run_raw_window.py b08156c4 definitions on the archived %s scene, history only' % G['facts']['split'],")
a, z = t.index('def one(job):\n'), t.index('def init(facts):\n')
t = t[:a] + '''def one(job):
    i, row, ref, out = job
    t = time.time()
    try:
        key, wid = window_key(row)
        scene, facts = history_scene(row)
        arrays, slots, cands, ctype, valid = project(scene)
        meta = {'window_id': wid, 'target_id': 'ego', 'slot_ids': slots, 'cand_ids': cands, 'center_objects_type': ctype,
                'dataset_name': 'nuplan', 'frame': G['R'].entry.FRAME, 'window_key': key, 'scenario_id': row['scenario_id'],
                'source_scene_sha256': row['sha256']}
        want, npz = write_window(Path(out) / 'windows' / wid, arrays, meta)
        return dict(index=i, window_id=wid, input_sha256=want, history_sha256=npz, bytes=os.path.getsize(Path(out) / 'windows' / wid / 'history.npz'),
                    members_equal_reference=same_members(slots, cands, ref), n_slots=sum(s is not None for s in slots),
                    n_candidates=len(cands), history_valid=valid, seconds=round(time.time() - t, 2), **facts)
    except Exception as e:
        return dict(index=i, window_id=window_key(row)[1], error=repr(e), trace=traceback.format_exc()[-1500:])


''' + t[z:]
a, z = t.index('def select(scenes, windows, which):\n'), t.index('def finish(out, a, facts, rows, bad, n, begun):\n')
t = t[:a] + '''def authorised(a, facts):
    """Checked before the scene manifest, the reference cache or any scene is opened."""
    reg = bound_json(a.registration, a.registration_sha256)
    split = facts['split']
    if (reg.get('event'), reg.get('split'), reg.get('host'), reg.get('labels')) != (EVENT[split], split, 241, 'none') or a.select not in reg['selections'] \\
            or reg['facts_sha256'] != a.facts_sha256:
        raise SystemExit('REFUSED: registration')
    if split == 'heldout':
        path, want = reg.get('release'), reg.get('release_sha256')
        if not path or not want or not Path(path).is_file() or sha_file(path) != want:
            raise SystemExit('REFUSED: no held-out release')
        text = Path(path).read_text(encoding='utf-8')
        if facts['scene_manifest_sha256'] not in text or a.facts_sha256 not in text:
            raise SystemExit('REFUSED: the release does not name this scene manifest and these facts')
    return reg


def run(a, facts):
    authorised(a, facts)
    setup(facts)
    scenes = bound_json(facts['scene_manifest'], facts['scene_manifest_sha256'])['scenes']
    n = len(scenes)
    if n != facts['windows_total'] or len({window_key(r)[1] for r in scenes}) != n:
        raise SystemExit('REFUSED: scene count or duplicate window')
    ref = reference_rows(facts)
    ids = ['%s|%d|ego' % (r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in scenes]      # cl131.common.window_id
    if set(ids) != set(ref):
        raise SystemExit('REFUSED: the reference cache covers other windows')
    chosen = {'fixed32': [k * n // FIXED for k in range(FIXED)], 'all': list(range(n))}[a.select]
    out = Path(a.out)
    out.mkdir(parents=True)
    begun = time.time()
    jobs = [(i, scenes[i], ref[ids[i]], str(out)) for i in chosen]
    rows, bad = [], []
    with multiprocessing.get_context('spawn').Pool(a.workers, initializer=init, initargs=(facts,)) as pool, open(out / 'WINDOWS.jsonl', 'w', encoding='utf-8') as f:
        for r in pool.imap(one, jobs, chunksize=1):
            rows.append(r)
            f.write(json.dumps(r, sort_keys=True, ensure_ascii=False) + '\\n')
            f.flush()
            if 'error' in r or not r['members_equal_reference']:
                bad.append(r['index'])
                pool.terminate()
                break
            if len(rows) % 100 == 0:
                print(json.dumps({'done': len(rows), 'of': len(jobs), 'seconds': round(time.time() - begun)}), flush=True)
    finish(out, a, facts, rows, bad, len(jobs), begun)
    return 0 if not bad and len(rows) == len(jobs) else 3


''' + t[z:]
sub("    result = dict(status='PASS'", "    result = dict(schema='cl829-mtr-input-build-receipt-v1', split=facts['split'], scene_manifest_sha256=facts['scene_manifest_sha256'],\n"
    "                  reference_windows_sha256=facts['reference_windows_sha256'], labels_read=False, future_written=False,\n"
    "                  actions=sum(1 + (r['n_slots'] - 1) * (1 + r['n_candidates']) for r in good), replaceable=sum(r['n_slots'] == 32 and r['n_candidates'] > 0 for r in good),\n"
    "                  window_order_sha256=hashlib.sha256(''.join(r['window_id'] + '\\n' for r in good).encode()).hexdigest(), status='PASS'")
sub("    save_json(out / 'RESULT.json', result)\n", "    save_json(out / 'RECEIPT.json', result)\n")
a, z = t.index('def packet(a, facts):\n'), t.index('def main():\n')
t = t[:a] + t[z:]
sub("    p.add_argument('mode', choices=('run', 'packet'))\n", '')
sub("    p.add_argument('--registration')\n    p.add_argument('--registration-sha256')\n    p.add_argument('--select', choices=('a1', 'fixed32', 'all'))\n",
    "    p.add_argument('--registration', required=True)\n    p.add_argument('--registration-sha256', required=True)\n    p.add_argument('--select', choices=('fixed32', 'all'), required=True)\n")
sub("    if BLOCKED.search(a.out):\n        raise SystemExit('REFUSED: out path')\n    facts = bound_json(a.facts, a.facts_sha256)\n    return run(a, facts) if a.mode == 'run' else packet(a, facts)\n",
    "    os.umask(0o077)\n    facts = bound_json(a.facts, a.facts_sha256)\n    if BLOCKED[facts['split']].search(a.out):\n        raise SystemExit('REFUSED: out path')\n    return run(a, facts)\n")


def put(p, b):
    if p.exists():
        raise SystemExit('exists: %s' % p)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_bytes(b)
    print(sha(b), p.relative_to(H).as_posix())


put(H / 'tools/build_inputs_split.py', t.encode('utf-8'))
