"""REPORT_MTR_NUPLAN08_LEDGERS_118 from DRAFT.md and the saved records.  Tables are filled from the records, never typed.
usage: python -B build_report_s08.py OUT.md"""
import json
import re
import sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scoring_prelaunch'))
from doclib import Claims, T5, X, E, R, lines  # noqa: E402
FIN, REC, OLD, SUP = R / 's08_after_final_01.txt', R / 's08_after_recount_01.txt', R / 's07_all_watch_09.txt', R / 'supp01_final_03.txt'
AFT = R / 'score_gates_lookc_after08_end_26215723.txt'
K7 = R / 'score_gates_lookc_k7read_a02_01.txt'
JM = T5 / 'cl_mainline_mtr_nuplan_dev_20261225/JUDGEMENT_MTR_NUPLAN_FOUR_ITEMS_20261225.md'
REL = T5 / 'cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md'
SIGN = T5 / 'cl_mainline_mtr_nuplan_sign_20261226/SIGNATURE_TWO_SENTENCES_MTR_NUPLAN_0607_20261226.md'
APP = X / 'APPLY_MTR_NUPLAN_DEV_SCORING_0607_20261225.md'


def full(path, name):
    z = [json.loads(x[5:]) for x in lines(path) if x.startswith('FULL {') and '"name": "%s"' % name in x]
    if len(z) != 1 or z[0]['actions'] != 2563170 or z[0]['windows'] != 2915 or z[0]['labels_read']:
        sys.exit('REFUSED: comparison line ' + name)
    return z[0]


s = {8: full(AFT, 'formal_vs_certificate_s08'), 7: full(OLD, 'formal_vs_certificate_s07'), 6: full(OLD, 'formal_vs_certificate_s06')}
n0, mm, sci = (lambda v: format(v, ',d')), (lambda v: '%.3f' % v), (lambda v: '%.2g' % v)
ROWS = [('首选换了的动作', 'top1_changes', n0), ('　换了的动作里，正式账前两名概率差最大', 'top1_change_largest_margin', sci),
        ('首选差超过 0.1 毫米 / 1 毫米', ('top1_above_0.1mm', 'top1_above_1mm'), n0), ('首选最大差（毫米）', 'top1_max_mm', mm),
        ('　首选没换的：超过 0.1 毫米 / 1 毫米', ('top1_same_number_above_0.1mm', 'top1_same_number_above_1mm'), n0), ('　首选没换的：最大差（毫米）', 'top1_same_number_max_mm', mm),
        ('保留六条的名单变了的动作', 'kept_set_changes', n0), ('保留六条差超过 0.1 毫米 / 1 毫米', ('kept_above_0.1mm', 'kept_above_1mm'), n0), ('保留六条最大差（毫米）', 'kept_max_mm', mm),
        ('全部 64 条差超过 0.1 毫米 / 1 毫米', ('all64_above_0.1mm', 'all64_above_1mm'), n0), ('全部 64 条最大差（毫米）', 'all64_max_mm', mm), ('任一条轨迹的概率最大差', 'probs_max_abs', sci)]
cell = lambda z, k, f: ' / '.join(f(z[x]) for x in k) if isinstance(k, tuple) else f(z[k])
table = '\n'.join('|%s|%s|' % (a, '|'.join(cell(s[i], k, f) for i in (8, 7, 6))) for a, k, f in ROWS)
margin = [json.loads(x[13:]) for x in lines(FIN) if x.startswith('MARGIN HOLDS {')]
top = {(z['window'], z['row']): z for z in (json.loads(x[13:]) for x in lines(FIN) if x.startswith('CHANGED_TOP1 {'))}
if len(margin) != 6 or len(top) != 6 or not all(m['holds'] and not m['listed'] and top[m['window'], m['row']]['same_top1_64'] and top[m['window'], m['row']]['changed32'] == 0 for m in margin):
    sys.exit('REFUSED: the six changed actions')
changed = '\n'.join('|`%s` / %d|%s|%s|%.5f → %.1e|相同|' % (m['window'][:8], m['row'], sci(m['margin']), sci(m['largest_p_change']), m['gap_mm'], top[m['window'], m['row']]['gap64_mm']) for m in margin)
f8 = s[8]
if (f8['all64_above_1mm'], f8['top1_changes'], mm(f8['top1_same_number_max_mm']), '%.4f' % f8['all64_max_mm']) != (2238, 6, '14.119', '865.4671') or not all(f8[k] > max(s[7][k], s[6][k]) for k in ('kept_max_mm', 'all64_max_mm', 'top1_max_mm', 'top1_same_number_max_mm')) or [s[i]['top1_above_1mm'] for i in (8, 7, 6)] != [36, 13, 15]:
    sys.exit('REFUSED: a number in the text')

c = Claims()
c.sha('C01', REL, 'eb1247cb')
c.line('C02', T5 / 'cl1332_mtr_nuplan_118/SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.md', '## 四　08 照此补进流程')
LOG = R / 'score_gates_lookc_cert08_after_26141049.txt'
c.out('C03', LOG, r'^2026-12-25T21:50:56\+08:00 start prod_formal_s08 waits 0 failures 0 second_card_mib 0$')
c.out('C42', LOG, r'^2026-12-26T01:20:54\+08:00 end prod_formal_s08 rc 0$')
c.out('C43', LOG, r'^2026-12-26T14:07:44\+08:00 end prod_certificate_s08 rc 0$')
c.out('C04', LOG, r'^2026-12-26T01:20:54\+08:00 start prod_certificate_s08 waits 0 failures 0 second_card_mib 8192$')
res = lambda job, byt, led, sha: r'^RESULT ."actions": 2563170, "bytes": %s, "complete": true, .*"job": "%s", "job_sha256": "%s", .*"labels_read": false, "ledger_jsonl_sha256": "%s", "missing": 0, ' % (byt, job, sha, led)
c.out('C05', FIN, res('prod_formal_s08', '45748733107', 'a477d4be81d4795f40a9545426a737cc1e4dba45ce239d11274f7f9493c31962', '2bb62b00d0cd53021110247e7554a3783c9fe3473757f1905b50265e4eef7a8f'))
c.out('C06', FIN, res('prod_certificate_s08', '45753783747', 'f28e461a1691dd37f4b0fc79b47d5da4bb9cdec95b527864e19e5bf2b59c3a45', '511899aa3164664e77698a056febb56126230a7692dc47e0e2c4779e346dfa7c'))
c.out('C07', FIN, r'^READBACK PASS ."actions": 2563170, "checkpoint_sha256": "1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db", .*"n_problems": 0, .*"windows": 2915', 2)
c.out('C08', AFT, r'^FULL .*"all64_above_0\.1mm": 9471, "all64_above_1mm": 2238, .*"all64_max_mm": 865\.467.*"kept_above_0\.1mm": 664, "kept_above_1mm": 139, .*"kept_max_mm": 51\.266.*"name": "formal_vs_certificate_s08", .*"top1_above_0\.1mm": 164, "top1_above_1mm": 36, .*"top1_changes": 6, .*"top1_max_mm": 995\.353.*"top1_same_number_max_mm": 14\.118')
c.out('C09', FIN, r'^0e9b8e4b93d6f7694f2b54e40f37d25f9a540b6db6815934117244c128c6913b  \.\./full_compare_s08/full_compare_r2\.py$')
c.out('C10', FIN, r'^PASS F[1-5] ', 5)
c.out('C11', FIN, r'^SELFTEST 5/5$')
c.out('C12', FIN, r'^VERDICT cause established: single-precision rounding, amplified by map selection$')
c.line('C13', FIN, 'FACT largest gap between the packings, mm: single 865.4671 double 2.14e-10')
c.line('C14', FIN, 'FACT changed selections: single 2374 actions, double 0 actions')
c.line('C15', FIN, 'MARGIN_RULE 6 of 6 changed actions hold')
c.out('C16', FIN, r'^CHANGED_TOP1 .*"changed64": 0, .*"listed_over": false, .*"same_top1_64": true, ', 6)
c.out('C17', K7, r'^VERDICT cause established: single-precision rounding, amplified by map selection$')
c.out('C18', K7, r'^FACT control: 5 of 9 listed windows above 0\.1 mm again, 0 other windows above 0\.1 mm, map selection changed by the functions alone in 4 windows$')
c.out('C19', R / 's08_checks_read_13.txt', r'^PASS K4[fc] equal 18832 of 18832$', 2)
c.line('C20', OLD, '"labels_read": false, "name": "formal_vs_certificate_s06"')
c.line('C21', OLD, '"labels_read": false, "name": "formal_vs_certificate_s07"')
c.out('C22', FIN, r'^ee5251cdde6873d5246fc40cc1a2bac869233a11f3bf5ea00a2c912da642fb5b  plan_cause\.py$')
c.out('C23', FIN, r'^85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  judge_float64_r2\.py$')
c.line('C24', X / 's08_release/final/set/SUMS.txt', 'c4e68adc693fd668d865a14a082bebc18eef1afdc23744090b645f9b1d38c950  tools/diag_full_s08.py')
c.out('C25', FIN, r'^PLAN ."batches_of_the_formal_ledger": 2052, "companions": 4492, "estimated_s": 13698, "listed": 2238, .*"windows": 899. parts 11 ')
c.out('C26', REC, r'^COUNT .*"changed64": 0, .*"listed": 2238, .*"max64": 2\.135.*"same_top1_64": 6730, "stored_equal": 6730, "tested": 6730, "unique": 6730, ')
c.line('C27', FIN, 'FACT distance of single from double, mm, median: 0.0433 0.0325')
c.line('C28', FIN, 'FACT above 1 mm in single: 2238, of these with a changed selection 2238')
c.line('C29', FIN, 'FACT above 0.1 mm in single without changed selection: 15, largest 0.1369 mm')
c.line('C30', JM, 'MTR nuPlan 06、07 的打乱次序核对超过 1 毫米线，我已知悉。')
c.line('C31', JM, 'MTR nuPlan 06、07 正式账与证书账的全量比较有超过 1 毫米的差，')
c.line('C32', FIN, 'FACT companions: 26 above 0.1 mm, largest 0.7305 mm')
c.out('C33', REC, r'^RECOUNT PASS \[\]$')
c.out('C34', AFT, r'^2026-12-26T14:38:26\+08:00 FULL_EXIT 0$')
c.out('C35', FIN, r'^2026-12-26T21:44:32\+08:00 CAUSE_END s08 JUDGE_EXIT 0$')
c.out('C36', FIN, r'^2026-12-26T[0-9:]+\+08:00 PART_[0-9]+ exit 0 waits 0 failures 0$', 11)
c.out('C37', APP, r'^\*\*模型在挑“最近的 7 个邻居”时，一样远的按排列次序取。\*\*')
c.out('C38', AFT, r'^0, 24109 MiB, 55 MiB, 0 %$')
c.line('C39', JM, '每颗在分卡之前先用这一颗的检查点在固定样本上证明两张卡逐位相同，06 已有，07、08 各自要有')
c.out('C40', FIN, r'^723146766fa1d7af317dbdebaaa6d4e5528889c9fe42995e2c9077e34e9e34cf  \.\./full_compare_s08/FULL_formal_vs_certificate_s08\.json$')
c.out('C41', FIN, r'^bbd8b1ede60ca02a65c416c1a8b556ea594d955003d94f9cf6839783866b5047  DIAG64_FULL\.json$')
c.out('C44', sorted((X / 'site241/out').glob('e01_*.txt'))[-1], r'^ *237 /home$')
c.sha('C45', X / 's08_seed/jobs/prod_formal_s08.json', '2bb62b00')
c.sha('C46', X / 's08_seed/jobs/prod_certificate_s08.json', '511899aa')
c.sha('C47', HERE / 'DIGESTS_S08.txt')
for k, v in {1: '分级说明', 2: '由程序和规则直接读出的事实', 3: '我的读法或推断，没有另做试验', 4: '执行会话对自己做过和没做的事的记述；剩余空间是 12-26 10:58 看到的', 5: '等别人定的事项和我的建议'}.items():
    c.note('N%02d' % k, v)
t = (HERE / 'DRAFT.md').read_text(encoding='utf-8').replace('{TABLE}', table).replace('{CHANGED}', changed)
c.write(sys.argv[1], t)
