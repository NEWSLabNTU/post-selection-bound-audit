"""PC. Rewrite the claims block of the final report draft from the table below, digests computed here."""
import hashlib
import sys
from pathlib import Path
E = Path(__file__).resolve().parent.parent
B = 'T5\\cl1331_wf_nuplan_142\\'
f = Path(sys.argv[1])
def line(p, n, t):
    rows = (E.parent / p.replace('\\', '/')).read_bytes().decode('utf-8-sig', 'replace').replace('\r\n', '\n').split('\n')
    if t not in rows[n - 1]:
        hit = [i for i, r in enumerate(rows, 1) if t in r]
        assert hit, (p, n, t)
        print('line number corrected', p, n, '->', hit[0], 'hits', len(hit))
        n = hit[0]
    return 'line | %s%s | %d | contains "%s"' % (B, p, n, t)
def sha(p):
    return 'sha | %s%s | %s' % (B, p, hashlib.sha256((E.parent / p.replace('\\', '/')).read_bytes()).hexdigest())
def out(p, rx, n):
    return 'output | %s%s | regex %s | exactly %d' % (B, p, rx, n)
R = 'exec\\records\\'
W = R + 'walk02\\'
S, F3 = R + 'state142_1225.txt', R + 'formal_run_03.txt'
C = {
 13: line(R + 'accept_formal.txt', 48, 'RESULT FAIL W5 241: refused paths, h5py loaded; W5 142: refused paths, h5py loaded'),
 16: line('RELEASE_ADDENDUM_02_WF_NUPLAN_20261222.md', 30, 'W1 到 W5 全部通过，才算正式账核收完成'),
 17: out(W + 'accept_walk.txt', 'PASS  W[14] ', 34),
 18: line(W + 'neg_channel_newdrive.txt', 10, 'RESULT PASS'),
 19: out(W + 'accept_walk.txt', 'PASS  W2 ', 12),
 20: line(S, 72, 'CHILD s20261006 exit=0 2026-12-23 20:27:05'),
 21: line(S, 78, 'CHILD s20261007 exit=0 2026-12-24 00:06:59'),
 22: line(S, 84, 'CHILD s20261008 exit=0 2026-12-24 04:11:37'),
 23: line(W + 'neg_w3b.txt', 26, 'RESULT PASS'), 24: line(W + 'neg_w3.txt', 27, 'RESULT PASS'),
 25: line(W + 'accept_w5b.txt', 31, 'RESULT PASS'),
 26: out(R + 'accept_formal.txt', 'PASS  W5 (241.142): must fail, four probe paths'.replace('(241.142)', '...'), 2),
 27: line(R + 'final\\final142_c.txt', 111, 'kept=28001173504'),
 28: out(R + 'accept_formal.txt', 'INDEX and HEADER equal on both hosts', 3),
 29: line('exec\\ACCEPTANCE_PLAN_r5.md', int(sys.argv[2]), '命中 0 条，h5py 未载入'),
 30: sha(W + 'w5_refused_list.txt'), 31: sha(W + 'w5_h5.txt'),
 32: line(R + 'formal_run_01.txt', 30, 'after 1121s'), 33: line(S, 67, 'waited=60950s 2026-12-23 15:38:51'),
 34: line(R + 'final\\timing_formal.txt', 3, '17224.0s'), 35: line(R + 'final\\timing_formal.txt', 4, '13156.7s'),
 36: line(R + 'final\\timing_formal.txt', 5, '14631.2s'), 37: line(F3, 1, '2026-12-25 13:47:27'),
 38: line(F3, 10, 'after 5011s'), 39: line(F3, 18, 'after 3259s'), 40: line(F3, 26, 'after 2855s'),
 41: line(F3, 9, 'no answer yet from 142 show'),
 42: line(R + 'final\\final142_c.txt', 32, 'ValueError  @ phase142.py:88'),
 43: line(R + 'final\\final142_c.txt', 86, 'CHILD s20261006 exit=0 2026-12-22 21:34:48'),
 44: line(W + '220603_142_stop07_01.out0.txt', 24, '34034 MiB, VLLM::EngineCore'),
 45: line(R + 'final\\final142.txt', 35, 'wf1206_walk_02/failed_01'),
 46: line(R + 'outage\\new_180.txt', 1, '"content_equal": true'), 47: line(R + 'outage\\old_180.txt', 1, '"content_equal": false'),
 48: line(R + 'walk01\\drill_resend_r2.txt', 17, 'second leg ok: True'),
 49: line(W + 'card_wait.txt', 14, 'RESULT PASS'), 50: line(W + 'card_hold.txt', 11, 'RESULT PASS'),
 51: line(W + 'card_cancel.txt', 12, 'RESULT PASS'),
 52: line(R + 'final\\final142_c.txt', 113, 'CHILD s20261007 exit=0 2026-12-25 14:29:49'),
 53: line(W + 'pc_restart_drill.txt', 81, 'RESULT PASS'),
 54: line(R + 'final\\final142_c.txt', 119, 'CHILD s20261008 exit=0 2026-12-25 15:14:09'),
 55: line(W + 'pc_restart_drill.txt', 77, '15:17:32 leg finished s20261008'),
 56: line(R + 'final\\timing_walk.txt', 3, '3065.8s'), 57: line(R + 'final\\timing_walk.txt', 5, '2351.9s'),
 58: line(R + 'final\\timing_walk.txt', 7, '2634.5s'),
 60: line(W + 'w5_callers.txt', int(sys.argv[3]), '/tmp3/thsxw_wf/wf1206/code/20261006.json'),
 61: line('RELEASE_ADDENDUM_02_WF_NUPLAN_20261222.md', 38, '走查根和正式根互不读写'),
 62: line(W + '214328_142_mount_try142.out0.txt', int(sys.argv[4]), 'mount rc 1'),
 63: line(W + '214332_241_mount_try241.out0.txt', int(sys.argv[5]), 'mount rc 1'),
 64: line(W + '214252_142_mount_try142.out0.txt', 1, 'REFUSED: denied word'),
 65: line(R + 'final\\disk241.txt', int(sys.argv[6]), '849767795'),
 66: line(R + 'final\\final241_c.txt', 18, 'wf_nuplan_7b_walk_01/failed_01'),
 67: line('exec\\prog\\phase142.py', 209, "digest(CODE / rel) == h, 'source ' + rel"),
 68: sha(R + 'final\\PROGRAM_DIFFS.patch'), 69: sha('exec\\prog\\drive.py'), 70: sha('exec\\prog\\phase142.py'),
 71: sha('exec\\prog\\run_all.py'), 72: sha('exec\\prog\\pump.py'),
 73: line(R + 'launch_check_r2.txt', 22, '2026-12-22 22:24:32 RESULT PASS'),
 74: out(R + 'final\\final142_c.txt', '/home/thsxw/labdrive_home/CL1331_WF_', 25),
 75: line(R + 'final\\final241_d.txt', 9, '3559063552'), 76: line(R + 'final\\final241_c.txt', 25, '97% /home'),
 77: line(R + 'final\\session_scan.txt', 6, 'tool calls from the marker: 390'), 78: sha(R + 'final\\session_scan.txt'),
 79: sha('exec\\checks\\accept.py'), 80: sha('exec\\checks\\side.py'), 81: sha('exec\\checks\\accept_w5b.py'),
 82: sha('exec\\checks\\w5b_side.py'), 83: line(W + 'digests_before_1225.txt', 11, '63304d6d21569678659788ceff77ec9b63d33f347157b9a6c8e1e204ad9d3012'),
 84: sha('exec\\ACCEPTANCE_PLAN_r5.md'), 85: out(S, 'START s2026', 3), 86: out(F3, '"retries": 0.*"retries": 0.*"retries": 0.*"retries": 0', 3),
 87: sha(R + 'final\\LEDGER_IDENTITY_20261225.txt'),
}
N = {1: '分级、用途和代价的说明', 2: '方法界限：Python 审计钩子看不到 C 层的打开；W5b 写于看到 FAIL 之后', 3: '范围说明，按派发和授权的止点',
 4: '验收范围的说明', 5: '用时口径的说明', 6: '执行方自述的错误和偏差，来自本会话经过', 7: '执行方读会话扫描后的归类',
 8: '执行方的对照判断', 9: '执行方的建议和理由；用时按走查实测估', 10: '执行方的建议和估算，字节数由传输记录和站上读数相加',
 11: '依据是电脑端最后一份查询记录的文件时间，12-23 15:12:42'}
t = f.read_text(encoding='utf-8')
head, block = t.split('```claims\n')
keep = [r for r in block.splitlines() if r[:3] in ('C01', 'C02', 'C03', 'C04', 'C05', 'C10', 'C11', 'C12', 'C14', 'C15')]
rows = keep + ['C%02d | %s' % (k, v) for k, v in sorted(C.items())]
rows += ['N%02d | nocode | %s' % (k, v) for k, v in sorted(N.items())]
rows.sort(key=lambda r: (r[0], int(r[1:3])))
import re
used, have = set(re.findall(r'\[([CN]\d\d)\]', head)), {r[:3] for r in rows}
print('undefined', sorted(used - have), 'unused', sorted(have - used))
f.write_bytes((head + '```claims\n' + '\n'.join(rows) + '\n```\n').encode('utf-8'))
print(hashlib.sha256(f.read_bytes()).hexdigest())
