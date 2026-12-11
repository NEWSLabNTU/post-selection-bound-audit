# CL992-S3 after P10: build the candidate frozen root record of the 100 WOMD lzf roots, in the form the training entry
# reads (train_entry.py: json.load(...)['roots']; entry_samples.check_read_binding: root_id, artifact_sha256, h5_name,
# file_list_sha256, acceptance.state in COMMITTED/ACCEPTED, acceptance.basis.path and .sha256), plus h5_dir and h_count
# for the reader.  Sources, cross-checked root by root, any difference is a stop (exit 3):
#   - the P10 receipt as copied out (records\COPYOUT_p10.txt: p10_receipt.json, written_counts.json, lzf_roots.txt);
#   - the 142 read #2486 (records\BINDING_INPUTS_142.txt: each root's DONE_LZF.json).
# The acceptance basis is a text file written here (its 142 path is fixed below); its digest goes into every root.
# Nothing is sent to 142 by this script.  Outputs are opened with 'x' (never overwritten).
# r2 (copy of make_root_record.py 69cfbb42...; owner 2026-12-08 23:32, item 1): the basis names the acceptance of
# steps 6-8 (e526f724) and of P10 (6b00b536), drops "delivered, not yet accepted", and has the 142 path ..._v2.txt.
# r3 (copy of make_root_record_r2.py 0c17715e...): the words candidate and not yet on 142 leave the basis and the record,
# so the bytes the coordinator checks are the bytes placed on 142.
# usage: python -I -B make_root_record_r3.py COPYOUT_p10.txt BINDING_INPUTS_142.txt OUT_BASIS OUT_RECORD
import hashlib, json, re, sys

BASIS_142 = '/tmp3/thsxw_wf/womd_v1/receipts/root_record/ACCEPTANCE_BASIS_v2.txt'
STATE = 'ACCEPTED'


def section(lines, path):
    start = [i for i, l in enumerate(lines) if l.startswith('=== %s sha256=' % path) and l.endswith(' BEGIN')]
    end = [i for i, l in enumerate(lines) if l == '=== %s END' % path]
    assert len(start) == 1 and len(end) == 1 and end[0] > start[0], path
    sha = re.search(r'sha256=([0-9a-f]{64})', lines[start[0]]).group(1)
    return '\n'.join(lines[start[0] + 1:end[0]]), sha


def main():
    copyout, inputs, out_basis, out_record = sys.argv[1:5]
    lines = open(copyout, encoding='utf-8').read().splitlines()
    rc_text, rc_sha = section(lines, '/tmp3/thsxw_wf/womd_v1/logs/p10/p10_receipt.json')
    wc_text, wc_sha = section(lines, '/tmp3/thsxw_wf/womd_v1/logs/p10/written_counts.json')
    rl_text, rl_sha = section(lines, '/tmp3/thsxw_wf/womd_v1/logs/p10/lzf_roots.txt')
    rc, written = json.loads(rc_text), json.loads(wc_text)
    roots = [l for l in rl_text.splitlines() if l.strip()]
    assert rc['status'] == 'PASS' and rc['roots_in_order'] == roots and len(roots) == 100
    done = {}
    for l in open(inputs, encoding='utf-8').read().splitlines():
        m = re.match(r'ROOT (\S+) h5_bytes=(\d+) fl_bytes=(\d+) done_lzf_sha256=([0-9a-f]{64}) done_lzf=(\{.*\})$', l)
        if m:
            done[m.group(1)] = dict(h5_bytes=int(m.group(2)), fl_bytes=int(m.group(3)), done_sha=m.group(4), **json.loads(m.group(5)))
    problems = []
    if sorted(done) != sorted(roots):
        problems.append('DONE_LZF roots differ from the P10 root list')
    basis = '\n'.join([
        'CL992-S3 WOMD lzf cache v1, acceptance basis of the frozen root record.',
        'Acceptance: the owner accepted steps 6-8 (P8 and P9 on the 100 lzf roots) and P10 (the formal entry reading all 100 lzf roots).',
        'Steps 6-8, recorded in T5\\cl992_wayformer_womd_training_package\\s3_exec\\phase_b\\records\\OWNER_MESSAGE_2026-12-08_P10_GO.txt, line 2:',
        '  "第 6–8 步接受（REPORT_CL992_S3_PHASE_B_STEPS_6_8.md e526f724）"',
        'P10, recorded in T5\\cl992_wayformer_womd_training_package\\s3_exec\\phase_b\\records\\OWNER_MESSAGE_2026-12-08_ROOT_BINDING_REVISE.txt, line 2:',
        '  "P10 接受（REPORT_CL992_S3_PHASE_B_P10.md 6b00b536）"',
        'Accepted delivery (steps 6-8): REPORT_CL992_S3_PHASE_B_STEPS_6_8.md e526f724f52861926b268af9ca8e15640bfa3eec2f881ef18bc578ca0d7926f7',
        'Accepted delivery (P10): REPORT_CL992_S3_PHASE_B_P10.md 6b00b536712726fcf7743c8e1543edf52652cd7f3e3388e5937afba07f5be69a',
        'Per-root P9 record on 142: /tmp3/thsxw_wf/womd_v1/receipts/step8/p9_per_root.txt 2cd04c1a804707eef385907f566bcfb26990d81143daab3c5b44c482f5301fe1',
        'P10 receipt on 142: /tmp3/thsxw_wf/womd_v1/logs/p10/p10_receipt.json %s' % rc_sha,
        'Ordered lzf root list read by P10: /tmp3/thsxw_wf/womd_v1/logs/p10/lzf_roots.txt %s' % rl_sha,
        'State written into every root of the record: %s' % STATE,
        '']).encode('utf-8')
    basis_sha = hashlib.sha256(basis).hexdigest()
    rows = []
    for r in roots:
        rid = r.rsplit('/', 1)[1]
        d, dz = rc['root_digests'].get(r) or {}, done.get(r) or {}
        if not d.get('equal'):
            problems.append('%s: P10 digests not equal to its DONE_LZF.json' % rid)
        if d.get('h5_sha256') != dz.get('h5_sha256') or d.get('file_list_sha256') != dz.get('file_list_sha256'):
            problems.append('%s: P10 digests differ from the DONE_LZF.json read at #2486' % rid)
        if rc['per_root'].get(r) != written.get(r):
            problems.append('%s: read %s, written %s' % (rid, rc['per_root'].get(r), written.get(r)))
        rows.append(dict(root_id=rid, h5_dir=r, h5_name='0.h5', artifact_sha256=d.get('h5_sha256'),
                         file_list_sha256=d.get('file_list_sha256'), h_count=written.get(r),
                         acceptance=dict(state=STATE, basis=dict(path=BASIS_142, sha256=basis_sha))))
    if problems:
        print('STOP', len(problems), problems[:10]); return 3
    record = dict(record='CL992-S3 WOMD lzf cache v1, frozen root record', roots=rows,
                  sources=dict(p10_receipt_sha256=rc_sha, written_counts_sha256=wc_sha, lzf_roots_sha256=rl_sha),
                  total_h_count=sum(x['h_count'] for x in rows))
    text = (json.dumps(record, indent=1, ensure_ascii=False, sort_keys=False) + '\n').encode('utf-8')
    with open(out_basis, 'xb') as f: f.write(basis)
    with open(out_record, 'xb') as f: f.write(text)
    print('ROOT_RECORD roots=%d total=%d basis_sha256=%s record_sha256=%s' % (len(rows), record['total_h_count'], basis_sha, hashlib.sha256(text).hexdigest()))
    return 0


if __name__ == '__main__':
    sys.exit(main())
