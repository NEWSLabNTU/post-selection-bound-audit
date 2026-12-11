"""Build the self-contained packet for the 7b cross-family final review (OpenAI API). Stops on any digest mismatch."""
import hashlib, os, sys
T5 = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FILES = [  # (T5-relative path, expected sha256, first line, last line or None = whole file, role)
 ('cl997_heldout7b_approval_package/STATUS_7B_CREDENTIALS_20261206_v3.md', '878d4b720d2073e93ad1290fe54202d14c35cc1e7375f697c8cbaf23fd671047', 1, None, 'package: status table v3 (13 items)'),
 ('cl997_heldout7b_approval_package/APPROVAL_RECORD_7B_DRAFT.md', '24e144eeafcda5546c725efd7036e2a5f9a7042e28ec4c1fd4aaa3a9c8de822b', 1, None, 'package: approval record draft'),
 ('cl997_heldout7b_approval_package/CRED_7B_ITEMS_03_04_05_11.md', '00752a7aee654184fcc36e88ae4fa31abc9b02a9b514f590acfb77e1987e47ee', 1, None, 'package: items 3, 4, 5, 11'),
 ('cl997_heldout7b_approval_package/CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_FINAL.md', '814825beb29627ef79123cf8cb4f2bfc958825e81ea4e8498c315ee873b77bb5', 1, None, 'package: item 8 final'),
 ('cl972_heldout7b_blindfit_prelaunch/CRED_7B_ITEM08_LEDGER_RETENTION_BUDGET_DRAFT.md', '863a0451304b9313aaeb2c0a06ad27edf9b7eb91e5dff6aa44863356e6a885a7', 1, None, 'item 8 draft (replaced by the final; reasons for row 7 kept there)'),
 ('cl972_heldout7b_blindfit_prelaunch/RECEIPTS_7B_ITEMS_05_06_07_12.md', 'cc4b01500a0047385540ce07d91ba6f561d1d2989f4e3737331ba649574ca467', 1, None, 'package: receipts for items 5, 6, 7, 12'),
 ('cl413_rulings_1635_freeze_heldout/HELDOUT_ROUND2_REGISTRATION_v1_0_FROZEN.md', '739332491b7586da4264cdf5fd6f9c10e7c02ea8f970c4970641c2283de76d87', 1, None, 'governing: held-out round-2 registration v1.0 (11.6 at 219-226; 11.14 at 286-302)'),
 ('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_VERSION_PAGE_FROZEN.md', '3e82ce313b4b16e5aa93b10db45913297cebbf914139399c4b579f3838b26164', 1, None, 'governing: v1.1 version page'),
 ('cl943_keyan2_heldout_v1_1_freeze/HELDOUT_ROUND2_REGISTRATION_v1_1_SUPPLEMENT_DISPLACEMENT_FROZEN.md', 'd6cd8d7debd80ce3bbb4ac6a8cae22d60bd281cae6ec3247beba1d1086d17052', 1, None, 'governing: v1.1 displacement-share supplement'),
 ('cl439_heldout_blind_final_fit/out/SPEC_HELDOUT_BLIND_FINAL_FIT_v0_2.md', None, 85, 110, 'governing: blind-final-fit spec v0.2, items 6-8 region (item 8 at 104)'),
 ('cl449_heldout_blind_fit_entry/code/cl449/seal.py', '2b02da8eff7de840ddccb2b6849f2a6caa3b8c50cee60c5dd3cf11ceb7fcc18f', 1, None, 'code: frozen entry v5, sealing and in-process verify'),
 ('cl449_heldout_blind_fit_entry/code/cl449/worker.py', '303d534dd38a5407ccb8ccbfbb82c4d471b78e76dbb42bdb6644acd356205522', 1, None, 'code: frozen entry v5, worker'),
 ('cl449_heldout_blind_fit_entry/code/cl449/receipt.py', '1f476d97ff168bb1d562ad7039e8742bb00a57635651b523fa0c0ddcc0ce8227', 1, None, 'code: frozen entry v5, receipt'),
 ('cl449_heldout_blind_fit_entry/code/cl449/pdiff.py', 'c8d0c8dfd1ee81fe88d6b98fea5cccc1ed324df51e2091f3abce7020a74a2957', 1, None, 'code: frozen entry v5, P_diff'),
 ('cl984_heldout7b_blindfit_real_run/exec/CL984_s20261006_a1_RECEIPT.json', 'bb1cb5848b46e9f89709bf0f65660cc7aa9828e29078df474365529f24070317', 1, None, 'receipt, system 20261006'),
 ('cl984_heldout7b_blindfit_real_run/exec/CL984_s20261007_a1_RECEIPT.json', '2a6ee6a9c6e779061cbad558018e999fff86fbf41453af4a2672f54bb94aa2e7', 1, None, 'receipt, system 20261007'),
 ('cl984_heldout7b_blindfit_real_run/exec/CL984_s20261008_a1_RECEIPT.json', '1689d8343efd9e0e1e2a4f4c34dbcd64dc63d02001773a4d81c63d280ea0d8d4', 1, None, 'receipt, system 20261008'),
 ('cl984_heldout7b_blindfit_real_run/GATE_CL984_DELIVERY.md', '3470a88a641488e3374bb0cdb92f93f9b5d8f5ec2ac8bd63ed8c007c99c32edc', 1, None, 'gate: blind-fit real run'),
 ('cl995_push_blindfit_seals/REPORT_CL995_PUSH.md', '9505dcd425fa683ee2ec2ce1d44a5913647fce92e83ed61d9cf47c41dc249257', 1, None, 'push report (seal digests)'),
 ('cl995_push_blindfit_seals/GATE_CL995_PUSH.md', '118090ddab274addd57654de8228c07df4efae0e42c2758eecb7057fa38ff0b9', 1, None, 'gate: push'),
 ('cl996_heldout7b_item08_sizes/GATE_CL996_DELIVERY.md', '0466401090d65fb036116c45f43fdc7f721e2b2c7f6ed410b0a97024f69b4dc4', 1, None, 'gate: item 8 measurements'),
 ('cl165_seed3_formal_labelfree/REPORT_CL165.md', None, 80, 96, 'dev ledger acceptance (windows and action count)'),
]
def sha(b): return hashlib.sha256(b).hexdigest()
out = ['# PACKET: nuPlan held-out round 2, 7b approval package, cross-family final review',
       '', 'Each file below is reproduced verbatim with line numbers (format "<n>: <text>"). The header of each file gives its path under T5 (D:\\Codex\\2026-10-23\\task-5), its SHA-256, the line range included and its role. Files named in claims blocks but not reproduced here are not in this packet.', '']
for rel, exp, a, b, role in FILES:
    p = os.path.join(T5, *rel.split('/'))
    data = open(p, 'rb').read()
    d = sha(data)
    if exp is not None and d != exp:
        sys.exit('STOP digest mismatch: %s %s' % (rel, d))
    lines = data.decode('utf-8-sig').splitlines()
    b2 = len(lines) if b is None else b
    out.append('=' * 8 + ' FILE T5\\%s | sha256 %s | lines %d-%d of %d | %s ' % (rel.replace('/', '\\'), d, a, b2, len(lines), role) + '=' * 8)
    out += ['%d: %s' % (i, lines[i - 1]) for i in range(a, b2 + 1)]
    out.append('')
data = ('\n'.join(out) + '\n').encode('utf-8')
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'PACKET_7B_FINAL_REVIEW.md'), 'wb').write(data)
print('packet bytes', len(data), 'sha256', sha(data), 'files', len(FILES))
