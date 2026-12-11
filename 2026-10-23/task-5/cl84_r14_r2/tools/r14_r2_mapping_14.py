"""CL v0.84 P1: regenerate the mapping records of the 14 EXCEPTION_IN_NATIVE_LOG items of dev-v1 under R14-r2,
from evidence already on this machine (no server).  Writes R14_R2_MAPPING_14.json (new file, 'xb').

Inputs, all SHA-checked before use:
  R1_NATIVE_LOG_EVIDENCE.json (CL v0.82) -- the 14 items, their line numbers and text, log SHA;
  native.log.server_copy (CL v0.82 R1 attempt_01) -- the full text the rule needs for (ii) and the order evidence;
      its SHA must equal the R1 JSON log.sha256;
  dev-v1 receipt -- the 14-item category list and identities;
  R1_H5_IDENTITY_BY_SCENE.csv -- records per scene from the real H5 read (R1);
  R14_R2_PROOF.json -- type-condition and context code proofs.
Each record is the application of the rule revision: not FILTER_CONFIRMED, not an acceptance of the missing ego."""
import csv
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
T5 = ROOT.parent
sys.path.insert(0, str(ROOT))
import r14_rule_r2 as R2  # noqa: E402

CL82 = T5 / 'cl82_dev_v1_evidence'
INPUTS = {
    'r1_native_log_evidence': (CL82 / 'R1_NATIVE_LOG_EVIDENCE.json',
                               '6511b82c86f9979d85b3ba026f544769316d41d7b27088210fdfb4ff57d63f2d', 'CL82_REPORT.md §8 L332'),
    'native_log_copy': (CL82 / 'evidence' / 'R1' / 'attempt_01' / 'native.log.server_copy',
                        '8c622822d41d997b367de68e3a30ab25949d60b0ded3780d5852423ba517d14d', 'CL82_REPORT.md §6.3 L198, §8 L336'),
    'receipt': (T5 / 'cl75_driver_v4' / 'stage_c' / 'evidence' / 'receipt_reads' / 'dev-v1_BATCH_RECEIPT.json',
                '49df3b1b7524ad418624112f489a2c769bd02fa62bb2ff74f6f355339ff48eb6', 'HANDOFF stop.receipt_sha256; CL82_REPORT.md §2 L73'),
    'r1_h5_identity_csv': (CL82 / 'R1_H5_IDENTITY_BY_SCENE.csv',
                           'cdbcbcfe8ec610560c8f8937e86e333261a0c89e9781b11cd9da6f9ef552a2c6', 'CL82_REPORT.md §8 L331'),
    'cl82_report': (CL82 / 'CL82_REPORT.md',
                    '3d4675ab972272ac3e14f8a01e8da6b619fe47d6aec06398ca6dbab7ef5be656', 'prompt basis (3d4675ab…)'),
}
PROOF = ROOT / 'R14_R2_PROOF.json'
ANCHOR_INDEX = 20  # base_dataset_provenance 8eb457b6 L320 current_time_index = past_len - 1; E CONFIG past_len 21 (L41)
ANCHOR_SOURCES = [(T5 / 'cl61_h5_contract' / 'stage0' / 'code' / 'base_dataset_provenance.py', 320,
                   "ret['current_time_index'] = self.config['past_len'] - 1"),
                  (T5 / 'task_D_batch6_index_gate_native_v0_6' / 'package' / 'E' / 'run_dynamic_autobot_sample.py', 41,
                   "'past_len': 21")]


def sha_bytes(b):
    return hashlib.sha256(b).hexdigest()


def main():
    raw, inputs = {}, {}
    for key, (path, want, basis) in INPUTS.items():
        raw[key] = path.read_bytes()
        got = sha_bytes(raw[key])
        if got != want:
            raise SystemExit('%s SHA %s differs from the bound %s' % (key, got, want))
        inputs[key] = {'path': str(path), 'sha256': got, 'bytes': len(raw[key]), 'bound_by': basis}
    for path, line, text in ANCHOR_SOURCES:
        if text not in path.read_text(encoding='utf-8').splitlines()[line - 1]:
            raise SystemExit('anchor index source changed: %s L%d' % (path, line))
    r1 = json.loads(raw['r1_native_log_evidence'])
    log_sha = r1['log']['sha256']
    if log_sha != INPUTS['native_log_copy'][1]:
        raise SystemExit('R1 JSON log.sha256 differs from the local copy')
    proof_raw = PROOF.read_bytes()
    proof_sha = sha_bytes(proof_raw)
    proof = json.loads(proof_raw)
    tp, cp = proof['type_condition_proof'], proof['context_code_proof']
    type_proof = {'status': tp['status'], 'text': tp['text'], 'open_links': tp['open_links'], 'proof_sha256': proof_sha}
    ctx_proof = {'status': cp['status'], 'open_links': cp['open_links'], 'proof_sha256': proof_sha}

    receipt = json.loads(raw['receipt'])
    exc = {e['scenario_id']: e for e in receipt['dev']['ego_missing'] if e['category'] == R2.SOURCE_CATEGORY}
    rows = {r['scenario_id']: r for r in csv.DictReader(raw['r1_h5_identity_csv'].decode('utf-8-sig').splitlines())}
    items14 = r1['exception_14']
    if len(exc) != 14 or len(items14) != 14 or set(exc) != {e['scenario_id'] for e in items14}:
        raise SystemExit('14-item lists differ between the receipt and R1')

    lines = raw['native_log_copy'].decode('utf-8', errors='replace').splitlines()
    order = R2.log_order_evidence(lines)
    out_items, sens_type, sens_ctx = [], [], []
    for e in items14:
        sid = e['scenario_id']
        rc, csv_row = exc[sid], rows[sid]
        records = int(csv_row['h5_records_in_scene'])
        h5 = r1['h5_identity_check'][R2.SOURCE_CATEGORY]['per_scene'][sid]
        item = {'scenario_id': sid, 'export_name': e['export_name'], 'anchor_index': ANCHOR_INDEX,
                'records_in_scene': records, 'category': rc['category']}
        kw = {'log_sha256': log_sha, 'context_ids': None, 'context_proof': ctx_proof, 'order': order}
        r = R2.evaluate(item, raw['native_log_copy'], type_proof=type_proof, **kw)
        r1_lines = [(x['line'], x['text']) for x in e['lines']]
        rule_lines = [(x['line_no'], x['text']) for x in r['lines']]
        r['cross_check'] = {
            'rule_lines_eq_r1_json_lines': rule_lines == r1_lines,
            'r1_json_reference_line_count': e['reference_line_count'],
            'export_name_eq_receipt': e['export_name'] == rc['export_name'],
            'records_csv_eq_r1_json_h5_identity': [records, int(csv_row['h5_ego_records_in_scene'])] == h5,
            'receipt_records_in_scene_registered_only': rc['records_in_scene']}
        r['identity'] = {'recording_id': rc['recording_id'], 'actual_anchor_timestamp_us': rc['actual_anchor_timestamp_us'],
                         'manifest_index': e['manifest_index'], 'adjacent_progress_lines': e['adjacent_progress']}
        r['inputs_used'] = {'records_in_scene': 'R1_H5_IDENTITY_BY_SCENE.csv h5_records_in_scene (R1 real read)',
                            'anchor_index': 'base_dataset_provenance L320 + E CONFIG past_len 21 (L41)',
                            'log': 'native.log.server_copy, SHA = R1 JSON log.sha256'}
        r['r2_provisions_used'] = (['A (allowed not-selected lines)'] if r['allowed_not_selected_count'] else []) + \
                                  ['B (code structure + full-text order as context evidence)']
        r['type_condition']['depends_on_limitations'] = tp['limitations'] if r['type_condition']['needed'] else []
        r['context']['depends_on_limitations'] = cp['limitations']
        out_items.append(r)
        nt = R2.evaluate(item, raw['native_log_copy'], type_proof=dict(type_proof, status='NOT_ACCEPTED'), **kw)
        sens_type.append(nt['result'])
        nc = R2.evaluate(item, raw['native_log_copy'], type_proof=type_proof,
                         **dict(kw, context_proof=dict(ctx_proof, status='NOT_ACCEPTED')))
        sens_ctx.append(nc['result'])

    def counts(results):
        return {k: results.count(k) for k in ('MAPPED', 'NOT_MAPPED', 'UNVERIFIED')}

    results = [r['result'] for r in out_items]
    rule_raw = (ROOT / 'r14_rule_r2.py').read_bytes()
    doc = {'schema': 'cl84-r14-r2-mapping-14-v1', 'status': 'DRAFT_NOT_FROZEN', 'rule': R2.RULE,
           'rule_file': {'path': str(ROOT / 'r14_rule_r2.py'), 'sha256': sha_bytes(rule_raw)},
           'base_rule': {'rule': R2.BASE_RULE, 'sha256': R2.BASE_RULE_SHA256, 'note': 'unchanged; its old verdicts '
                         '(cl81_dev_v1/evidence/R14_DRYRUN_14_DRAFT.json: UNVERIFIED 14) are kept and not replaced'},
           'nature': '规则修订（R14-r2）的应用结果；不是 FILTER_CONFIRMED，不是缺失接受，不是放行；不启动确认外壳',
           'ruling_basis': '待裁定',
           'inputs': inputs,
           'proof': {'path': str(PROOF), 'sha256': proof_sha, 'type_condition_proof': tp['status'],
                     'context_code_proof': cp['status'], 'limitations': proof['limitations']},
           'order_evidence': order, 'log_has_worker_identifier': False,
           'result_counts': counts(results),
           'sensitivity_not_a_verdict': {
               'if_type_proof_not_accepted': counts(sens_type),
               'if_context_code_proof_not_accepted': counts(sens_ctx),
               'note': 'same evaluation with the named proof treated as not accepted; shows which results rest on '
                       'the registered limitations'},
           'items': out_items}
    body = json.dumps(doc, indent=1, ensure_ascii=False, sort_keys=True).encode('utf-8')
    with open(ROOT / 'R14_R2_MAPPING_14.json', 'xb') as h:
        h.write(body)
    print(json.dumps({'written': 'R14_R2_MAPPING_14.json', 'sha256': sha_bytes(body), 'result_counts': doc['result_counts'],
                      'sensitivity': {k: v for k, v in doc['sensitivity_not_a_verdict'].items() if k != 'note'},
                      'cross_checks_all_true': all(all(v for k, v in r['cross_check'].items()
                                                       if k != 'receipt_records_in_scene_registered_only'
                                                       and k != 'r1_json_reference_line_count')
                                                   for r in out_items)}, ensure_ascii=False))


if __name__ == '__main__':
    main()
