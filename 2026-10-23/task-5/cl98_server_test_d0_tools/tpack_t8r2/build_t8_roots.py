# -*- coding: utf-8 -*-
"""CL v0.98 T8: the table of the twenty adopted roots.  Local only.
Without arguments it writes T8_ROOTS_PENDING.json: what the bound records already give, and what each root still lacks.  With the final materials it writes T8_ROOTS_FINAL.json, or refuses and writes nothing:
  --csha <CSHA_STATUS_JUDGEMENT.json of a read whose group passed> --csha-results <its saved results file>: the 0.h5 and file_list.pkl digests
  --freeze <the signed freeze record>  --basis-table <the table the freeze bound for the bases>
The bases are taken from the basis table the freeze bound, and must equal what the bound records give; its pending status and empty fields are not carried over.
The counts come from the audit, never from here.  Nothing is computed from a fixture, and a value that is not there stays pending; no value is assumed."""
import argparse
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(1, str(HERE.parent))
sys.path.insert(2, str(HERE.parent / 'tpack_cshar1'))
sys.dont_write_bytecode = True
import runner_common_cl98 as C  # noqa: E402
import run_csha as CS  # noqa: E402
import run_t8 as R  # noqa: E402

T5 = C.T5
AUDIT_JSON = R.PLAN + '/count_audit/batch_count_audit.json'
AUDIT_JSON_SHA = '41e6d0892b326b9f1aa574aaf703845dae9ff444d0786638e9a3694515ae2a18'
LEDGERS = {'ACCEPTANCE_LEDGER.jsonl': '25fb8a08d4c2a681d2e08f1492a242346c33579e0ac74b7fa04e97d463d00bff', 'SUPPLEMENT_LEDGER.jsonl': '3f228d9500ee11aefa36a29ffe31a3162c9e4e894ab1f549c7ffa346063b8a32'}
ACCEPT_DIR = R.P + '/runtime/task_CL75_h5_serial/acceptance/'
ACCEPTANCE_BASIS = {'0001': 'ACCEPTANCE_675f6a5dba724b13a7c382cb01884083.json:2a3c203d4ab23724fc4dcadccf5672763925502b696f2726e660005de256cf85',  # G3b report, line 39
                    '0008': 'ACCEPTANCE_b7e7505aaaf54087aa1aa77c625496bf.json:e85e1ae175bd13d5e2876556f6be3e5ae2c8d5ce79a23d923f615a14a857d40d'}  # ruling 0949 item 2
# Earlier reads on the server, kept to compare with: a digest of the group that differs from one of these refuses the table.  launch_v0_72 final stdout read both; T3 and the T7 start read 0007 again.
KNOWN_FILE_LIST = {'0007': '49e20b586daac8bcbd0c683f05fec1b354c45199a49f0e60979d6418501d0354', '0008': '8fd43d5523e986687188b2a57f837668a7b0e2687e387a5174dba4c250b49ace'}


def bound_bytes(rel, want):
    data = (T5 / rel).read_bytes()
    if C.sha(data) != want:
        raise SystemExit('%s differs from its bound SHA' % rel)
    return data


def known_roots():
    """Every value the bound local records give.  None where they give nothing."""
    audit = bound_bytes(R.PLAN + '/count_audit/BATCH_COUNT_AUDIT_v1_1.md', CS.AUDIT_SHA)
    text = audit.decode('utf-8')
    counts = {b['batch_id'][-4:]: b for b in json.loads(bound_bytes(AUDIT_JSON, AUDIT_JSON_SHA).decode('utf-8'))['batches']}
    ledger = {}
    for name, want in LEDGERS.items():
        for line in bound_bytes('cl74_contract_revision/' + name, want).decode('utf-8').splitlines():
            row = json.loads(line)
            ledger[row['batch_id'][-4:]] = row
    _targets, identity, _sources = CS.read_set(T5)
    receipts = {r['batch']: r for r in CS.receipt_list(identity, T5)}
    rows = []
    for cells in CS.table_rows(text, '## 逐批采纳身份'):
        batch, root, token = cells[0], cells[1], cells[2]
        count = counts[batch]
        row = {'batch': batch, 'root_id': root.rsplit('/', 1)[1], 'h5_dir': root, 'train_data_path': 'data/%s/h5' % root.rsplit('/', 1)[1], 'h_count': count['S'], 'S': count['S'], 'A': count['A'], 'class_I': count['class_I'], 'H_rule': 'H=S (v0.74)', 'token': token, 'key_pattern': r'^train-s02-batch-%s_sample-[0-9]+-[0-9]+-[0-9]+$' % batch, 'artifact_sha256': count.get('h5_sha256_local'), 'provenance_sha256': count.get('provenance_sha256_local'), 'file_list_sha256': KNOWN_FILE_LIST.get(batch)}
        if batch in ACCEPTANCE_BASIS:
            name, sha = ACCEPTANCE_BASIS[batch].split(':')
            row.update(ledger_state='CLOSED_RESIDUAL', acceptance_state='ACCEPTED', basis={'path': ACCEPT_DIR + name, 'sha256': sha}, basis_kind='acceptance record, PASS')
        elif batch in receipts:
            row.update(ledger_state='COMMITTED', acceptance_state='COMMITTED', basis={'path': receipts[batch]['path'], 'sha256': receipts[batch]['sha256']}, basis_kind='batch receipt, PASS + COMMITTED')
        else:
            receipt = ledger[batch]['committed_receipt']
            row.update(ledger_state='COMMITTED', acceptance_state='COMMITTED', basis={'path': receipt['path'], 'sha256': receipt['sha256']}, basis_kind='committed receipt in the supplement ledger')
        rows.append(row)
    return rows


def pending_of(rows):
    return {r['batch']: [f for f in R.ROOT_FIELDS if r.get(f) in (None, '')] for r in rows if [f for f in R.ROOT_FIELDS if r.get(f) in (None, '')]}


def merge_csha(rows, judgement, results):
    """The digests of a group that passed, each against its registered path and size: the 0.h5 and provenance of the sixteen, the file_list.pkl of all twenty.  A group that did not pass gives nothing."""
    summary = judgement.get('summary') or {}
    if summary.get('group_passed') is not True or summary.get('terminal_state') != 'completed':
        raise SystemExit('the CSHA read did not show a group that passed: %r' % (summary,))
    targets, _identity, _sources = CS.read_set(T5)
    if [(r.get('path'), r.get('bytes_read')) for r in results] != [(t['path'], t['size']) for t in targets]:
        raise SystemExit('the CSHA results are not the registered targets in order')
    by_path = {r['path']: r for r in results}
    if any(r.get('conclusion') != 'read' or not r.get('sha256') for r in results):
        raise SystemExit('a CSHA result is not a digest')
    for row in rows:
        h5, prov = row['h5_dir'] + '/0.h5', row['h5_dir'] + '/provenance.jsonl'
        if h5 in by_path:
            row.update(artifact_sha256=by_path[h5]['sha256'], provenance_sha256=by_path[prov]['sha256'], content_sha_label=by_path[h5]['label'])
        else:
            row['content_sha_label'] = 'registered in the local ledger'
        got = by_path[row['h5_dir'] + '/file_list.pkl']['sha256']
        if row['file_list_sha256'] and got != row['file_list_sha256']:
            raise SystemExit('%s: file_list.pkl %s differs from the earlier read %s: both are kept, nothing is chosen' % (row['root_id'], got, row['file_list_sha256']))
        row.update(file_list_sha256=got, file_list_sha_label=by_path[row['h5_dir'] + '/file_list.pkl']['label'])


def rel_to_t5(path):
    full = Path(path).resolve()
    try:
        return full.relative_to(T5.resolve()).as_posix()
    except ValueError:
        return str(full)


def take_bases(rows, table):
    """Only the bases, from the bound table: path, SHA and kind of each root, which must also be what the bound records give.  Its status and pending lists stay behind."""
    given = {r['batch']: r for r in table.get('roots') or []}
    for row in rows:
        other = given.get(row['batch'])
        if not other or other.get('root_id') != row['root_id'] or other.get('token') != row['token']:
            raise SystemExit('basis table: batch %s is not the same root' % row['batch'])
        for key in ('basis', 'basis_kind', 'ledger_state', 'acceptance_state'):
            if other.get(key) != row.get(key):
                raise SystemExit('basis table: batch %s %s %r differs from the bound records %r' % (row['batch'], key, other.get(key), row.get(key)))
        row.update(basis=dict(other['basis']), basis_kind=other['basis_kind'])


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument('--csha')
    parser.add_argument('--csha-results')
    parser.add_argument('--freeze')
    parser.add_argument('--basis-table')
    args = parser.parse_args(argv)
    rows = known_roots()
    doc = {'schema': 'cl98-t8-roots-v1', 'n': sum(r['h_count'] for r in rows), 'steps': R.EXPECTED_STEPS, 'tail': R.EXPECTED_TAIL, 'roots': rows}
    if not any((args.csha, args.csha_results, args.freeze)):
        doc['status'] = 'PENDING: no T8 stdin can be made from this file; it is a list of what is still to come'
        doc['pending_per_batch'] = pending_of(rows)
        doc['freeze_record'] = None
        (HERE / 'T8_ROOTS_PENDING.json').write_bytes(R.json_bytes(doc))
        print(json.dumps({'written': 'T8_ROOTS_PENDING.json', 'roots': len(rows), 'n': doc['n'], 'batches_with_pending_fields': len(doc['pending_per_batch'])}))
        return 0
    if not all((args.csha, args.csha_results, args.freeze, args.basis_table)):
        raise SystemExit('the final table takes all of --csha, --csha-results, --freeze and --basis-table')
    take_bases(rows, json.loads(Path(args.basis_table).read_bytes().decode('utf-8')))
    merge_csha(rows, json.loads(Path(args.csha).read_bytes().decode('utf-8')), [json.loads(x) for x in Path(args.csha_results).read_bytes().decode('utf-8').splitlines() if x.strip()])
    doc['status'] = 'FINAL'
    doc['freeze_record'] = {'path': rel_to_t5(args.freeze), 'sha256': C.sha(Path(args.freeze).read_bytes())}
    doc['basis_table'] = {'path': rel_to_t5(args.basis_table), 'sha256': C.sha(Path(args.basis_table).read_bytes())}
    doc['csha'] = {'judgement': {'path': rel_to_t5(args.csha), 'sha256': C.sha(Path(args.csha).read_bytes())}, 'results': {'path': rel_to_t5(args.csha_results), 'sha256': C.sha(Path(args.csha_results).read_bytes())}}
    problems = R.roots_problems(doc)
    if problems:
        raise SystemExit('refused, nothing written: %s' % json.dumps(problems, ensure_ascii=False))
    (HERE / R.ROOTS_FINAL).write_bytes(R.json_bytes(doc))
    print(json.dumps({'written': R.ROOTS_FINAL, 'roots': len(rows), 'n': doc['n']}))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
