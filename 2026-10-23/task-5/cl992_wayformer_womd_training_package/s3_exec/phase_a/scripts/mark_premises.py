# CL992-S3 phase A: mark every row of the session-scan base list (records/SCAN_SESSION_02.txt) as
# premise / context / tooling (discipline v4 section C) and name the report statements a premise row supports.
# The rule table is ordered; the first matching rule marks the row.  A row that no rule matches stops the
# script with exit 3, so no row is left unmarked.  The 142 wrapper calls the scan's ssh sub-list does not
# catch (calls 066, 080, 089) are added as hand rows at the end, with their log numbers.
# Usage: python -I -B mark_premises.py SCAN_SESSION_02.txt OUT.tsv
import re, sys

P, C, T = 'premise', 'context', 'tooling'
MEM = r'(cl462-a100-survey-blocked|cl992-wayformer-womd-training-package|server241-ssh-deploy-pattern|confirm-edit-before-dependent-run|gpu-sharing-with-others-ok|no-broad-content-search-in-task-root|no-inline-python-checks|no-workflow-orchestration|rule13-scope-application|server241-df-before-writes|test-on-the-server-first|time-limits-need-basis|cl464-a100-pilot-done|cl465-a100-repack-done)\.md$'
RULES = [
    (MEM, C, '', 'session memory note; no statement rests on it'),
    (r'(ssh142\.py|ssh_log\.py)$', T, '', 'wrapper (exec claims C01, C02)'),
    (r'(README_v6\.md|commit_gate\.py|gate_all\.py|review_rules\.py|scan_session\.py)$', T, '', 'reviewer tools v6 / scan v4, outside the access block, required by dispatch and discipline'),
    (r'ENVIRONMENT\.md$', T, '', 'paths and tool digests of the skills release'),
    (r'DISPATCH_CHECK_DISCIPLINE_v4\.md$', C, '', 'rules for the delivery sections and stop classes'),
    (r'CLAIMS_[A-Z0-9_]+\.txt$', P, '1', 'CLAIMS receipts checked at step 0'),
    (r'DISPATCH_CL992_S3_WOMD_CACHE_BUILD\.md$', P, '1,2,9,10,11,13,14,21', 'governing dispatch'),
    (r'SUPPLEMENT_01_CL992_S3_PHASE_B_SELF_START\.md$', P, '1,9', 'stop items and go conditions'),
    (r'S2_WAYFORMER_WOMD_GPU_FINAL_20261206\.md$', P, '1', 'digest checked at step 0; content not used'),
    (r'WAYFORMER_WOMD_TRAINING_PACKAGE_20261206_r3\.md$', P, '1,2,8,10,17,18', 'package r3'),
    (r'WOMD_TRAINING_REGISTRATION_v1_0_FROZEN\.md$', P, '1,6,16', 'registration'),
    (r'WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_01\.md$', P, '1,15', 'hash seed rule used by plan row P3'),
    (r'WOMD_TRAINING_REGISTRATION_v1_0_ADDENDUM_02\.md$', P, '1,6,8', 'identity list digest, counts'),
    (r'REPORT_CL211\.md$', P, '1,10,13,18', 'CL211 report'),
    (r'REPORT_CL447_FINAL20_20261123_1255\.md$', P, '1,14', 'CL447 four config fields'),
    (r'SHA256SUMS(_CL211)?\.txt$', P, '1', 'CL211 code digests (SHA256SUMS.txt is the same list named in a shell loop)'),
    (r'TRAIN_SHARDS_v1\.txt$', P, '1', 'shard list digest'),
    (r'(^|[/\\])(F/)?convert_training_pilot\.py$', P, '13,21', 'original of s3_convert_00008.py; line 82 and 94'),
    (r'(^|[/\\])(F/)?run_shard\.sh$', P, '21', 'original of s3_reconvert_00008.sh'),
    (r'(^|[/\\])(F/)?paths_cl208\.py$', P, '21', 'original of s3_paths.py'),
    (r'(^|[/\\])(F/)?cl133_guard\.py$', P, '21', 'original of s3_guard.py'),
    (r'write_native_pilot\.py$', P, '12', 'CL211 writer wrapper: imports W from /home/thsxw/cl133'),
    (r'config_pilot\.py$', P, '14', 'CL211 config audit (comparison basis of plan row P5)'),
    (r'known_exceptions\.py$', P, '15', 'classifier copied verbatim into s3checks p6'),
    (r'compare_repilot\.py$', P, '13', 'CL211 comparison of scene pickles and file_list'),
    (r'final_aggregate\.json$', P, '8,16', 'per-shard bytes and skip categories'),
    (r'final_validation\.(json|sh)$', P, '10', 'converted_v2 lines are cache_path strings, not file digests'),
    (r'(controller\.py|final_reader\.py|finalize_full\.sh)$', P, '10', 'CL211 code read for a per-file digest of converted_v2; none computed'),
    (r'(final_summary\.json|delivery_verification\.json|shards\.json|writer_bindings\.json)$', C, '', 'CL211 records read while searching for the manifest'),
    (r'full_sample_identity_manifest\.jsonl$', P, '6', 'server file read at #6112'),
    (r'(nuplan_values\.json|womd_resolved\.json)$', P, '5,14', 'server files read at #6112'),
    (r'(wayformer\.yaml|config\.yaml)$', P, '5,14', 'bound tree files read at #2165'),
    (r'(run_full_wayformer_h5\.py|wf_native\.py)$', P, '12', 'CL447 native path: needs W'),
    (r'(verify_full_h5_wf\.py|VERSION_TABLE\.md)$', C, '', 'CL447 code read for orientation'),
    (r'(run_dynamic_autobot_sample\.py|run_full_autobot_h5\.py|train_entry\.py|wayformer_read_config\.json|wf_config_v5e\.json)$', P, '11,12', 'name searched on 142 inside the read paths; absent (expected-but-absent list)'),
    (r'xfer_batch\.sh$', P, '21', 'original of s3_relay.sh'),
    (r'ssh142_log/2159_10\.2\.15\.142/stdout\.txt$', P, '8', '142 /tmp3 reading of 11:02'),
    (r'ESTIMATE_MTR_142_01\.txt$', P, '9', 'reviewer estimate: epoch-1 pace, not a current window'),
    (r'estimate_mtr_nuplan_142\.py$', C, '', 'producer of the estimate'),
    (r'STEP0_DIGESTS\.txt$', P, '1', 'step 0 output'),
    (r'LINES_RESERVE\.txt$', P, '8,18', 'lines and reserve'),
    (r'TREE_DIFF\.txt$', P, '5', 'tree comparison'),
    (r'(PLAN_DIGEST_RECORD\.txt|REHEARSAL_S3\.txt)$', P, '15', 'plan digest and rehearsal summary'),
    (r'(P2agg-info-blindspot|P3-pass|P4-pass|P4-relay-standin)\.txt$', P, '15', 'rehearsal case outputs'),
    (r'DIFFS_COPIES\.txt$', P, '21', 'copy diffs'),
    (r'SCAN_SESSION_0[12]\.txt$', P, '22', 'scan outputs'),
    (r'PRE_RUN_SHA_[a-z0-9_]+\.txt$', P, '15,21', 'pre-run digests'),
    (r'L1/2164_10\.2\.15\.142/stdout\.txt$', P, '3,4,7,9,19', '142 reading #2164'),
    (r'L1/2165_10\.2\.15\.142/stdout\.txt$', P, '5,12,14,17', '142 reading #2165'),
    (r'L1/2166_10\.2\.15\.142/stdout\.txt$', P, '7,11,17', '142 reading #2166'),
    (r'L2/6112_10\.4\.42\.241/stdout\.txt$', P, '3,6,7,14', '241 reading #6112'),
    (r'L2/6113_10\.4\.42\.241/stdout\.txt$', P, '10', '241 reading #6113'),
    (r'L2/6115_10\.4\.42\.241/std(out|err)\.txt$', P, '7,10,20', '241 reading #6115'),
    (r'L2/6116_10\.4\.42\.241/stdout\.txt$', P, '7,20', '241 reading #6116'),
    (r's1_(142|241)_[a-d]\.console\.txt$', P, '3,4,5,6,7,9,10,11,12,14,17,20', 'console copy of wrapper stdout; claims bind the wrapper logs'),
    (r'ACCEPTANCE_PLAN_S3\.md$', P, '15', 'acceptance plan'),
    (r'(s1_(142|241)_[a-d]\.sh|step0_digests\.py|lines_reserve\.py|tree_diff\.py|rehearse_s3\.py|s3checks\.py|s3_guard\.py|s3_paths\.py|s3_reconvert_00008\.sh|s3_relay\.sh|s3_convert_00008\.py)$', T, '', 'this session\'s script (deliverable, digest in the claims block)'),
    (r'^(\.\./|C:\\\\Program|/home/thsxw|/mnt/evo\$|1\.console\.txt|2/stdout\.txt|R/|Users/12254/|stdout\.txt|console\.txt)', T, '', 'shell fragment, pattern or variable-expanded path'),
]
HAND = [
    ('ssh', '066 #2164 T5\\cl471_wayformer_training\\remote\\ssh142_log\\2164_10.2.15.142\\stdout.txt lines 1-760, 2026-12-06T16:20:53 to 16:20:54', P, '3,4,7,9,19', '142 wrapper call not caught by the scan ssh list'),
    ('ssh', '080 #2165 T5\\cl471_wayformer_training\\remote\\ssh142_log\\2165_10.2.15.142\\stdout.txt lines 1-618, 2026-12-06T16:23:06 to 16:23:07', P, '5,12,14,17', '142 wrapper call not caught by the scan ssh list'),
    ('ssh', '089 #2166 T5\\cl471_wayformer_training\\remote\\ssh142_log\\2166_10.2.15.142\\stdout.txt lines 1-123, 2026-12-06T16:24:44 to 16:24:45', P, '7,11,17', '142 wrapper call not caught by the scan ssh list'),
]
SSH = {'067': ('#6112 lines 1-752, 16:20:58 to 16:21:00', P, '3,6,7,14'), '081': ('#6113 lines 1-495, 16:23:10', P, '10'),
       '121': ('#6115 stdout lines 1-86 and stderr, 16:33:27 to 16:33:28', P, '7,10,20'), '125': ('#6116 lines 1-16, 16:34:02 to 16:34:11', P, '7,20')}

def main(src, out):
    rows, sec = [], None
    lines = open(src, encoding='utf-8').read().splitlines()
    start = lines.index('## premise base list (mark each row premise / context / tooling)')
    for ln in lines[start + 1:]:
        if ln.startswith('### '):
            sec = ln[4:].split(' ')[0]
            continue
        if not ln.strip():
            continue
        if sec == 'ssh':
            num = ln[:3]
            if num in SSH:
                rows.append(('ssh', ln[:40], SSH[num][1], SSH[num][2], SSH[num][0]))
            else:
                rows.append(('ssh', ln[:40], T, '', 'local read of wrapper code or saved wrapper logs, no server contact'))
            continue
        for rx, mark, st, note in RULES:
            if re.search(rx, ln):
                rows.append((sec, ln, mark, st, note))
                break
        else:
            print('UNMARKED', sec, ln)
            sys.exit(3)
    rows.extend(HAND)
    with open(out, 'w', encoding='utf-8', newline='\n') as f:
        f.write('section\trow\tmark\tstatements\tnote\n')
        for r in rows:
            f.write('\t'.join(r) + '\n')
    n = {m: sum(1 for r in rows if r[2] == m) for m in (P, C, T)}
    print('rows', len(rows), n)

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
