"""Build the CL1144 answer from template.md; every claim is checked here before it is written. Usage: python -B make_delivery.py <out .md (new)>"""
import hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parent; CP = H.parent; T5 = CP.parent
B = r'T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath' + '\\'
P = lambda rel: T5 / rel[3:].replace('\\', '/')
def out(tag, rel, rx, n=1):
    assert '"' not in rx and '|' not in rx, tag
    got = len(re.findall(rx, P(rel).read_text(encoding='utf-8', errors='replace'), re.M)); assert got == n, (tag, got)
    return f'{tag} | output | {rel} | regex {rx} | exactly {n}'
def line(tag, rel, text):
    assert '|' not in text and '"' not in text, tag
    hit = [i for i, x in enumerate(P(rel).read_text(encoding='utf-8', errors='replace').splitlines(), 1) if text in x]; assert len(hit) == 1, (tag, hit)
    return f'{tag} | line | {rel} | {hit[0]} | contains "{text}"'
sha = lambda tag, rel: f'{tag} | sha | {rel} | {hashlib.sha256(P(rel).read_bytes()).hexdigest()}'
I = B + 'cl1144_118_next\\'; K = I + r'outputs\NUMBERS_CL1144_01.txt'; R = B + 'n0_entry\\records\\'; S1 = R + 'cl1144_survey118_01.txt'; S2 = R + 'cl1144_survey118_02.txt'
PU = B + 'contract_r3\\cl1060_clone_transport_probe\\'; FZ = B + r'contract_r3_frozen\WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md'; A4 = PU + r'push55_2026-11-20\cl428_womd_addendum04_freeze\WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md'
AD = PU + r'push39_2026-11-18\cl275_noise_controls_v0_2\NOISE_CONTROLS_REGISTRATION_ADDENDUM_01_FROZEN.md'; TR = PU + r'push14_2026-11-15\womd_registration\WOMD_TRAINING_REGISTRATION_v1_0_FROZEN.md'
S7 = B + r'seed08_prep\records\s7_stop118_01.txt'; D1 = r'T5\cl1144_dispatch_118_after_zero_job_survey\DISPATCH_CL1144_118_AFTER_ZERO_JOB_SURVEY.md'
c = [f'C01 | sha | {D1} | 04aa2f99b803e7eb59592b89fdacd5cdd117788920ae1b4b8876893d8ce2ace2', sha('C02', S1), sha('C03', S2),
     out('C10', K, r'^A\+B card_h 2\.12 '), out('C11', K, r'^A NDPNet S0 full, six passes: minutes_per_pass 7\.5 card_h 0\.75 GB 0\.14$'), out('C12', K, r'^B NDPNet 95 windows, three zero arms: forwards 171235 card_h 1\.37 GB 0\.57$'),
     out('C13', S7, r'^S7_ZERO_ARM_CHECK ..V0_bitwise_all.: false, .* ..V0.: ..rows.: 308, .bitwise_equal.: 0, '), line('C14', AD, '零幅时按正式账本的分批重做完整账本，每个动作与正式账本同键的动作逐位一致'),
     line('C15', A4, '- **C-train（主修正臂）**：偏差表在 WOMD 训练集的自车记录上拟合'), line('C16', FZ, 'CL436 arm preparation currently requires the external table even for an otherwise C-eval-based analysis'),
     out('C17', S2, r'^LIST renegade ndpnet_densetnt_dense_packs_20261202 files 100 bytes 42949128192 '), out('C18', K, r'^FREE_AT 2026-12-14T05:15:00\+08:00 3598125\d+ '), out('C19', K, r'^FREE_AT 2026-12-14T04:20:00\+08:00 3761234\d+ '),
     out('C20', K, r' C\+D card_h 1\.57 GB A-D 2\.17$'), out('C21', S1, r'^DF /mnt/renegade /dev/nvme1n1p1 ext4 1967845998592 1900926021632 46899224576 +98% /mnt/renegade$'),
     out('C22', S1, r'^PERM /mnt/renegade root:root 1777 writable_by_me yes$'), out('C23', K, r'^COPY zero job runs/receipt\.json files 29 bytes 10686 on_PC_same_digest 0 bytes 0$'),
     out('C24', B + r'dense_n1zero118\watch\watch_long_03.log', r'^  DU_RC 0 2026-12-14T00:13:02\+08:00$')]
fold = (('C25', '43091476480', '/home/thsxw'), ('C26', '22463520768', '/home/thsxw/dense_n1zero118_20261213'), ('C29', '1589305344', '/home/thsxw/dense_x118_20261211'), ('C30', '1457479680', '/home/thsxw/ndpnet_womd_prep_20261202'),
        ('C31', '687312896', '/home/thsxw/dense_s0pre118_20261213'), ('C32', '522166272', '/home/thsxw/ndpnet_densetnt_dense_linux_20261202'), ('C33', '454889472', '/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202'),
        ('C34', '148434944', '/home/thsxw/ndp_hours118_20261211'), ('C39', '8701431808', '/home/thsxw/cl820'), ('C40', '6387523584', '/home/thsxw/mtr_formal_118'), ('C41', '627580928', '/home/thsxw/mtr_eval_118_20261212'))
for t, b, p in fold: c.append(out(t, K, rf'^FOLDER {b} {p}$'))
assert round((6387523584 + 627580928) / 1e9, 1) == 7.0
c += [out('C27', K, r'^JOB_NOW 22820184064 runs 22732242944 done 26 mean_done_shard 831120620$'), out('C28', K, r'^JOB_END_ESTIMATE 301897\d+ still_to_write 73695\d+$'),
      out('C35', S1, r'^DU 42949541888\t/mnt/renegade/ndpnet_densetnt_dense_packs_20261202$'), out('C36', S1, r'^DU 16329322496\t/mnt/renegade/thsxw$'), out('C37', S2, r'^LIST renegade store files 100 bytes 10203480064$'),
      out('C38', S1, r'^DU 6125420544\t/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203$'), sha('C42', K), out('C43', K, r'^DATABASES 28 bytes 22427992064$'), out('C44', K, r'^COPY zero job checks/\.json files 28 bytes 21580 on_PC_same_digest 0 '),
      out('C45', K, r'^COPY zero job checks/\.txt files 26 bytes 17229 on_PC_same_digest 0 '), out('C46', K, r'^COPY zero job done files 28 bytes 2652 on_PC_same_digest 0 '), out('C47', K, r'^COPY zero job rows files 3 bytes 86183064 on_PC_same_digest 3 bytes 86183064$'),
      out('C48', K, r'^COPY zero job shards files 16 bytes 103368 on_PC_same_digest 16 '), out('C49', K, r'^COPY zero job code files 10 bytes 73088 on_PC_same_digest 9 '),
      out('C50', S1, r'^DF / /dev/nvme0n1p2 ext4 3936290357248 3691665293312 44595875840 +99% /$'), out('C51', S1, r'^PERM /home/thsxw thsxw:users 700 writable_by_me yes$'), out('C52', S1, r'^PERM / root:root 755 writable_by_me no$'),
      out('C53', S1, r'^PERM /mnt/renegade/thsxw thsxw:users 755 writable_by_me yes$'), out('C54', S1, r'^DF /home/thsxw/labdrive_home \S+ fuse\.sshfs 113997365571584 96094073507840 17903292063744 +85% /home/thsxw/labdrive_home$'),
      out('C55', S1, r'^PERM /home/thsxw/labdrive_home thsxw:users 777 writable_by_me yes$'), out('C56', R + 'noise_ready118_01.txt', r'^f 2026-12-13 01:42 5907239 dense08_handoff_20261212/last\.pt$'), out('C57', S1, r'^no quota command$'),
      out('C58', S1, r'^drwxr-xr-x +\d+ (aeon +users +\d+ 2026-12-13 21:16 aeon)$'), out('C59', S7, r'^/dev/nvme1n1p1 +1967845998592 +1882887294976 +64937951232 +97% /mnt/renegade$'),
      out('C60', R + 'noise_ready118_01.txt', r'^/dev/nvme1n1p1 +1967845998592 +1908618477568 +39206768640 +98% /mnt/renegade$'), out('C61', S2, r'^INODES / +244162560 +17678264 +226484296$'), out('C62', S2, r'^INODES /mnt/renegade +122101760 +9196430 +112905330$'),
      out('C63', K, r'^DENSE shards 24 draws 5992920 per_s_with_start_and_close 77\.9 '), out('C64', K, r'^NDPNET arm_lines 13 forwards 3125 wall_s 90\.09 per_s 34\.69 '), line('C65', TR, '重复前向（容差 1e-5 m、1e-6、Top-1 一致）'),
      out('C66', K, r'^C DenseTNT 95 windows, all actions, 07 and 08: forwards 117512 card_h 0\.42 GB 0\.39$'), out('C67', K, r'^D same-card 1/2/3 processes, N1:0 on 95 windows: forwards 322338 card_h_at_most 1\.15 GB 1\.07$'),
      line('C68', AD, '用正幅的生产路径（第 2 项的分批）在零幅下做全部抽取的前向'), out('C69', K, r'^E NDPNet zero N1, per seed card_h 24\.0 three 72\.0 two_cards_h 36\.0 GB per seed 9\.91 three 29\.72$'), out('C70', K, r'^F DenseTNT zero N2 without O, per seed card_h 11\.2 GB 10\.42$'),
      line('C71', FZ, 'median 30×2 error in each stratum, each at least five finite rows'), out('C72', K, r'^G training rows upper bound 387903 .* three seeds both models card_h 35\.8 two_cards_h 17\.9 GB six 7\.69$'),
      out('C73', K, r'^H NDPNet positive reading subset per seed card_h 98\.4 three 295\.3 two_cards_days 6\.2$'), out('C74', S2, r'^-rw-r--r-- 1 thsxw users 2661324800 2026-12-03 11:48 native_v1\.tar$'),
      out('C75', S1, r'^-rwxrwxrwx 1 thsxw users 2661324800 2026-12-03 12:05 native_history_complete_v1\.tar$'), out('C76', S2, r'^LIST nas ndpnet_densetnt_dense_packs_20261202 files 1 bytes 432181248 '),
      out('C77', S7, r'^S7_ZERO_ARM_CHECK .* ..V0.: .*? .max_abs_xy_m.: 8\.57\d+e-06, .max_abs_scores.: 7\.13\d+e-06, '), out('C78', S7, r'^2026-12-11T20:08:24\+08:00 SMOKE_END rc=0$'),
      out('C79', B + r'n0_entry\outputs\N0_STANDIN_R4_SUMMARY_20261208.txt', r'^checks_ndp result PASS windows 4 failures 0 '), out('C80', B + r'n0_entry\r4\tests\TEST_R4_03.txt', r'^S_SOURCE PASS units 40 changed ..Dense\.load., .const UNPERTURBED., .main., .parse_arms., .plan..'),
      sha('C81', I + r'tools\numbers_cl1144.py'), sha('C82', I + r'outputs\SCRIPT_DIGESTS_01.txt'), out('C83', S2, r'^NASW s0[678]_\d+ -rw------- 1 thsxw users 131253541 \S+ \S+ epoch32\.ckpt$', 3),
      out('C84', B + r'dense_n1zero118\watch\watch_long_02.log', r'SHARD_CHECK 2026100[678]_s\d\d rc=0 ', 26), out('C85', B + r'seed08_prep\records\order118_dense08_01.txt', r'/home/thsxw/ndpnet_densetnt_womd_cohort_raw80_20261202/final/order_20261008\.jsonl$', 2),
      'N01 | nocode | 本会话这次的动作、范围和各行的归属说明；118 上两次只读调用，其余在本机读已存文件；如实列出', 'N02 | nocode | 由实测数或登记条文推出的判断、建议和读法，不是测量结果',
      'N03 | nocode | 没有记录、没有查过或没有做过的事；找过的范围是本会话自己的文件夹和派发点名的位置']
t84 = re.findall(r'SHARD_CHECK (2026100\d_s\d\d) rc=0 ', P(B + r'dense_n1zero118\watch\watch_long_02.log').read_text(encoding='utf-8')); assert len(set(t84)) == 26
tail = '```access\nREAD   | pc  | T5\\cl1144_dispatch_118_after_zero_job_survey\nREAD   | pc  | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\nWRITE  | pc  | ' + I + '*\nWRITE  | pc  | ' + R + '*\n' \
       'READ   | 118 | /home/thsxw/dense_n1zero118_20261213\nREAD   | 118 | /home/thsxw/dense_s0pre118_20261213\nREAD   | 118 | /mnt/renegade\nREAD   | 118 | /home/thsxw/labdrive_home\n```\n\n```claims\n' + '\n'.join(sorted(c)) + '\n```'
body = (H / 'template.md').read_bytes().decode(); assert '\r' not in body and body.count('@@TAIL@@') == 1
tags = {x.split(' | ')[0] for x in c}; used = set(re.findall(r'\[([CN]\d\d)\]', body)); assert len(tags) == len(c)
print('claims', len(tags), 'unused', sorted(tags - used), 'undefined', sorted(used - tags)); assert tags == used
body = body.replace('@@TAIL@@', tail)
Path(sys.argv[1]).open('xb').write(body.encode()); print('sha256', hashlib.sha256(body.encode()).hexdigest())
