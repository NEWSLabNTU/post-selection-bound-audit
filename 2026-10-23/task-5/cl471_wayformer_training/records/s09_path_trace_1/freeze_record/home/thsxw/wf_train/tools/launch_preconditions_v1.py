"""CL471 supplement 05: launch preconditions, run by formal_daemon_v3 before EVERY launch (first pair, third seed, any restart).

Read-only, standard library only.  Every section runs and every failure is listed as "CODE: what was expected / found".
Exit 0 and a last line "PRECONDITIONS_OK <config sha256>" only if nothing failed; exit 3 otherwise.

What is checked
  REF     the three references below by their pinned SHA-256 (AutoBot per-batch counts are read from the fetched AutoBot config, not copied)
  FROZEN  the freeze record and every file it names still have the SHA-256 recorded at freeze time
  BATCH   exactly 20 roots, batches 0001..0020 once each and in that order, the same set in the sums list, markers, root record and manifest
  COUNT   every batch equals AutoBot's same batch; the sum and the frozen manifest both have 705,832 records, with distinct keys
  ACCEPT  each root: repack verification 0 differences over the same number of records; receipt manifest marker; acceptance file SHA
  SUMS    file_list.pkl re-hashed against the sums list; 0.h5 SHA taken at freeze equals the sums list
  FIELD   all config fields, none skipped: the ruled values, the per-run values, and every other field equal to the config of the gate that
          passed (gate2b: entry code, sources, environment, budgets)
  APP     the formal application row equals the config
  PATH    the write domain exists, the output root and the stop request do not
Not checked here: the bytes of 0.h5 at launch time (the entry's check_read_binding re-hashes all 20 at every start and refuses), and key-set
equality with AutoBot (CL447's XCHECK).
"""
import argparse
import collections
import hashlib
import json
import os
import re
import sys

PINNED = {
    'autobot': ('refs/autobot_formal-s20261007-v1.json', '4e2cc2363f3483132830b1ac4e94c13fe574d757d9beec197b04af2106160a3f'),
    'gate_config': ('configs/gate2b_s1_pin.json', '489c0f5bd520617c5941ddc8705e2e766bd5872ca5e2813705462249ec2b638c'),
    'gates': ('GATES_PASSED.json', 'de0ec6930922d092cf1a563cff3c45fcb7d91efb302f9358a68bc0b5f2758eb1'),
}
TOTAL_RECORDS = 705832  # Wayformer plan v1.0, line 13
BATCHES = ['%04d' % i for i in range(1, 21)]
PRODUCT = re.compile(r'^train-s02-batch-(\d{4})-wayformer-full(?:-a\d+)?$')
PENDING = '__PENDING_DECISION__'
CARDS = {'gpu1': ('GPU-548f003a-9a75-caeb-c967-b1b0a2eda7fe', '00000001:01:00.0'),
         'mig0': ('MIG-1f985427-c4d5-5325-8248-9d6294931ce8', '00000000:01:00.0')}
SEED_CARDS = {20261006: ('gpu1',), 20261007: ('mig0',), 20261008: ('gpu1', 'mig0')}
# RULINGS_2026-11-21_2026_wayformer_training_settings.md (f1b63f39...) and the registered training settings
RULED = {'precision': '32-true', 'float32_matmul_precision': 'medium', 'deterministic': False, 'benchmark': True, 'pin_memory': True,
         'train_batch_size': 128, 'load_num_workers': 8, 'max_epochs': 150, 'devices': [0], 'strategy': 'auto', 'accelerator': 'gpu',
         'accumulate_grad_batches': 1, 'train_shuffle': False, 'drop_last': False, 'learning_rate': 0.0001, 'lr_scale_with_batch': False,
         'multistep_lr_adapter': 'none', 'num_sanity_val_steps': 0}
PROBLEMS = []


def bad(code, text):
    PROBLEMS.append('%s: %s' % (code, str(text)[:600]))


def sha(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for b in iter(lambda: f.read(1 << 20), b''):
            h.update(b)
    return h.hexdigest()


def no_duplicate_keys(pairs):
    out = {}
    for k, v in pairs:
        if k in out:
            raise ValueError('duplicate JSON key %r' % k)
        out[k] = v
    return out


def load(path):
    with open(path, encoding='utf-8') as f:
        return json.load(f, object_pairs_hook=no_duplicate_keys)


def canon(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False)  # 128, 128.0 and True are three different values here


def batch_of(product):
    m = PRODUCT.match(str(product))
    return m.group(1) if m else 'unrecognized:%s' % product


def check_refs(a, ctx):
    for name, (rel, want) in sorted(PINNED.items()):
        path = os.path.join(a.work, rel)
        got = sha(path) if os.path.isfile(path) else None
        if got != want:
            bad('REF', '%s %s: sha %s, pinned %s' % (name, path, got, want))
        else:
            ctx[name] = load(path)
    if 'autobot' in ctx:
        fields = ctx['autobot']['fields']
        ctx['auto_counts'] = {re.search(r'batch-(\d{4})', r['root_id']).group(1): r['h_count'] for r in fields['train_roots']['value']}
        if sorted(ctx['auto_counts']) != BATCHES or sum(ctx['auto_counts'].values()) != TOTAL_RECORDS:
            bad('REF', 'the AutoBot reference is not 20 batches summing to %d' % TOTAL_RECORDS)
    if 'gates' in ctx and (ctx['gates'].get('gate1_passed') is not True or ctx['gates'].get('pin_memory') is not True):
        bad('REF', 'GATES_PASSED does not say gate 1 passed with pin_memory adopted')


def check_frozen(a, ctx):
    if sha(a.freeze) != a.freeze_sha256:
        bad('FROZEN', 'freeze record %s differs from the sha recorded at freeze' % a.freeze)
    rec = load(a.freeze)
    f = os.path.join(a.work, 'frozen')
    expected = {'manifest': os.path.join(f, 'frozen_h_manifest_f20.jsonl'), 'roots_record': os.path.join(f, 'frozen_roots_f20.json'),
                'train_roots': os.path.join(f, 'train_roots_f20.json'), 'sums': os.path.join(a.lzf, 'SHA256SUMS_LZF.txt')}
    if set(rec.get('files', {})) != set(expected):
        bad('FROZEN', 'freeze record names %s, expected %s' % (sorted(rec.get('files', {})), sorted(expected)))
        return
    for name, path in sorted(expected.items()):
        item = rec['files'][name]
        got = sha(path) if os.path.isfile(path) else None
        if item.get('path') != path or got != item.get('sha256'):
            bad('FROZEN', '%s %s: sha %s, recorded at freeze %s at %s' % (name, path, got, item.get('sha256'), item.get('path')))
    ctx['frozen'] = rec['files']
    ctx['train_roots'] = load(expected['train_roots'])
    ctx['roots_record'] = load(expected['roots_record'])['roots']
    sums = []
    for line in open(expected['sums'], encoding='utf-8').read().splitlines():
        m = re.match(r'^([0-9a-f]{64}) [ *](\S+)$', line)
        if m:
            sums.append((m.group(2), m.group(1)))
        else:
            bad('SUMS', 'unreadable line %r' % line[:120])
    ctx['sums'] = sums


def check_batch_set(a, ctx, roots, where):
    names = [r['root_id'] for r in roots]
    batches = [batch_of(p) for p in names]
    if batches != BATCHES:
        bad('BATCH', '%s: %d roots; missing %s; repeated %s; unexpected %s; in order %s'
            % (where, len(names), sorted(set(BATCHES) - set(batches)), sorted(b for b, n in collections.Counter(batches).items() if n > 1),
               sorted(set(batches) - set(BATCHES)), batches == sorted(batches)))
    marks = sorted(n[:-3] for n in os.listdir(a.markers) if n.endswith('.ok'))
    if marks != sorted(names):
        bad('BATCH', '%s: differs from the .ok markers: only in markers %s; only in roots %s; %d markers, %d roots'
            % (where, sorted(set(marks) - set(names)), sorted(set(names) - set(marks)), len(marks), len(names)))
    failed = sorted(n for n in os.listdir(a.markers) if n.endswith(('.FAILED', '.running')))
    if failed:
        bad('BATCH', 'unfinished or failed repack markers %s' % failed)
    listed = sorted(p for p, _ in ctx['sums'])
    if listed != sorted('%s/%s' % (p, n) for p in names for n in ('0.h5', 'file_list.pkl')):
        bad('BATCH', '%s: the sums list does not name exactly these roots (%d lines)' % (where, len(listed)))


def check_counts(a, ctx, roots, where):
    auto = ctx['auto_counts']
    for r in roots:
        b = batch_of(r['root_id'])
        if canon(r.get('h_count')) != canon(auto.get(b)):
            bad('COUNT', '%s: batch %s has %r records, AutoBot %r' % (where, b, r.get('h_count'), auto.get(b)))
    total = sum(r['h_count'] for r in roots)
    if total != TOTAL_RECORDS:
        bad('COUNT', '%s: sum %d, required %d' % (where, total, TOTAL_RECORDS))


def check_data(a, ctx):
    roots, record, sums = ctx['train_roots'], ctx['roots_record'], dict(ctx['sums'])
    check_batch_set(a, ctx, roots, 'frozen train roots')
    check_counts(a, ctx, roots, 'frozen train roots')
    if [r['root_id'] for r in record] != [r['root_id'] for r in roots]:
        bad('BATCH', 'the frozen root record and the train roots differ in roots or order')
    by_id = {r['root_id']: r for r in record}
    for r in roots:
        p = r['root_id']
        d = os.path.join(a.lzf, p)
        want = {'root_id': p, 'artifact_sha256': sums.get(p + '/0.h5'), 'train_data_path': '%s/%s' % (p, os.path.basename(a.lzf)),
                'h5_dir': d, 'h_count': r.get('h_count'), 'max_data_num': None, 'starting_frame': 0}
        if canon(r) != canon(want):
            bad('SUMS', '%s: train root row differs from the sums list or the fixed layout' % p)
        frozen = by_id.get(p, {})
        if (frozen.get('artifact_sha256') != sums.get(p + '/0.h5') or frozen.get('file_list_sha256') != sums.get(p + '/file_list.pkl')
                or frozen.get('h5_name') != '0.h5'):
            bad('SUMS', '%s: frozen root record differs from the sums list' % p)
        listing = os.path.join(d, 'file_list.pkl')
        if not os.path.isfile(listing) or sha(listing) != sums.get(p + '/file_list.pkl'):
            bad('SUMS', '%s: file_list.pkl differs from the sums list' % p)
        if not os.path.isfile(os.path.join(d, '0.h5')):
            bad('SUMS', '%s: 0.h5 is absent' % p)
        acc = frozen.get('acceptance') or {}
        basis = acc.get('basis') or {}
        if acc.get('state') != 'ACCEPTED' or not os.path.isfile(str(basis.get('path'))) or sha(basis['path']) != basis.get('sha256'):
            bad('ACCEPT', '%s: acceptance basis absent or changed' % p)
            continue
        doc = load(basis['path'])
        if doc.get('root_id') != p or doc.get('records') != r.get('h_count') or doc.get('lzf_h5_sha256') != sums.get(p + '/0.h5'):
            bad('ACCEPT', '%s: acceptance file is about another root, count or file' % p)
        xm = os.path.join(a.xfer_markers, p + '.verified')
        receipt = open(xm).read().strip() if os.path.isfile(xm) else ''
        if not re.match(r'^[0-9a-f]{64}$', receipt) or receipt != doc.get('receipt_manifest_sha256_matched_on_142'):
            bad('ACCEPT', '%s: receipt manifest marker absent or changed' % p)
        ok = os.path.join(a.markers, p + '.ok')
        lines = dict(l.split(' ', 1) for l in open(ok).read().splitlines() if l.startswith(('REPACK ', 'VERIFY '))) if os.path.isfile(ok) else {}
        v, k = json.loads(lines.get('VERIFY', '{}')), json.loads(lines.get('REPACK', '{}'))
        if v.get('differences') != 0 or v.get('groups_compared') != r.get('h_count') or k.get('dst') != os.path.join(d, '0.h5'):
            bad('ACCEPT', '%s: repack verification is not 0 differences over %s records of this file' % (p, r.get('h_count')))


def check_manifest(a, ctx):
    auto, per, keys = ctx['auto_counts'], collections.Counter(), set()
    artifact = {r['root_id']: r['artifact_sha256'] for r in ctx['train_roots']}
    n = wrong = 0
    with open(os.path.join(a.work, 'frozen', 'frozen_h_manifest_f20.jsonl'), encoding='utf-8') as f:
        for line in f:
            if not line.strip():
                wrong += 1
                continue
            r = json.loads(line)
            n += 1
            p, key = r['root_id'], r['record_key']
            per[p] += 1
            keys.add(key)
            if artifact.get(p) != r['artifact_sha256'] or r['h5_name'] != '0.h5' or not key.startswith('train-s02-batch-%s_sample-' % batch_of(p)):
                wrong += 1
    if n != TOTAL_RECORDS:
        bad('COUNT', 'frozen manifest has %d rows, required %d' % (n, TOTAL_RECORDS))
    if len(keys) != n:
        bad('COUNT', 'frozen manifest has %d rows but %d distinct keys' % (n, len(keys)))
    if wrong:
        bad('COUNT', 'frozen manifest: %d rows of another root, file or batch' % wrong)
    if sorted(batch_of(p) for p in per) != BATCHES:
        bad('BATCH', 'frozen manifest does not hold batches 0001..0020 once each')
    for p, c in sorted(per.items()):
        if c != auto.get(batch_of(p)):
            bad('COUNT', 'frozen manifest: %s has %d rows, AutoBot %r' % (p, c, auto.get(batch_of(p))))


def expected_fields(a, ctx, rid):
    gate = {k: v['value'] for k, v in ctx['gate_config']['fields'].items()}
    auto = {k: v.get('value') for k, v in ctx['autobot']['fields'].items()}
    uuid, bus = CARDS[a.card]
    env = dict(gate['required_process_env'], CUDA_VISIBLE_DEVICES=uuid, PYTHONHASHSEED=str(a.seed))
    e = dict(gate)
    e.update(RULED)
    e.update({
        'run_phase': 'formal', 'run_identity': rid, 'exp_name': 'cl471-' + rid, 'test_application': PENDING,
        'segment': PENDING, 'coverage_declared': PENDING,
        'seed': a.seed, 'data_order_seed': a.seed, 'first_seed_lineage_sha256': None,
        'required_process_env': env, 'gpu_bus_id': bus,
        'output_dir': os.path.join(a.out, rid), 'write_domain': a.out,
        'cache_path': os.path.dirname(a.lzf), 'h5_path_map': dict(gate['h5_path_map'], to_prefix=a.lzf),
        'formal_stage_cap_bytes': 3 * gate['budget_reservation_bytes'],
        'formal_run_application': {'path': a.application, 'sha256': a.application_sha256},
        'controlled_stop': {'control_path': os.path.join(a.work, 'control', '%s.stop_request.json' % rid)},
        'preregistered_recovery_reasons': auto['preregistered_recovery_reasons'],
        'train_roots': ctx['train_roots'],
        'frozen_h_manifest': ctx['frozen']['manifest'], 'frozen_root_record': ctx['frozen']['roots_record'],
    })
    return e


def check_config(a, ctx):
    if a.seed not in SEED_CARDS or a.card not in SEED_CARDS[a.seed] or a.version < 1:
        bad('FIELD', 'seed %r on card %r version %r is not in the ruled schedule' % (a.seed, a.card, a.version))
        return
    rid = 'formal-s%d-v%d' % (a.seed, a.version)
    if sha(a.config) != a.config_sha256:
        bad('FROZEN', 'config %s differs from the sha recorded when it was generated' % a.config)
    doc = load(a.config)
    if set(doc) != {'schema', 'status', 'notice', 'fields'} or doc.get('schema') != ctx['gate_config']['schema'] or doc.get('status') != 'CL471_FORMAL':
        bad('FIELD', 'top level of the config differs')
    if any(set(v) != {'value'} for v in doc['fields'].values()):
        bad('FIELD', 'a config field has keys other than value')
    got = {k: v.get('value') for k, v in doc['fields'].items()}
    ctx['config'] = got
    roots = got.get('train_roots')
    if isinstance(roots, list):  # named separately so a wrong batch set or count says so, beside the FIELD line
        check_batch_set(a, ctx, roots, 'config train roots')
        check_counts(a, ctx, roots, 'config train roots')
    want = expected_fields(a, ctx, rid)
    for k in sorted(set(want) | set(got)):
        if k not in got:
            bad('FIELD', '%s: absent' % k)
        elif k not in want:
            bad('FIELD', '%s: not a field of the gated config' % k)
        elif canon(got[k]) != canon(want[k]):
            bad('FIELD', '%s: found %s, required %s' % (k, canon(got[k])[:160], canon(want[k])[:160]))
    ctx['fields_compared'] = len(set(want) | set(got))


def check_application(a, ctx):
    if sha(a.application) != a.application_sha256:
        bad('FROZEN', 'application %s differs from the sha recorded when it was generated' % a.application)
    doc, cfg = load(a.application), ctx['config']
    if doc.get('stage_name') != cfg.get('stage_name') or doc.get('formal_stage_cap_bytes') != cfg.get('formal_stage_cap_bytes'):
        bad('APP', 'stage or cap differs from the config')
    runs = doc.get('runs') or []
    if len(runs) != 1:
        bad('APP', '%d runs in the application, expected 1' % len(runs))
        return
    for k, v in runs[0].items():
        if canon(cfg.get(k)) != canon(v):
            bad('APP', '%s differs from the config' % k)


def check_paths(a, ctx):
    cfg = ctx['config']
    if not os.path.isdir(a.out):
        bad('PATH', 'write domain %s does not exist (the entry cannot read its free space)' % a.out)
    if os.path.lexists(cfg['output_dir']):
        bad('PATH', 'output root %s already exists' % cfg['output_dir'])
    if os.path.lexists(cfg['controlled_stop']['control_path']):
        bad('PATH', 'a stop request is already at %s' % cfg['controlled_stop']['control_path'])


def main():
    p = argparse.ArgumentParser()
    for name in ('work', 'lzf', 'out', 'markers', 'xfer-markers', 'freeze', 'freeze-sha256', 'config', 'config-sha256', 'application', 'application-sha256', 'card'):
        p.add_argument('--' + name, required=True)
    p.add_argument('--seed', type=int, required=True)
    p.add_argument('--version', type=int, required=True)
    a = p.parse_args()
    ctx = {}
    for section in (check_refs, check_frozen, check_data, check_manifest, check_config, check_application, check_paths):
        try:
            section(a, ctx)
        except Exception as exc:
            bad('ERROR', '%s could not complete: %r' % (section.__name__, exc))
    compared = {'seed': a.seed, 'card': a.card, 'version': a.version, 'roots': len(ctx.get('train_roots', [])),
                'sums_lines': len(ctx.get('sums', [])), 'config_fields_compared': ctx.get('fields_compared'),
                'records_required': TOTAL_RECORDS}
    print('COMPARED ' + json.dumps(compared, sort_keys=True))
    for line in PROBLEMS:
        print('REFUSE ' + line)
    if PROBLEMS:
        print('PRECONDITIONS_REFUSED %d' % len(PROBLEMS))
        return 3
    print('PRECONDITIONS_OK %s' % a.config_sha256)
    return 0


if __name__ == '__main__':
    sys.exit(main())
