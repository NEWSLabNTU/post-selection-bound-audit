# -*- coding: utf-8 -*-
"""CL107 part A: the freeze equivalence table, built only from the repack status evidence already on this machine.

Reads, for each evidence directory (.../read_NN/attempt_NN/files), its FILE_NAME_MAP.json, and through it the done records,
the verify outputs and rows.jsonl the status reads saved; every saved file is checked against the SHA-256 and size the map
gives before it is used.  The old 0.h5 SHA of every root must equal train_roots[*].artifact_sha256 of the formal application
v2, or the script stops and writes nothing.  Each row also carries the root's original basis (原依据) from the v2 roots table
T8_ROOTS_FINAL.json (SHA-checked): basis path and SHA, and for a CLOSED_RESIDUAL root accepted by ruling the fixed note.  A root with no done record is written as 待填 with the reason; nothing is guessed.
Rerun after the rest phase ends to fill the rest.  Local only: no server, no H5 read.

usage: python -B make_addendum.py [--evidence DIR ...] [--application PATH --application-sha SHA] [--roots-table PATH --roots-sha SHA] [--out DIR]
exit: 0 table written; 3 stopped (a binding or a check failed; nothing written)."""
import argparse
import glob
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
APPLICATION_REL = 'cl98_server_test_d0_tools/cl99_formal/FORMAL_RUN_APPLICATION_v2.md'
APPLICATION_SHA = '943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3'
ROOTS_TABLE_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'  # read for each root's original basis (原依据)
ROOTS_TABLE_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'  # T8_ROOTS_FINAL.json, what each done record binds
OLD_MANIFEST_SHA = 'a5a28b884f8a0f97400a5a8ba7b73926266db347093617377c12929bf2772430'  # formal-s20261006-main sample_manifest.jsonl
ORDER_ONLY_SHA = '5aa2b4b54a6b621d361b33bfddfae3cd2f29927fca5a45cd671376b444413543'  # the one shared precheck --order-only output (r5, review E3)
ORDER_ONLY_ROWS = 705832
EVIDENCE_GLOBS = ('cl104_repack/evidence/repack_status_pilot/read_*/attempt_*/files',
                  'cl104_repack/evidence/repack_status_rest/read_*/attempt_*/files')
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
NEW_BASE = P + '/data/h5_trainorder/'
PENDING = '待填'
CLOSED_RESIDUAL_NOTE = '原为 CLOSED_RESIDUAL 经裁定接收，重排只改物理布局，不改变内容与接收条件'
SCHEMA = 'cl107-equivalence-table-v0'


class Stop(Exception):
    pass


def sha_file(path):
    h = hashlib.sha256()
    with open(path, 'rb') as fh:
        for block in iter(lambda: fh.read(1 << 20), b''):
            h.update(block)
    return h.hexdigest()


def read_json_lines(path):
    with open(path, 'rb') as fh:
        return [json.loads(line) for line in fh.read().decode('utf-8').splitlines() if line.strip()]


def application_roots(path, want_sha):
    """train_roots[i].{root_id,artifact_sha256,h_count} from the a3 table of the application text, in its order."""
    got = sha_file(path)
    if got != want_sha:
        raise Stop('application %s SHA %s, bound %s' % (path, got, want_sha))
    cells = {}
    pat = re.compile(r'^\| `\[(\d+)\]\.(root_id|artifact_sha256|h_count)` \| `(.*)` \|\s*$')
    with open(path, 'rb') as fh:
        for line in fh.read().decode('utf-8').splitlines():
            m = pat.match(line)
            if m:
                key = (int(m.group(1)), m.group(2))
                if key in cells:
                    raise Stop('application: %s[%d] written twice' % (m.group(2), key[0]))
                cells[key] = json.loads(m.group(3))
    n = 1 + max([i for i, _ in cells] or [-1])
    roots = []
    for i in range(n):
        try:
            roots.append({'index': i, 'root_id': cells[(i, 'root_id')], 'artifact_sha256': cells[(i, 'artifact_sha256')], 'h_count': cells[(i, 'h_count')]})
        except KeyError as exc:
            raise Stop('application: train_roots[%d] lacks %s' % (i, exc.args[0][1]))
    if not roots:
        raise Stop('application: no train_roots rows found')
    return roots


def original_bases(path, want_sha):
    """root_id -> the v2 roots table's basis for that root (原依据), with the states it was taken under."""
    got = sha_file(path)
    if got != want_sha:
        raise Stop('roots table %s SHA %s, bound %s' % (path, got, want_sha))
    with open(path, 'rb') as fh:
        doc = json.loads(fh.read().decode('utf-8'))
    out = {}
    for r in doc['roots']:
        basis = r.get('basis') or {}
        row = {'path': basis.get('path'), 'sha256': basis.get('sha256'), 'basis_kind': r.get('basis_kind'), 'ledger_state': r.get('ledger_state'),
               'acceptance_state': r.get('acceptance_state')}
        if (r.get('ledger_state'), r.get('acceptance_state')) == ('CLOSED_RESIDUAL', 'ACCEPTED'):
            row['note'] = CLOSED_RESIDUAL_NOTE
        out[r['root_id']] = row
    return out


def default_evidence():
    found = []
    for pattern in EVIDENCE_GLOBS:
        found += sorted(glob.glob(os.path.join(T5, pattern)))
    return found


class Evidence:
    """One files/ directory: every map entry is checked before use."""

    def __init__(self, files_dir):
        self.dir = os.path.abspath(files_dir)
        self.map_path = os.path.join(self.dir, 'FILE_NAME_MAP.json')
        with open(self.map_path, 'rb') as fh:
            self.map = json.loads(fh.read().decode('utf-8'))
        self.map_sha = sha_file(self.map_path)
        self.checked = {}
        for remote, spec in sorted(self.map.items()):
            local = os.path.join(self.dir, spec['saved_name'])
            if os.path.basename(spec['saved_name']) != spec['saved_name']:
                raise Stop('%s: saved name %r is not a plain file name' % (self.map_path, spec['saved_name']))
            if not os.path.isfile(local):
                raise Stop('%s: %s is listed but missing' % (self.map_path, spec['saved_name']))
            got, size = sha_file(local), os.path.getsize(local)
            if got != spec['sha256'] or size != spec['size']:
                raise Stop('%s: %s has SHA %s size %d, the map says %s size %d' % (self.map_path, spec['saved_name'], got, size, spec['sha256'], spec['size']))
            self.checked[remote] = {'local': local, 'sha256': got, 'size': size}

    def by_suffix(self, suffix):
        return [(remote, v) for remote, v in self.checked.items() if remote.endswith(suffix)]


def rel(path):
    try:
        return os.path.relpath(path, T5).replace(os.sep, '/')
    except ValueError:
        return path


def collect(evidences):
    done, verify_by_sha, committed, reserved = {}, {}, {}, {}
    for ev in evidences:
        for remote, v in ev.by_suffix('.json'):
            if '/done/' not in remote:
                continue
            rid = os.path.basename(remote)[:-len('.json')]
            prev = done.get(rid)
            if prev and prev['sha256'] != v['sha256']:
                raise Stop('%s: two different done records (%s, %s)' % (rid, prev['local'], v['local']))
            if not prev:
                done[rid] = dict(v, remote=remote)
        for remote, v in ev.by_suffix('.jsonl'):
            if '/verify/' in remote:
                verify_by_sha.setdefault(v['sha256'], dict(v, remote=remote))
            elif remote.endswith('/rows.jsonl'):
                for row in read_json_lines(v['local']):
                    rid = row.get('root_id')
                    if row.get('kind') == 'committed':
                        item = {'row': row, 'file': dict(v, remote=remote)}
                        prev = committed.get(rid)
                        if prev and prev['row'] != row:
                            raise Stop('%s: two different committed rows' % rid)
                        committed.setdefault(rid, item)
                    elif row.get('kind') == 'reserved':
                        reserved.setdefault(rid, row)
    return done, verify_by_sha, committed, reserved


def shared_order_only(evidences, want_sha):
    """r5 (review E3): the one shared precheck --order-only output, checked once here (not twenty times): the latest evidence
    directory holding job/order_only.jsonl, its SHA (already matched against FILE_NAME_MAP), the replay row (passed, 705,832 rows
    each way, 0 mismatched) and the verdict row (order-only, passed).  Any failure stops the table."""
    found = None
    for ev in reversed(evidences):
        hits = ev.by_suffix('/job/order_only.jsonl')
        if hits:
            found = dict(hits[0][1], remote=hits[0][0])
            break
    if found is None:
        raise Stop('no job/order_only.jsonl in the evidence')
    if found['sha256'] != want_sha:
        raise Stop('order_only.jsonl %s SHA %s, bound %s' % (found['local'], found['sha256'], want_sha))
    rows = read_json_lines(found['local'])
    replay = [r for r in rows if r.get('kind') == 'order_replay']
    verdict = [r for r in rows if r.get('kind') == 'verdict']
    if len(replay) != 1 or len(verdict) != 1:
        raise Stop('order_only.jsonl: %d replay rows and %d verdict rows' % (len(replay), len(verdict)))
    rp, vd = replay[0], verdict[0]
    if not (rp.get('passed') is True and rp.get('mismatched_rows') == 0
            and rp.get('expected_rows') == rp.get('manifest_rows') == rp.get('replay_rows') == ORDER_ONLY_ROWS
            and vd.get('passed') is True and vd.get('mode') == 'order-only'):
        raise Stop('order_only.jsonl does not show a passed %d-row replay with 0 mismatches: %r %r' % (ORDER_ONLY_ROWS, rp, vd))
    return {'path': rel(found['local']), 'sha256': found['sha256'], 'server_path': found['remote'], 'replay_rows': rp.get('replay_rows'),
            'mismatched_rows': rp.get('mismatched_rows'), 'seed': rp.get('seed'), 'passed': True,
            'note': '一次共享结果：剩余阶段预检时运行一次 --order-only，只读原始 file_list；各根 done 的 order_only_same_inputs 都是它的副本（0007 来自 pilot 预检，字节相同）'}


def root_row(app_root, done, verify_by_sha, committed, reserved, original, shared_sha):
    rid = app_root['root_id']
    base = {'root_id': rid, 'h_count': app_root['h_count'], 'old_h5_sha256_application_v2': app_root['artifact_sha256'], 'original_basis': original}
    if rid not in done:
        if rid in committed:
            why = '已 committed（token %s），证据中尚无 done 记录与 verify 输出' % committed[rid]['row'].get('token')
        elif rid in reserved:
            why = '已 reserved（token %s），证据中尚无 committed、done 与 verify' % reserved[rid].get('token')
        else:
            why = '证据中没有该根的任何记录（剩余阶段尚未处理到或尚未读取）'
        return dict(base, status=PENDING, pending_reason=why)
    d_file = done[rid]
    with open(d_file['local'], 'rb') as fh:
        d = json.loads(fh.read().decode('utf-8'))
    problems = []
    if d.get('root_id') != rid:
        problems.append('done root_id %r' % d.get('root_id'))
    if d.get('roots_table_sha256') != ROOTS_TABLE_SHA or d.get('manifest_sha256') != OLD_MANIFEST_SHA:
        problems.append('done binds roots table %s / manifest %s' % (d.get('roots_table_sha256'), d.get('manifest_sha256')))
    v_file = verify_by_sha.get((d.get('verify') or {}).get('output_sha256'))
    if v_file is None:
        problems.append('the verify output bound by the done record (%s) is not in the evidence' % (d.get('verify') or {}).get('output_sha256'))
    if problems:
        raise Stop('%s: %s' % (rid, '; '.join(problems)))
    vrows = read_json_lines(v_file['local'])
    summary = [r for r in vrows if r.get('root_id') == rid and 'old_h5_sha256' in r]
    verdict = [r for r in vrows if r.get('kind') == 'verdict']
    if len(summary) != 1 or len(verdict) != 1:
        raise Stop('%s: verify output has %d summary rows and %d verdict rows' % (rid, len(summary), len(verdict)))
    s, vd = summary[0], verdict[0]
    bad = []  # r5 (review E3): evidence_valid, required of every filled root; any failure stops the table
    if s.get('passed') is not True or vd.get('passed') is not True:
        bad.append('summary passed %r, verdict passed %r' % (s.get('passed'), vd.get('passed')))
    if s.get('problem_count') != 0:
        bad.append('problem_count %r' % (s.get('problem_count'),))
    if vd.get('root') != rid or vd.get('mode') != 'root':
        bad.append('verdict root %r mode %r' % (vd.get('root'), vd.get('mode')))
    oo_sha = (d.get('order_only_same_inputs') or {}).get('output_sha256')
    if oo_sha != shared_sha:
        bad.append('order_only_same_inputs output %r is not the shared order-only result %s' % (oo_sha, shared_sha))
    if bad:
        raise Stop('%s: evidence not valid: %s' % (rid, '; '.join(bad)))
    if s['old_h5_sha256'] != app_root['artifact_sha256']:
        raise Stop('%s: old 0.h5 SHA %s differs from application v2 artifact_sha256 %s' % (rid, s['old_h5_sha256'], app_root['artifact_sha256']))
    if s.get('samples') != app_root['h_count']:
        raise Stop('%s: verify read %r samples, application h_count %d' % (rid, s.get('samples'), app_root['h_count']))
    if s.get('new_h5_sha256') != (d.get('repack') or {}).get('new_h5_sha256'):
        raise Stop('%s: new 0.h5 SHA differs between verify (%s) and the done record (%s)' % (rid, s.get('new_h5_sha256'), (d.get('repack') or {}).get('new_h5_sha256')))
    c = committed.get(rid)
    if c is None or c['row'].get('token') != d.get('token') or (c['row'].get('result') or {}).get('token') != d.get('token'):
        raise Stop('%s: no committed row with the done record token %s' % (rid, d.get('token')))
    new_dir = (c['row'].get('result') or {}).get('path')
    if new_dir != NEW_BASE + rid:
        raise Stop('%s: committed path %r is not %s' % (rid, new_dir, NEW_BASE + rid))
    oo = d.get('order_only_same_inputs') or {}
    occ = d.get('occupancy_close') or {}
    drift = s.get('small_data_drift') or {}
    return dict(base, status='filled', evidence_valid=True,
                old_h5_sha256=s['old_h5_sha256'], new_h5_sha256=s['new_h5_sha256'],
                old_file_list_sha256=s.get('old_file_list_sha256'), new_file_list_sha256=s.get('new_file_list_sha256'),
                new_h5_dir=new_dir, new_train_data_path='data/%s/h5_trainorder' % rid,
                verify_passed=s.get('passed'), verify_verdict_passed=vd.get('passed'), verify_problem_count=s.get('problem_count'),
                order_only_same_inputs_passed=oo.get('passed'), order_only_returncode=oo.get('returncode'), order_only_output_sha256=oo.get('output_sha256'),
                small_data_drift_mib={'count': drift.get('count'), 'max': drift.get('max_mib'), 'p99': drift.get('p99_mib'), 'median': drift.get('median_mib')},
                u_before_close=occ.get('u_before_close'), u_after_close=occ.get('u_after_close'),
                committed_bytes=(c['row'].get('result') or {}).get('committed_bytes'), done_actual_bytes=d.get('actual_bytes'),
                ledger_artifact_id=(c['row'].get('result') or {}).get('artifact_id'), ledger_token=d.get('token'), ledger_note=d.get('ledger'),
                hdf5_version_server=s.get('hdf5_version'),
                evidence={'done': {'path': rel(d_file['local']), 'sha256': d_file['sha256'], 'server_path': d_file['remote']},
                          'verify': {'path': rel(v_file['local']), 'sha256': v_file['sha256'], 'server_path': v_file['remote']},
                          'rows': {'path': rel(c['file']['local']), 'sha256': c['file']['sha256'], 'server_path': c['file']['remote']}})


def fmt(v):
    if v is None:
        return '—'
    if isinstance(v, float):
        return '%.4g' % v
    return str(v)


def markdown(doc):
    out = ['# 冻结等价表（由 make_addendum.py 生成，草稿，不是验收）', '',
           '生成依据：application v2 `%s`（%s）；证据目录 %d 个，见 EQUIVALENCE_TABLE.json 的 `sources`。已填 %d 根，待填 %d 根。' % (
               doc['application']['path'], doc['application']['sha256'], len(doc['sources']), doc['counts']['filled'], doc['counts']['pending']), '',
           '`evidence_complete` = %s：只表示证据齐全；每根都通过了 evidence_valid（不通过就不生成表）。签字与预跑是否就绪另计。' % doc['evidence_complete'], '',
           '共享 order-only（只核一次）：`%s`（`%s`），重放 %s 行，%s 处不一致。%s' % (
               doc['shared_order_only']['path'], doc['shared_order_only']['sha256'], doc['shared_order_only']['replay_rows'],
               doc['shared_order_only']['mismatched_rows'], doc['shared_order_only']['note']), '',
           '| # | root_id | h_count | 旧 0.h5 SHA | 新 0.h5 SHA | 旧 file_list SHA | 新 file_list SHA | verify passed / problems | 同输入 order-only（一次共享结果的副本） | small drift count / max / p99 / median (MiB) | u_before / u_after close | committed 字节 | 账本 artifact_id / token | 原依据（v2 根表 basis） |',
           '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    for i, r in enumerate(doc['roots']):
        o = r['original_basis']
        orig = '`%s` (`%s`)%s' % (o['path'], o['sha256'], '；' + o['note'] if o.get('note') else '')
        if r['status'] != 'filled':
            out.append('| %d | `%s` | %d | `%s` | %s | %s | %s | %s | %s | %s | %s | %s | %s | %s |' % (
                i, r['root_id'], r['h_count'], r['old_h5_sha256_application_v2'], *([PENDING] * 9), orig))
            continue
        d = r['small_data_drift_mib']
        out.append('| %d | `%s` | %d | `%s` | `%s` | `%s` | `%s` | %s / %s | %s | %s / %s / %s / %s | %s / %s | %s | `%s` / `%s` | %s |' % (
            i, r['root_id'], r['h_count'], r['old_h5_sha256'], r['new_h5_sha256'], r['old_file_list_sha256'], r['new_file_list_sha256'],
            fmt(r['verify_passed']), fmt(r['verify_problem_count']), fmt(r['order_only_same_inputs_passed']),
            fmt(d['count']), fmt(d['max']), fmt(d['p99']), fmt(d['median']), fmt(r['u_before_close']), fmt(r['u_after_close']),
            fmt(r['committed_bytes']), r['ledger_artifact_id'], r['ledger_token'], orig))
    out += ['', '## 证据文件', '', '| root_id | done | verify | rows |', '|---|---|---|---|']
    for r in doc['roots']:
        if r['status'] == 'filled':
            e = r['evidence']
            out.append('| `%s` | `%s` (`%s`) | `%s` (`%s`) | `%s` (`%s`) |' % (r['root_id'], e['done']['path'], e['done']['sha256'], e['verify']['path'], e['verify']['sha256'], e['rows']['path'], e['rows']['sha256']))
    out += ['', '## 待填', '']
    pend = [r for r in doc['roots'] if r['status'] != 'filled']
    out += ['- `%s`：%s' % (r['root_id'], r['pending_reason']) for r in pend] or ['（无）']
    out += ['', '账本 COMMITTED 只代表空间，不代表数据验收。small_data_drift 是小数据集存放位置的偏移，只报告。', '']
    return '\n'.join(out).encode('utf-8')


def build(evidence_dirs, application, application_sha, roots_table, roots_sha, order_only_sha=ORDER_ONLY_SHA):
    app_roots = application_roots(application, application_sha)
    originals = original_bases(roots_table, roots_sha)
    missing = [r['root_id'] for r in app_roots if r['root_id'] not in originals]
    if missing:
        raise Stop('roots missing from the v2 roots table: %s' % missing)
    evidences = [Evidence(d) for d in evidence_dirs]
    done, verify_by_sha, committed, reserved = collect(evidences)
    known = {r['root_id'] for r in app_roots}
    extra = sorted(set(done) - known)
    if extra:
        raise Stop('done records for roots outside application v2: %s' % extra)
    shared = shared_order_only(evidences, order_only_sha)
    rows = [root_row(r, done, verify_by_sha, committed, reserved, originals[r['root_id']], shared['sha256']) for r in app_roots]
    filled = sum(r['status'] == 'filled' for r in rows)
    return {'schema': SCHEMA, 'notice': '草稿：只汇总证据，不是验收；待填项不猜', 'pending_marker': PENDING,
            'application': {'path': rel(application), 'sha256': application_sha},
            'binds': {'roots_table_sha256': ROOTS_TABLE_SHA, 'old_manifest_sha256': OLD_MANIFEST_SHA},
            'original_basis_source': {'path': rel(roots_table), 'sha256': roots_sha},
            'sources': [{'files_dir': rel(e.dir), 'file_name_map_sha256': e.map_sha, 'entries': len(e.map)} for e in evidences],
            'counts': {'roots': len(rows), 'filled': filled, 'pending': len(rows) - filled},
            'evidence_complete': filled == len(rows),
            'evidence_complete_meaning': 'only that every root has its evidence; each filled root passed evidence_valid or no table is written; signature and prerun readiness are separate',
            'shared_order_only': shared,
            'roots': rows}


def write_new_or_replace(path, data):
    tmp = path + '.tmp'
    with open(tmp, 'wb') as fh:
        fh.write(data)
    os.replace(tmp, path)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--evidence', nargs='*', default=None)
    ap.add_argument('--application', default=os.path.join(T5, APPLICATION_REL))
    ap.add_argument('--application-sha', default=APPLICATION_SHA)
    ap.add_argument('--roots-table', default=os.path.join(T5, ROOTS_TABLE_REL))
    ap.add_argument('--roots-sha', default=ROOTS_TABLE_SHA)
    ap.add_argument('--order-only-sha', default=ORDER_ONLY_SHA)
    ap.add_argument('--out', default=HERE)
    a = ap.parse_args(argv)
    dirs = a.evidence if a.evidence is not None else default_evidence()
    try:
        doc = build(dirs, a.application, a.application_sha, a.roots_table, a.roots_sha, a.order_only_sha)
    except Stop as exc:
        print(json.dumps({'kind': 'stopped', 'reason': str(exc)}, ensure_ascii=False))
        return 3
    data = (json.dumps(doc, ensure_ascii=False, indent=1, sort_keys=True) + '\n').encode('utf-8')
    write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.json'), data)
    write_new_or_replace(os.path.join(a.out, 'EQUIVALENCE_TABLE.md'), markdown(doc))
    print(json.dumps({'kind': 'written', 'filled': doc['counts']['filled'], 'pending': doc['counts']['pending'], 'evidence_complete': doc['evidence_complete'],
                      'table_sha256': hashlib.sha256(data).hexdigest()}, ensure_ascii=False))
    return 0


if __name__ == '__main__':
    sys.exit(main())
