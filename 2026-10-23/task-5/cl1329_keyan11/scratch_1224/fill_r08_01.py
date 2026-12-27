"""Own tool (research 11, 2026-12-24 11:1x): fill the r08 facts into my four undelivered drafts.  Every replacement
must match exactly once or nothing is written.  Sources (all on the PC, read before writing this):
  l241\\run_acc_t1s8_02_call01.txt (acceptance #11443), l241\\t1s8_admin_01_call01.txt (readout #11444),
  l241\\t1s8_look_w1224093131/105329/110343/101229/102244.txt (watcher looks), l241\\formal_estimate_02_run02_r08.txt,
  ndp_s5_port\\l241\\look_v1224101728.txt (S5 waiter #11433).
Usage: python fill_r08_01.py <cl1329_keyan11 folder>
"""
import sys
from pathlib import Path

K = Path(sys.argv[1])
L = r'T5\cl1329_keyan11\ndp_t1\r5\l241' + '\\'
ACC = L + 'run_acc_t1s8_02_call01.txt'
ADM = L + 't1s8_admin_01_call01.txt'
W0931 = L + 't1s8_look_w1224093131.txt'
W1053 = L + 't1s8_look_w1224105329.txt'
W1103 = L + 't1s8_look_w1224110343.txt'
W1012 = L + 't1s8_look_w1224101229.txt'
W1022 = L + 't1s8_look_w1224102244.txt'
EST = L + 'formal_estimate_02_run02_r08.txt'
S5L = r'T5\cl1329_keyan11\ndp_s5_port\l241\look_v1224101728.txt'
ORD = r'T5\cl1329_keyan11\ORDER_TONGCHOU_R08_RULINGS_20261224.md'

def claim(cid, path, n, text):
    return '%s | line | %s | %d | contains "%s"' % (cid, path, n, text.replace('|', '\\|'))

EXIT_TXT = '"elapsed_ns": 4610618529887, "end_ns": 1798080633312483819, "maxrss_kib": 16577036, "pid": 93441, "rc": 0'

plan = {
'REPORT_T1_WALK_SUPP03_20261224.md': (
    [('科研（11），2026-12-24 〔时〕，台北时间。', '科研（11），写于 {{NOW}}，台北时间。'),
     ('- **r08（kit05）：〔r08 结果〕**',
      '- **r08（kit05）跑完，先封成了，验收七行全过。** 09:33:42 起跑 [C60]，10:53:44 整链结束 [C61]，退出码 0，用时 4,610.6 秒 [C62]。三颗都在策略训练之前封上（比第一次策略训练早 167.1、51.4、65.3 秒），比对都相同 [C63][C64][C65]；先封件里查不到坐标和逐帧误差 [C66]；验收结果 [C67]。'),
     ('| 不过：没有先封件 [C20] | 〔r08〕 |', '| 不过：没有先封件 [C20] | 过：三颗各 5 个文件，比对、摘要、字节都相同，都在策略训练之前 [C63][C68] |'),
     ('| 过，六个文件都相同 [C10] | 〔r08〕 |', '| 过，六个文件都相同 [C10] | 过，六个文件都与 r03 相同 [C69] |'),
     ('| 过 [C11] | 〔r08〕 |', '| 过 [C11] | 过 [C70] |'),
     ('按计划判不过 [C22] | 〔r08〕 |', '按计划判不过 [C22] | 过：导出程序 rc 0，只开了它点名的 10 件输入，没有一件在 early_seal 下 [C71]；四种塞入都被拒 [C72][C73] |'),
     ('| 过：16,586,728 KiB [C12] | 〔r08〕 |', '| 过：16,586,728 KiB [C12] | 过：16,577,036 KiB [C74] |'),
     ('| 过 [C23] | 〔r08〕 |', '| 过 [C23] | 过 [C75] |'),
     ('| — | 〔r08〕 |', '| — | 过：三颗的先封件各 5,858 行、8 个数组，命中 0 [C66][C76] |'),
     ('各行的必须不通过的情形都被拦下，只有 E4 的四种塞入在 r07 上做不成 [C22]。',
      'r07 上 E4 的四种塞入做不成 [C22]；r08 上各行的必须不通过的情形都做了，都被拦下 [C72][C73][C76][C77]。'),
     ('- **r08：**〔r08〕\n- 起跑用的核',
      '- **r08：**起跑前 10 分钟的底 0.936 [C78]；起跑后三次 10 分钟平均 0.891、0.394、0.671 [C79][C80][C81]。10:13 那一次低于底的 0.70 倍，但没有连续两次，照规不停；第四个窗口碰到整链结束，不算 [C82]。10:12 那次看的时候，S5 的 0、1 号核上有别的用户（aeon）的一批进程，机器负载 101.56 [C83][C84]；10:22 负载回到 15.37 [C85]。这次低落是不是因为它，我没有查实，只是时间对得上；别人的进程我没碰。\n- 起跑用的核'),
     ('r07 是 8、11、15、16、17、18、21、22 [C29]；r08 〔r08〕。', 'r07 是 8、11、15、16、17、18、21、22 [C29]；r08 是 2、4、5、6、7、11、14、16 [C86]。'),
     ('r07 [C31][C32][C33]；r08 〔r08〕。', 'r07 [C31][C32][C33]；r08 [C87][C88][C89]。'),
     ('- r08 〔r08〕\n', '- r08 外层峰值 16,577,036 KiB，结果里的峰值 16,974,884,864 字节 [C74]，与 r07 相近。第一颗在计时那一刻是 15,699,263,488 字节，到策略训练结束是 16,974,884,864 字节 [C90][C91]。这一次先封写了盘，峰值仍在 22,372,084 KiB 之下 [C74]，32 GiB 的上限照旧成立。\n'),
     ('我用同一脚本算得 〔r08〕。', '我用同一脚本算得 68.53–69.07 小时 [C92]，与统筹的数差约 0.15 小时，差在哪里我没有查。'),
     ('- **r08：**〔r08〕', '- **r08：**已跑完、已验收，没有剩下的；r08 没有按规停下，所以 r09 不起 [C61][C58]。'),
     ('- **S5：**08:17 三路都在第 32 组 [C45]，A、B 要 36 组，C 要 35 组 [C46]。06:54 到 08:17 走了 1 组，凌晨约 69 分钟一组。照这个速度外推，C 约 11:50–12:30 结束，A、B 约 13:00–14:00。**这是推算。**',
      '- **S5：**10:17 三路都到第 34 组 [C93][C94]，A、B 要 36 组，C 要 35 组 [C46]；08:17 是第 32 组 [C45]，近两小时每小时一组。照这个速度外推，C 约 11:20–12:20 结束，A、B 约 12:20–13:20。**这是推算。**S5 一结束就收，另报 [C58]。'),
     ('6. 三份稿在定稿之前，有两条引用 seal36 的行号错了一行（说明文字的第 25、27 行写成了 26、28），过闸之前已在原稿里改正；这几份稿之前没有算过摘要，也没有别的文件引用过。',
      '6. 三份稿在定稿之前，有两条引用 seal36 的行号错了一行（说明文字的 25、27 两行写成了 26、28），claims 里的引号和竖线也照闸的读法改了写法；都在过闸之前改在原稿里，这几份稿之前没有算过摘要，也没有别的文件引用过。'),
    ],
    [claim('C60', W1053, 11, '09:33:42 LAUNCHED NDPNet-T1-REHEARSAL-r08'),
     claim('C61', W1103, 16, '10:53:44 CHAIN_END NDPNet-T1-REHEARSAL-r08'),
     claim('C62', W1053, 54, EXIT_TXT),
     claim('C63', ACC, 7, 'E1 20261006 files 5 compare_ok True digests_ok True bytes_ok True dict_ok True sealed_s_after_seed_start 1240.1 s_before_first_policy_start 167.1'),
     claim('C64', ACC, 8, 's_before_first_policy_start 51.4'),
     claim('C65', ACC, 9, 's_before_first_policy_start 65.3'),
     claim('C66', ACC, 41, 'E7 20261006 rows 5858 arrays 8 hits 0 paths []'),
     claim('C67', ACC, 52, "ACC_RESULT PASS {'E1': 'PASS', 'E2': 'PASS', 'E3': 'PASS', 'E4': 'PASS', 'E5': 'PASS', 'E6': 'PASS', 'E7': 'PASS'}"),
     claim('C68', ACC, 14, 'ROW E1 PASS'),
     claim('C69', ACC, 22, 'ROW E2 PASS'),
     claim('C70', ACC, 25, 'ROW E3 PASS'),
     claim('C71', ACC, 27, "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"),
     claim('C72', ACC, 28, 'MUSTFAIL E4 a_seal_in_opened_set REFUSED'),
     claim('C73', ACC, 31, 'MUSTFAIL E4 d_seal_digest_in_binding REFUSED'),
     claim('C74', ACC, 33, 'E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084 result_peak_bytes 16974884864'),
     claim('C75', ACC, 40, 'ROW E6 PASS'),
     claim('C76', ACC, 51, 'ROW E7 PASS'),
     claim('C77', ACC, 34, 'MUSTFAIL E5 limit_plus_1 REFUSED'),
     claim('C78', W0931, 9, '09:30:01 LANEMEAN base n=3 mean=0.936'),
     claim('C79', W1053, 14, '09:53:42 CHECK ok: mean=0.891 base=0.936'),
     claim('C80', W1053, 16, '10:13:43 CHECK below 0.70 of the base: mean=0.394 base=0.936 in_a_row=1'),
     claim('C81', W1053, 18, '10:33:43 CHECK ok: mean=0.671 base=0.936'),
     claim('C82', W1103, 15, '10:53:44 CHECK window reached the chain end: not counted'),
     claim('C83', W1012, 44, '356474 aeon'),
     claim('C84', W1012, 53, 'LOAD 101.56 31.05 23.78'),
     claim('C85', W1022, 55, 'LOAD 15.37 17.19 19.81'),
     claim('C86', W0931, 10, 'CPUS NDPNet-T1-REHEARSAL-r08 [2, 4, 5, 6, 7, 11, 14, 16] base_mean=0.936'),
     claim('C87', W0931, 12, 'REFUSAL refuse_attempt rc=2'),
     claim('C88', W0931, 13, 'REFUSAL refuse_root rc=2'),
     claim('C89', W1053, 9, '09:33:39 DRY rc=0'),
     claim('C90', W1053, 23, '"VmHWM": 15699263488'),
     claim('C91', W1053, 25, '"peak_bytes": 16974884864, "pid": 93441, "seconds": 393.0, "seed": 20261006, "t": "policies end"'),
     claim('C92', EST, 9, 'formal_three_seeds_plus_joint_s 246720 248652 hours 68.53 69.07'),
     claim('C93', S5L, 5, '== LANE A lines=651 stage=601 group=34'),
     claim('C94', S5L, 17, '== LANE C lines=647 stage=599 group=34')]),
'ndp_t1_prelaunch/WALK_NDP_T1_DRAFT03_20261224.md': (
    [('- r08：同 r07，换 kit05 [C41]。结果 〔r08〕。',
      '- r08：同 r07，换 kit05 [C41]。跑完，rc 0；三颗都在策略训练之前封上，比对都相同，验收七行全过 [C52][C53]。统筹 12-24 批准用 entry37 代替补充三点名的 entry36 [C67]。'),
     ('演练模式的各项：r03、r04、r07；r08 〔r08〕。', '演练模式的各项：r03、r04、r07、r08 [C54]。'),
     ('241 上 r08 〔r08〕；其余各件', '241 上 r08 走过 [C54]；其余各件'),
     ('241 上 r08 〔r08〕 |', '241 上 r08 三颗都封上，比对都相同，都在第一次策略训练之前 [C52][C55]；先封件里查不到坐标和逐帧误差 [C56] |'),
     ('但先封没写出 [C45]；r08 〔r08〕 |', '但先封没写出 [C45]；r08 16,974,884,864 字节，先封写了盘，仍在 22,372,084 KiB 之下 [C57] |'),
     ('塞进取回件的检查没法做 [C46]；r08 〔r08〕 |', '塞进取回件的检查没法做 [C46]；r08 上导出程序只开了它点名的 10 件输入，没有一件在 early_seal 下，四种塞入都被拒 [C58][C59] |'),
     ('就在 241 上每 10 分钟再试 [C51]。结果 〔r08〕。',
      '就在 241 上每 10 分钟再试 [C51]。09:30 凑齐 8 个核（2、4、5、6、7、11、14、16）、量完底 0.936 [C60]，09:33:42 起跑 [C61]；三次检查有一次低于底的 0.70 倍，没有连续两次，没停 [C62]；10:53:44 整链结束，rc 0 [C63][C64]。验收七行全过 [C53]。'),
     ('- 核清单与数值清单摘要绑在一起：放行件草稿第三节写了建议 [C36]。',
      '- 核清单与数值清单摘要：统筹 12-24 批定写死 r07 的 8 个核和摘要 aad37f41…，正式 --dry 算出的不同就停 [C65]。kit05 下这组核的摘要还没在 241 上算过，正式 --dry 是第一次实测；放行件草稿第三、五节已照写 [C36]。\n- 起跑条件：统筹 12-24 改成 S5 已收货并经统筹验收、MTR 已让出这 8 个核、内存和磁盘够，不再要求 8 个核都空闲 [C66]。'),
    ],
    [claim('C52', ACC, 7, 'E1 20261006 files 5 compare_ok True digests_ok True bytes_ok True dict_ok True'),
     claim('C53', ACC, 52, "ACC_RESULT PASS {'E1': 'PASS', 'E2': 'PASS', 'E3': 'PASS', 'E4': 'PASS', 'E5': 'PASS', 'E6': 'PASS', 'E7': 'PASS'}"),
     claim('C54', W1053, 9, '09:33:39 DRY rc=0'),
     claim('C55', ACC, 9, 's_before_first_policy_start 65.3'),
     claim('C56', ACC, 51, 'ROW E7 PASS'),
     claim('C57', ACC, 33, 'E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084 result_peak_bytes 16974884864'),
     claim('C58', ACC, 27, "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"),
     claim('C59', ACC, 32, 'ROW E4 PASS'),
     claim('C60', W0931, 10, 'CPUS NDPNet-T1-REHEARSAL-r08 [2, 4, 5, 6, 7, 11, 14, 16] base_mean=0.936'),
     claim('C61', W1053, 11, '09:33:42 LAUNCHED NDPNet-T1-REHEARSAL-r08'),
     claim('C62', W1053, 16, '10:13:43 CHECK below 0.70 of the base: mean=0.394 base=0.936 in_a_row=1'),
     claim('C63', W1103, 16, '10:53:44 CHAIN_END NDPNet-T1-REHEARSAL-r08'),
     claim('C64', W1053, 54, EXIT_TXT),
     claim('C65', ORD, 5, '放行件写死 r07 的 8 个核（8、11、15、16、17、18、21、22）和清单摘要 aad37f41…。正式起跑前的 --dry 必须算出同一个摘要，不同就停。'),
     claim('C66', ORD, 6, '起跑条件改成：S5 已收货并经我验收，MTR 已让出这 8 个核，内存和磁盘够。不再要求 8 个核都空闲。'),
     claim('C67', ORD, 4, 'seal36/entry36 换成 seal37/entry37、kit05，批准，写进报告的偏离一节。')]),
'ndp_t1_prelaunch/EVIDENCE_NDP_T1_DRAFT03_20261224.md': (
    [('塞进先封件必须被拒的检查留给 r08 〔r08〕 |', '塞进先封件必须被拒的检查留给 r08：r08 上只开了点名的 10 件输入，没有一件在 early_seal 下，四种塞入都被拒 [C33][C34] |'),
     ('但先封没写出 [C30]；r08 〔r08〕 |', '但先封没写出 [C30]；r08 外层峰值 16,577,036 KiB，先封写了盘，仍在底之下 [C35] |'),
     ('三颗都记了拒封的原因 [C27] |', '三颗都记了拒封的原因 [C27]；r08 的 seal_log 三颗都是 sealed、compare equal [C38] |'),
     ('本机好、坏各一次都过 [C20][C21]；241 r08 〔r08〕 |', '本机好、坏各一次都过 [C20][C21]；241 r08 三颗都封上、比对相同 [C36]，E7 查不到坐标和逐帧误差 [C37] |'),
     ('| r08 验收第 E5 行 | r08 〔r08〕 |', '| r08 验收第 E5 行 | r08 过：16,577,036 KiB [C35] |'),
     ('r08 同 r07，换 kit05（entry37、seal37）[C28]。', 'r08 同 r07，换 kit05（entry37、seal37）[C28]，统筹 12-24 已批准 [C39]。'),
    ],
    [claim('C33', ACC, 27, "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"),
     claim('C34', ACC, 32, 'ROW E4 PASS'),
     claim('C35', ACC, 33, 'E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084'),
     claim('C36', ACC, 14, 'ROW E1 PASS'),
     claim('C37', ACC, 51, 'ROW E7 PASS'),
     claim('C38', ADM, 27, '["20261006", "sealed"], ["20261006", "compare equal"], ["20261007", "sealed"], ["20261007", "compare equal"], ["20261008", "sealed"], ["20261008", "compare equal"]'),
     claim('C39', ORD, 4, 'seal36/entry36 换成 seal37/entry37、kit05，批准，写进报告的偏离一节。')]),
'ndp_t1_prelaunch/RELEASE_NDP_T1_DRAFT01_20261224.md': (
    [('改成 seal37 后在 r08 上重验：〔r08〕。导出程序取回的东西里没有先封件：〔r08〕。',
      '改成 seal37 后在 r08 上重验：三颗都在策略训练之前封上，比对都相同 [C78][C79]，先封件里查不到坐标和逐帧误差 [C80]。导出程序取回的东西里没有先封件，塞进一件都被拒 [C81][C82]。'),
     ('但那次先封没写出 [C67]；r08 〔r08〕；', '但那次先封没写出 [C67]；r08 为 16,577,036 KiB，先封写了盘 [C83]；'),
    ],
    [claim('C78', ACC, 14, 'ROW E1 PASS'),
     claim('C79', ACC, 9, 's_before_first_policy_start 65.3'),
     claim('C80', ACC, 51, 'ROW E7 PASS'),
     claim('C81', ACC, 27, "E4 rc 0 opened_files 10 names ['journal/primary', 'restricted/20261006/seed.json'"),
     claim('C82', ACC, 32, 'ROW E4 PASS'),
     claim('C83', ACC, 33, 'E5 exit_rc 0 maxrss_kib 16577036 limit_kib 22372084')]),
}

out = {}
for name, (reps, claims) in plan.items():
    p = K / name
    t = p.read_text(encoding='utf-8')
    for old, new in reps:
        n = t.count(old)
        if n != 1:
            sys.exit('STOP %s: %d matches for %r' % (name, n, old[:70]))
        t = t.replace(old, new)
    anchor = '\nN01 | nocode |'
    if t.count(anchor) != 1:
        sys.exit('STOP %s: claims anchor' % name)
    t = t.replace(anchor, '\n' + '\n'.join(claims) + anchor)
    out[p] = t
for p, t in out.items():
    with open(p, 'w', encoding='utf-8', newline='\n') as f:
        f.write(t)
    print('FILLED', p.name, 'left', t.count('〔r08'), 'placeholders 〔r08')
