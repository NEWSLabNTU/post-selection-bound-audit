"""Fill the claims block of the seed-06 release request and tighten four sentences.  usage: python -B tools/fill_claims_s06.py"""
from pathlib import Path

H = Path(__file__).resolve().parent.parent
F = H / 'DELIVERY_CL1017_21_S06_LEDGER_RELEASE_REQUEST_20261212.md'
t = F.read_text(encoding='utf-8')
for a, b in (('0.104 mm（批 128 对 1）', '0.1040 mm（批 128 对 1）'), ('0.142 mm（批 128 对 64）', '0.1421 mm（批 128 对 64）'), ('降到 0.114 mm（打乱次序）', '降到 0.1135 mm（打乱次序）'),
             ('只改了用途、窗口范围、输出位置、放行路径和状态间隔', '只改了名称、用途、窗口范围、三个输出与控制位置、放行路径和状态间隔'),
             ('启动工具会查：放行件的摘要、它的回执、两串都在，缺一样就不生成启动脚本', '启动工具会查放行件的摘要、它的 v6 回执和这两串，缺一样就不生成启动脚本'),
             ('产物除文件夹身份字段外相同', '产物只有绑定摘要这一个身份字段不同'), ('零噪声与正式账本 18,832 行全部相同，0.1 m 噪声确实改变输出 [C38]', '零噪声与正式账本 18,832 行全部相同 [C38]，0.1 m 噪声确实改变输出 [C48]'),
             ('策略移植演练跑完 [C40]', '策略移植演练跑完 [C40]，MTR 专用的拒绝检查跑完 [C49]')):
    if t.count(a) != 1:
        raise SystemExit('expected once: ' + a)
    t = t.replace(a, b)
X = r'T5\cl829_mtr_formal_training_entry\exec'
P, E, S = X + r'\eval_4090_production_20261212', X + r'\eval_4090_118_20261212\records', r'T5\cl131_post_seed2_tools\phase_b\ssh_log\%d_10.4.42.241\stdout.txt'
J, SUP = P + r'\records\judge_checks_final_01.txt', r'T5\cl1017_ndp08_243_and_118_reuse'
o = lambda f, r, n=1: 'output | %s | regex %s | exactly %d' % (f, r, n)
pair = lambda k, rest: o(J, r'^PAIR %s %s$' % (k, rest))
zero = r'maxgap_m 0 max_abs traj 0 probs 0 top1 0 keptset 0 >0\.1mm 0 >1mm 0'
C = ['sha | ' + SUP + r'\SUPPLEMENT_CL1017_21_MTR_NUPLAN_4090_EVAL_AND_RESUME.md | aa6112f5b565a8c8ab63d6ec0cdf54217ead4e07ca3742673ca9a53d6e98c2f4',
     'sha | ' + SUP + r'\SUPPLEMENT_CL1017_20_MTR_NUPLAN_INPUTS_AND_PREP.md | fd62a9275a51a24be21ee714b0f857b22c3767ba89187ee5490a538955325608',
     r'line | T5\cl783_mtr_design_r10\DESIGN_MTR_THIRD_MODEL_20261130_r10_r7.md | 298 | contains "If the coordinate line fails, the comparison does not enter scientific reading until the cause is found, the failed comparison is kept, the certificate ledger is not promoted to the registered ledger, and any change of the formal packing is the owner\'s ruling."',
     'line | ' + P + r'\ACCEPTANCE_PLAN_4090_CHECKS.md | 21 | contains "停下来报科研（7）"',
     o(J, r'^FAIL K[567] .+$', 3), pair('K2f', ' equal 18832/18832 ' + zero), pair('K2c', ' equal 18832/18832 ' + zero), pair('K3f', ' equal 18832/18832 ' + zero), pair('K3c', ' equal 18832/18832 ' + zero),
     pair('K5', r' equal 17180/18832 maxgap_m 0\.00267 .+ top1 0 keptset 0 >0\.1mm 5 >1mm 2'), pair('K6a', r' equal 687/18832 maxgap_m 0\.0322 .+ top1 0 keptset 0 >0\.1mm 52 >1mm 18'),
     pair('K6b', r' equal 0/18832 maxgap_m 0\.0322 .+ top1 0 keptset 0 >0\.1mm 43 >1mm 22'), pair('K7', r'alone_vs_first_in_natural_batch equal 3/2915 maxgap_m 0\.00165 .+ top1 0 keptset 0 >0\.1mm 15 >1mm 2'),
     o(J, r'^VERDICT strict determinism for all three seeds = off$'), o(J, r'^PASS K8 synthetic label fields change nothing$'), o(J, r'^VERDICT one seed may be split over both cards = open \(GPU0 not free yet\)$'),
     'sha | ' + P + r'\PLAN_DIAG_PACKING_r2.md | 97f84bc4ac9366c9a00833fdf3a6d9eedc8a2bcc32071fc4a9e1a7c924cd0a34',
     o(E + r'\noise_read_09_out.txt', r'^VERDICT cause NOT established$'), o(E + r'\noise_read_28_out.txt', r'^VERDICT cause NOT established$', 2), o(E + r'\noise_read_28_out.txt', r'^JUDGE K(5|6a)$', 2),
     o(E + r'\noise_read_09_out.txt', r'^FACT largest gap mm: A-B 32\.2047  C-A 0\.1040  D-B 0\.1040$'), o(E + r'\noise_read_28_out.txt', r'^FACT largest gap mm: A-B 32\.2105  C-A 0\.1421  D-B 0\.1421$'),
     o(E + r'\noise_read_28_out.txt', r'^FACT largest gap mm: A-B 2\.6732  C-A 0\.1135  D-B 0\.1135$'), 'sha | ' + P + r'\PLAN_DIAG_FLOAT64_r2.md | 6309b7c3a3ebd52d8e98ef45e5d81af36149dad0921faf5fbc8e098987b73541',
     o(E + r'\prod_diag64_02_out.txt', r'^PID 97945$'), o(X + r'\mtr_heldout_prep_20261212\records\check_split_241_out.txt', r'^\{"actions": 2563170, .+"windows": 2915.*$'),
     o(J, r'^JOB gpu1_formal_off_s06 actions 18832 seconds 86\.5 since_go 58\.5 rows/s 321\.9 .+$'), o(J, r'^JOB gpu1_cert_off_s06 actions 18832 seconds 312\.6 since_go 285\.4 rows/s 66\.0 .+$'),
     o(P + r'\jobs\prod_s06_gpu1\ORDER.txt', r'^prod_formal_s06 [0-9a-f]{64} 7a21ebc900d823465db1ca8b9748754092f5619222f19ad313498cdf7efba4aa$'),
     o(P + r'\jobs\prod_s06_gpu1\ORDER.txt', r'^prod_certificate_s06 [0-9a-f]{64} 2e42eacd7ea78d0a8406faef1c29c2c8abd705a8239be3916886b1016ba0ff01$'),
     'sha | ' + P + r'\tools\make_prod_start.py | a9153b3a1ac8d7f92748446099a563c6e5c88733cb9882c213a5e0ffcdf73c6d', 'sha | ' + P + r'\tools\make_prod_jobs.py | 5fc8dc7c36e9f25c8ddd6277ca73e14cf3a460b573a1a10120d6067b085f07cc',
     'sha | ' + P + r'\tools\chain_prod.sh | 92e586371b317c4368acac9fcdf7dc7be3305b91971b117e55e3adbb1c2444ee', o(P + r'\records\test_prod_start_02.txt', r'^SUMMARY 17/17$'),
     'line | ' + P + r'\ACCEPTANCE_PLAN_4090_CHECKS.md | 20 | contains "07、08 进生产前各自再跑 K5 到 K8"', o(S % 6931, r'^REHEARSAL PASS 40/40 \[\]$'), o(E + r'\noise_read_30_out.txt', r'^NOISE_ALL PASS .+$'),
     o(E + r'\noise_read_30_out.txt', r'^PASS V zero N2 equals the formal ledger \{"equal": 18832, "rows": 18832, .+$'), o(S % 6924, r'^RESULT PASS case pass \| overall PASS$'), o(S % 6938, r'^WF31_CL1012_REHEARSAL_COMPLETE [0-9a-f]{64}$'),
     o(S % 6947, r'^Ran 35 tests in 78\.636s$'), o(S % 6954, r'^\{"all_pass": true, "failed": \[\]\}$', 2), o(X + r'\mtr_blindfit_20261212\records\compare_handoff_out.txt', r'^COMPARE_HANDOFF PASS$'),
     o(X + r'\mtr_heldout_prep_20261212\records\check_split_241_out.txt', r'^SELFTEST 9/9$'), o(X + r'\mtr_heldout_prep_20261212\records\test_refusals_01.txt', r'^REFUSALS PASS 6/6$'),
     o(X + r'\mtr_label_join_20261212\records\rehearse_run_01_out.txt', r'^SUMMARY 55/55$'), 'line | ' + X + r'\mtr_label_join_20261212\r1\code\join_mtr.py | 382 | contains "real mode is not released"',
     o(E + r'\noise_read_30_out.txt', r'^PASS negative control: 0\.1 m N2 differs .+$'), o(S % 6938, r'^MTR_CHECKS_COMPLETE$', 2)]
head = t.split('```claims\n')[0]
F.write_bytes((head + '```claims\n' + '\n'.join('C%02d | %s' % (i, c) for i, c in enumerate(C, 1)) + "\nN01 | nocode | executor's own recommendation, estimate or statement of what was and was not done\n```\n").encode('utf-8'))
