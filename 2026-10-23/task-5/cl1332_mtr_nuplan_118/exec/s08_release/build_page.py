import hashlib
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'scoring_prelaunch'))
from doclib import Claims, T5, X, E, R  # noqa: E402
c = Claims()
D = X / 's08_seed/receipts_118'
J = X / 's08_seed/jobs'
h = lambda p: hashlib.sha256(Path(p).read_bytes()).hexdigest()
REC = R / 'score_gates_lookc_s08receipts_01.txt'
rows, k = [], 10


def sha(p):
    """a tagged digest"""
    global k
    k += 1
    c.sha('C%02d' % k, p)
    return '`%s` [C%02d]' % (h(p), k)


table = [('K1 九份核对作业', '齐全，没有缺窗，身份都对 [C01]', 'SUMS.txt'), ('K4 两张卡对照', '**过。** 正式、证书各 18,832 个动作，逐字节相同 [C02]', 'K4_JUDGE.out'), ('', '通过标记，生产程序凭它用第二张卡 [C03]', 'K4_PASS.txt'),
         ('K5 批内换位置', '**过。** 没有动作超过 0.1 毫米，首选没变 [C04]', 'K5.json'),
         ('K6a 批长 64 对 128', '**超线。** 15 个动作超过 1 毫米，最大 23.5 毫米；首选没变 [C05]', 'K6a.json'), ('', '查因五条全过：单精度舍入，被选折线那一步放大 [C06]', 'JUDGE_K6a.out'),
         ('K6b 单条对 128', '**超线。** 15 个动作超过 1 毫米，最大 13.6 毫米；首选没变 [C07]', 'K6b.json'), ('', '查因五条全过，原因相同 [C08]', 'JUDGE_K6b.out'),
         ('K7 2,915 窗单独跑对同批跑', '**超线。** 2 窗超过 1 毫米，最大 19.7 毫米；首选没变 [C09]', 'K7.json'), ('', '查因五条全过，原因相同 [C10]', 'SINGLE_RUN_CAUSE_SUMMARY.json'),
         ('K8 造的未来字段', '**过。** 两种批长各 32 窗，输出不变 [C40]', 'gpu1_future128_RESULT.json'), ('', '同上，单条那份 [C41]', 'gpu1_future1_RESULT.json')]
body = '\n'.join('|%s|%s|`%s`|%s|' % (a, b, f, sha(D / f)) for a, b, f in table)
P = Path(__file__).resolve().parent
pf, pc = J / 'prod_formal_s08.json', J / 'prod_certificate_s08.json'
text = (P / 'DRAFT_PAGE.md').read_text(encoding='utf-8').replace('{TABLE}', body).replace('{FORMAL}', sha(pf)).replace('{CERT}', sha(pc))
JR = R / 's08_judge_read13.txt'
c.out('C01', JR, r'^PASS K1 every job complete with the planned identity$')
c.out('C02', D / 'K4_JUDGE.out', r'^PASS K4[fc] equal 18832 of 18832$', 2)
c.out('C03', X / 's08_release/chain_prod_s08.sh', r'^  \[ -f \$P/log/checks_gpu0_s08_w2/K4_PASS\.txt \] .* SECOND=0 ')
c.out('C04', JR, r'^PAIR K5 .* top1 0 keptset 0 >0\.1mm 0 >1mm 0$')
c.out('C05', JR, r'^PAIR K6a .*maxgap_m 0\.0235 .* top1 0 keptset 0 >0\.1mm 30 >1mm 15$')
c.out('C06', D / 'JUDGE_K6a.out', r'^PASS F[1-5] ', 5)
c.out('C07', JR, r'^PAIR K6b .*maxgap_m 0\.0136 .* top1 0 keptset 0 >0\.1mm 34 >1mm 15$')
c.out('C08', D / 'JUDGE_K6b.out', r'^PASS F[1-5] ', 5)
c.out('C09', JR, r'^PAIR K7 alone_vs_first_in_natural_batch .*maxgap_m 0\.0197 .*top1 0 keptset 0 >0\.1mm 9 >1mm 2$')
c.out('C10', D / 'SINGLE_RUN_CAUSE_report.1.out', r'^PASS F[1-5]$', 5)
c.out('C40', D / 'gpu1_future128_RESULT.json', r'"future_pass": 32,')
c.out('C41', D / 'gpu1_future1_RESULT.json', r'"future_pass": 32,')
c.out('C42', REC, r'^ABSENT .*prod_', 8)
c.out('C43', X / 'kit08/make_set_r3.py', r"sys\.exit\('REFUSED: the release does not name ' \+ k\)")
c.out('C44', X / 'kit08/make_set_r3.py', r"splitlines\(\)\[-1\] != 'RESULT: PASS':")
c.out('C45', D / 'SINGLE_RUN_CAUSE_report.1.out', r'^VERDICT cause established: single-precision rounding, amplified by map selection$')
c.out('C46', D / 'SINGLE_RUN_CAUSE_report.1.out', r'^FACT control: 5 of 9 listed windows above 0\.1 mm again, 0 other windows above 0\.1 mm, map selection changed by the functions alone in 4 windows$')
c.line('C47', X / 'OWNER_MT118_01.txt', '超线用同一套双精度五条判据查，全部通过、放行件到位、显存够，就自动起生产')
c.line('C48', E / 'eval_4090_production_20261212/ACCEPTANCE_PLAN_4090_CHECKS.md', 'K3 的结论对三颗种子通用；07、08 进生产前各自再跑 K5 到 K8')
c.line('C49', T5 / 'cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/executor_prep/MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md', 'use the checkpoint at completion of epoch 40 of its predesignated run')
c.line('C50', X / 'kit08/CHECKPOINT_08.json', '1a24fe936189e2e01b9f65b0784ec25d833649b3519f7b0ba3d1d0411840e3db')
c.out('C51', X / 's08_release/ORDER.txt', r'^prod_formal_s08 .* 13568 0$')
c.out('C52', X / 's08_release/ORDER.txt', r'^prod_certificate_s08 .* 8192 8192$')
c.out('C53', REC, r'^[01], GPU-[0-9a-f-]+, 1[89][0-9]{3} MiB, ', 2)
c.line('C54', T5 / 'cl1332_mtr_nuplan_118/SUPP01_MTR_NUPLAN_118_FULL_COMPARE_CAUSE_20261224.md', '两份生产账跑完后，自动接全量比较，再自动接这一套查因')
c.line('C55', X / 'REPORT_MTR_NUPLAN07_LEDGERS_118_20261224_r2.md', '全程平均：正式账每秒 203 个动作，证书账每秒 31 个')
c.out('C56', D / 'SUMS.txt', r'^[0-9a-f]{64}  \S+  <- ', 21)
for n, t in ((1, '分级说明和范围'), (2, '我的安排'), (3, '推算，没有实测'), (4, '这一步由谁做')):
    if '[N%02d]' % n in text:
        c.note('N%02d' % n, t)
c.write(sys.argv[1], text)
