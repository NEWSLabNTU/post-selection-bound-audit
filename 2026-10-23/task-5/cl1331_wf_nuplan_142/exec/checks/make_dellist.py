"""PC. Writes the deletion list draft. Paths, file counts and sizes are read from the two hosts' saved listings, never typed."""
import hashlib, re
from pathlib import Path
E = Path(__file__).resolve().parent.parent
B = 'T5\\cl1331_wf_nuplan_142\\exec\\'
read = lambda p: (E / p).read_bytes().decode('utf-8-sig').replace('\r\n', '\n')
drive, first, l142, l241 = (read('records/dellist/' + n) for n in ('dl142_drive.txt', 'dl142.txt', 'dl142_local.txt', 'dl241_local.txt'))
size = {}
for t in (first, drive):
    for p, n, b in re.findall(r'(?m)^DIR (\S+) (\d+) files (\d+) bytes', t):
        assert size.setdefault(p, (int(n), int(b))) == (int(n), int(b))
seen = re.findall(r'(?m)^SEEN (\S+)', read('records/dellist/dl241.txt'))
assert len(size) == 27 and sorted(size) == sorted(seen)
roots = {}
for h, t in (('142', l142), ('241', l241)):
    for p, n, b in re.findall(r'(?m)^ROOT (\S+) (\d+) files (\d+) bytes', t):
        roots[p] = (h, int(n), int(b))


def gb(b):
    return '0' if b == 0 else '%.2f GB' % (b / 1e9) if b >= 1e9 else '%.0f MB' % (b / 1e6)


HIS, LED = '留出历史输入的密文，去程 241→142', '留出 %s 正式账的密文，回程 142→241'
kh = '明文两份：142 `/tmp3/thsxw_wf/wf1206/cache`，241 `/home/thsxw/wf_nuplan_7b_241_a01/cache` [C10]'
kl = lambda s: '明文两份：142 `/tmp3/thsxw_wf/wf1206/%s`，241 `/home/thsxw/wf_nuplan_7b_241_a01/%s` [C1%d]' % (s, s, int(s[-1]) - 5)
kw = '输入原件：142 `/tmp3/thsxw_wf/cl788/full01_20261130_s05/full/receive` [C20]'
kp = lambda s: '同样的预测：142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6/seed_%s/formal` [C2%d]' % (s[1:], int(s[-1]) - 5)
W = '走查 100 个开发窗输入的密文'
T = [('formal01_2b4d', HIS, kh)] + [('formal01_' + k, LED % s[-2:], kl(s)) for k, s in (('f7a6', 's20261006'), ('f03c', 's20261007'), ('01c3', 's20261008'))]
T += [('walk01_3e63', W + '，第一次试传', kw), ('walk01_e1b0', W + '，断线重传演练，传到一半断开', kw), ('walk01_c413', W + '，同一演练的重传', kw),
      ('walk01_4366', W + '，第二次演练，传到一半断开', kw), ('walk01_ddfc', W + '，第二次演练的重传', kw), ('walk02_3509', W + '，走查去程', kw)]
T += [('walk02_' + k, '走查 %s 预测账的密文，回程' % s[-2:], kp(s)) for k, s in (('b547', 's20261006'), ('6341', 's20261007'), ('8e6f', 's20261008'))]
T += [('walk03_60ba', W + '，W5 重跑的去程', kw)]
T += [(w + '_setup', '建走查根时用的 100 窗输入，加密包。钥匙还在 241 的 `/home/thsxw/wf_nuplan_7b_%s/setup/key.bin`，所以仍能解开 [C30]' % w.replace('walk', 'walk_'), kw) for w in ('walk01', 'walk02', 'walk03')]
for case, what in (('intact', '收发反例试验，不改动的一组'), ('flip', '收发反例试验，密文改一位'), ('missing', '收发反例试验，少一个文件')):
    for p in sorted(size):
        if 'WF_neg-%s_' % case in p:
            T.append((p.split('WF_')[1], what + '；内容是 3 个开发窗的密文', kw))
T.append(('bench01', '测速用的随机字节，没有项目数据 [C31]', '不留，也不需要'))
rows, used, no = [], set(), 0


def add(host, path, b, what, left):
    global no
    no += 1
    rows.append('|%d|%s|`%s`|%s|%s|%s|' % (no, host, path, gb(b), what, left))


for key, what, left in T:
    hit = [p for p in size if p.split('CL1331_WF_')[1].startswith(key)]
    assert len(hit) == 1 and hit[0] not in used, key
    used.add(hit[0])
    add('Lab Drive', hit[0], size[hit[0]][1], what, left)
assert used == set(size)
d_rows, rows = rows, []
tries = [p for p in roots if p.endswith('mount_try')]
assert len(tries) == 2 and all(roots[p][1:] == (0, 0) for p in tries)
for p in tries:
    add(roots[p][0], p, 0, '空目录，试挂载时留下的 [%s]' % ('C07' if roots[p][0] == '142' else 'C08'), '没有内容')
e_rows, rows = rows, []
alone = '**这些只有这一份**'
R = {'/tmp3/thsxw_wf/wf1206_walk_01': ('走查 100 窗输入；收发反例的收发目录；`failed_01` 到 `failed_04` 四次没成的记录', kw + '；142 `/tmp3/thsxw_wf/wf1206_walk_03/cache` 也有一份。回执和失败记录：' + alone),
     '/tmp3/thsxw_wf/wf1206_walk_02': ('走查 100 窗输入；06、07、08 三颗走查预测账（W2 的依据）；反例；`failed_01` 到 `failed_03`', '预测账：241 `/home/thsxw/wf_nuplan_7b_walk_02` 有相同文件 [C24]，数值又与 142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6` 的存档账逐位相同 [C21][C22][C23]。' + kw + '。回执和失败记录：' + alone),
     '/home/thsxw/wf_nuplan_7b_walk_01': ('走查根的 241 一侧：100 窗输入、发送回执、`failed_01` 到 `failed_04`', kw + '。回执和失败记录：' + alone),
     '/home/thsxw/wf_nuplan_7b_walk_02': ('走查根的 241 一侧：100 窗输入、收到的三颗走查预测账、回执', '预测账：142 `/tmp3/thsxw_wf/wf1206_walk_02` 有相同文件 [C24]；两边都删的话，还剩 142 `/tmp3/thsxw_wf/cl788/full02_20261130_r6` 的存档账，数值逐位相同 [C21][C22][C23]。' + kw + '。回执：' + alone),
     '/home/thsxw/wf_nuplan_7b_walk_03': ('W5 重跑的 241 一侧：100 窗输入、发送回执', kw + '；142 `/tmp3/thsxw_wf/wf1206_walk_03/cache` 也有一份。回执：' + alone)}
for p, (what, left) in R.items():
    add(roots[p][0], p, roots[p][2], what, left)
assert set(R) | set(tries) | {'/tmp3/thsxw_wf/wf1206_walk_03'} == set(roots)
head = '|号|主机|完整路径|大小|里面是什么|删掉之后还剩哪几份、在哪里|\n|---:|---|---|---:|---|---|\n'
total = sum(b for n, b in size.values())
formal = sum(b for p, (n, b) in size.items() if 'formal01' in p)
rt = sum(roots[p][2] for p in R)


def sha(p):
    return 'sha | %s%s | %s' % (B, p.replace('/', '\\'), hashlib.sha256((E / p).read_bytes()).hexdigest())


def line(p, t):
    hit = [i for i, r in enumerate(read(p).replace('\r\n', '\n').split('\n'), 1) if t in r]
    assert len(hit) == 1, (p, t, hit)
    return 'line | %s%s | %d | contains "%s"' % (B, p.replace('/', '\\'), hit[0], t)


F, A, D = 'records/accept_formal.txt', 'records/walk02/accept_walk.txt', 'records/dellist/'
claims = {'C01': sha('COORD_WF142_DELLIST_20261226.txt'), 'C02': sha('REPORT_WF_NUPLAN_142_SUPP01_W5_20261226.md'),
          'C03': line(D + 'dl142.txt', 'thsxw@140.112.28.100:/home /home/thsxw/labdrive_home fuse.sshfs'),
          'C04': line(D + 'dl241.txt', 'thsxw@140.112.28.100:/home /home/thsxw/labdrive_home fuse.sshfs'),
          'C05': sha(D + 'dl142.txt'), 'C06': sha(D + 'dl142_drive.txt'), 'C07': sha(D + 'dl142_local.txt'), 'C08': sha(D + 'dl241_local.txt'), 'C09': sha(D + 'dl241.txt'),
          'C10': line(F, 'W1 project: file table digest on both hosts'), 'C11': line(F, 'W1 s20261006: file table digest on both hosts'),
          'C12': line(F, 'W1 s20261007: file table digest on both hosts'), 'C13': line(F, 'W1 s20261008: file table digest on both hosts'),
          'C20': 'output | %srecords\\dellist\\dl_cache142.txt | regex ^CACHE \\S+ 5a727c9f0fc4cafe116115db4e6bfd081119608057d272005ba3493ae6b5f8fd | exactly 4' % B,
          'C21': line(A, 'W2 s20261006: arrays that differ in any bit'), 'C22': line(A, 'W2 s20261007: arrays that differ in any bit'), 'C23': line(A, 'W2 s20261008: arrays that differ in any bit'),
          'C24': 'output | %srecords\\walk02\\accept_walk.txt | regex PASS  W1 s2026\\d+: file table digest on both hosts | exactly 3' % B,
          'C30': 'output | %srecords\\dellist\\dl_ls241.txt | regex 32 Dec .*/setup/key.bin | exactly 3' % B,
          'C31': line('bench/bench_drive.py', 'Random bytes only, no project data'),
          'C32': line(D + 'dl_ls241.txt', '/dev/sdb1       7.3T  7.0T  250G  97% /home'), 'C33': sha('checks/make_dellist.py'), 'C34': sha(D + 'dl_ls241.txt'),
          'C35': line(D + 'dl_cache241.txt', 'rc=timeout'),
          'N01': 'nocode | 分级说明', 'N02': 'nocode | 执行方自述：本轮只读，没有删除命令', 'N03': 'nocode | 执行方的建议', 'N04': 'nocode | 没有查证的事项，照实写明',
          'N05': 'nocode | 通道每次在进程里新生成密钥，见派发时的程序说明'}
text = f'''# Wayformer nuPlan（142）删除清单

Tier 3 - 删错了拿不回来；只交清单，删除要等负责人点名主机和路径 [N01]。
Action: none

写于 {{{{NOW}}}}，「Wayformer nuPlan（142）」会话。按统筹 12-26 的要求写 [C01]。本轮只读，什么都没删 [N02]。

- **一共 {no} 条。** 建议点名 1 到 29 号，共 {total / 1e9:.1f} GB，其中正式密文 {formal / 1e9:.1f} GB。30 到 34 号共 {rt / 1e9:.1f} GB，建议先留 [N03]。
- **Lab Drive 那 27 个目录存在 NAS 140.112.28.100 的 `/home` 上，142 和 241 两台都挂着，挂载点都是 `/home/thsxw/labdrive_home`** [C03][C04]。两台看到的是同一份，在一台上删，另一台也就没了。建议点名在 142 上删，241 的硬盘正忙 [N03]。
- 142 的 `/tmp3/thsxw_wf/wf1206_walk_03` 是 W5 证据，没有列入 [C02]。
- 大小是文件字节数之和，1 GB 按 10 亿字节算。读数在 [C05][C06][C07][C08][C09]，本表由脚本从读数生成 [C33]。

## 一　Lab Drive，27 个目录

密文本身都没有第二份。除 15 到 17 号外，钥匙只在当时的进程里，密文已经解不开 [N05]。最后一栏写的是同样内容的明文在哪里。

{head}{chr(10).join(d_rows)}

## 二　两个空目录

{head}{chr(10).join(e_rows)}

## 三　走查根，建议先留

{head}{chr(10).join(rows)}

先留的理由：走查的回执和失败记录只有这一份，总共才 {rt / 1e9:.1f} GB；33 号和 W5 证据是一次运行的两端 [N03]。核对脚本的输出另存在电脑 `D:\\Codex\\2026-10-23\\task-5\\cl1331_wf_nuplan_142\\exec\\records`，但那不是原始文件。

## 四　没查证的

- NAS 有没有回收站或快照，删了以后空间是否马上放出来，不知道 [N04]。
- 241 上走查输入这次没能重算摘要，硬盘太忙，超时了 [C35]。241 的 `/home` 现在用了 97%，余 250 GB [C32]。删 Lab Drive 的密文不会给 241 的硬盘腾出空间 [C04]。
- 走查 01 的失败目录名单在 [C34]。

SUPERSEDED-OK dl142.txt 读的是前 4 个 Lab Drive 目录，dl142_drive.txt 读其余 23 个，dl142_local.txt 读 142 本地目录，三份互补。
SUPERSEDED-OK dl241.txt 读的是 241 上看到的 27 个目录名和挂载，dl241_local.txt 读 241 本地目录，两份互补。

```claims
{chr(10).join(k + ' | ' + v for k, v in claims.items())}
```
'''
text = text.replace('33 号和 W5', '%d 号和 W5' % no)
body, block = text.split('```claims')
tags, have = set(re.findall(r'\[([CN]\d\d)\]', body)), set(claims)
print('rows', no, 'undefined', sorted(tags - have), 'unused', sorted(have - tags))
out = E / 'records/dellist/dellist_draft.md'
out.write_bytes(text.encode('utf-8'))
print(hashlib.sha256(out.read_bytes()).hexdigest())
