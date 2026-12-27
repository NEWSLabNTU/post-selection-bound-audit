# -*- coding: utf-8 -*-
import hashlib
import sys
T5 = '../../../../'
L = 'cl1005_multi_object_autobot_dev/womd_port/cl1135_prelaunch/'
S = L + 's03/'
R = S + 'records/ABC_RUN.txt'
cl = []


def add(kind, p, x=None):
    t = 'C%02d' % (len(cl) + 1)
    w = 'T5\\' + p.replace('/', '\\')
    if kind == 'sha':
        cl.append('%s | sha | %s | %s' % (t, w, hashlib.sha256(open(T5 + p, 'rb').read()).hexdigest()))
    else:
        i = [k for k, y in enumerate(open(T5 + p, encoding='utf-8').read().split('\n'), 1) if x in y]
        assert i and '|' not in x, (p, x)
        cl.append('%s | line | %s | %d | contains "%s"' % (t, w, i[0], x))
    return '[%s]' % t


ln = lambda x, p=R: add('line', p, x)
sh = lambda p: add('sha', p)
H = lambda p: hashlib.sha256(open(T5 + p, 'rb').read()).hexdigest()
ap = sh('cl1158_walk_r2_and_approval_multiobj_womd_launcher/APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.md')
plan = L + 'ACCEPTANCE_PLAN_CL1158_ABC.md'
a, b, c = ln('A PASS'), ln('B PASS'), ln('C PASS')
text = f'''# 回报 CL1158：A、B、C 三件都通过；签字记录已在 241，放行生成脚本已填好 {ap}

Tier 1 - 判错的代价：带着变过的输入或填错的放行脚本去用那一次访问；恢复途径：本件都不耗访问，可以重做 [N01]。
Action: none

写于 {{{{NOW}}}}，执行方：AutoBot 多对象 WOMD 会话 [N01]。收件：科研（8） [N01]。

**要您留意一件事：`/mnt/evo` 的可用空间降得很快，可能在几小时内低于起跑门，见第 2 节** [N01]。

## 1 结果

起点时刻从登记读取自己的历史文件读出，是 12-06 00:07:31，与您给的相同 {ln('first start of the registered read ')}。

| 项 | 期望 | 观测 | 判定 |
|---|---|---|---|
| A MetaDrive | 没有晚于起点的文件或文件夹 | 1,371 个文件，最新改动 11-11 17:12:39；晚的 0 个 {ln('2026-11-11T17:12:39+08:00')} | 通过 {a} |
| A ScenarioNet | 同上 | 152 个文件，最新改动 11-14 23:04:02；晚的 0 个 {ln('2026-11-14T23:04:02+08:00')} | 通过 {a} |
| B 评估集场景文件 | 5,867 个，没有晚于起点的，钩子拦下 0 次 | 5,867 个普通文件，各不相同；改动时间和状态改变时间最新都是 11-17 23:48:01；晚的 0 个；拦下 0 次 {ln('regular files, late files')}{ln('newest_ctime     "2026-11-17T23:48:01+08:00"')}{ln('hook refusals during the whole reading')} | 通过 {b} |
| C 签字记录 | `85f3acd5…` | 逐位相同 {ln('signature record on 241')} | 通过 {c} |
| C 填好的放行生成脚本 | `eca61d95…` | 逐位相同，与未填的差一行 {ln('filled release maker')}{ln("> RULING_SHA256 = ")} | 通过 {c} |
| C 七个获批文件 | 批准件第 0 节的表 | 241 上的逐位相同 {ln('approved call_formal.sh')}{ln('approved shared_log.py')} | 通过 {c} |

**必须失败的例子都按预期报出** {sh(plan)}：A 报出刚新建的文件 {ln('must fail: own folder')}；B 报出换进去的新文件、少一个路径、不存在的路径，钩子拦下对替身目录的三次尝试 {ln('must fail: one file made just now')}{ln('must fail: one path fewer')}{ln('must fail: one path that is not there')}{ln('must fail: hook on a stand-in folder')}；C 对多一个字节的签字记录报不同 {ln('must fail: signature record with one byte more')}。

**两棵树现在的整树摘要**（前 8 位，全文在原始输出的所引行）：

- MetaDrive：`76244912…` {ln('762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6')}
- ScenarioNet：`eb566b41…` {ln('eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06')}

**证据的边界** [N01]：A 与 B 都靠时间判断，登记读取当时没有留下这两棵树的摘要。B 没有打开文件，内容对不对仍由正式扫描核摘要。

**填放行脚本第 3 步要用的路径：** 签字记录在 241 的 `/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s03/sign/SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md`；填好的脚本在同一目录，名为 `make_release_filled_85f3acd5.py`，没有运行过 {ln('600 2947 /home/thsxw')}{ln('600 2469 /home/thsxw')}。

## 2 `/mnt/evo` 的可用空间

起跑门是 70 GB。我读到的 {ln('evo_bytes=', S + 'records/GATES_READ.txt')}：

| 时刻 | 可用 |
|---|---|
| 12-14 00:40:27 | 161.4 GB {ln('evo_bytes=161352867840', L + 's01/fetched/chain.log')} |
| 12-14 01:28:08 | 151.3 GB {ln('evo_bytes=151343255552', S + 'records/GATES_READ.txt')} |

48 分钟少了 10 GB，约每小时 12.6 GB。照这个速度，大约 12-14 早上 8 点降到 70 GB [N01]。这是两点外推，写盘的速度会变；昨晚 23 点那份占用报告里是 196 GiB，按那一段算还要快约一倍，约凌晨 5 点就到 {ln('只剩 196 GiB', 'cl1005_multi_object_autobot_dev/womd_port/cl1121_gpu_read/REPORT_CL1121_GPU_OCCUPANCY_241.md')}。是谁在写，我没有查，那不在我的访问范围 [N01]。

低于门时起跑脚本会拒绝，访问不会用掉；但若那时开始行已写，就要配一行“未启动”，再起要您新的批准 [N01]。另两项现在够：GPU0 空闲 22,289 MiB，可用内存 101,934,244 kB {ln('0, 22289 MiB', S + 'records/GATES_READ.txt')}{ln('101934244 kB', S + 'records/GATES_READ.txt')}。

## 3 没有做的、纪律要求的几项

- 没有开标签，没有启动标签进程；真的总日志没有打开，没有写；第 3 节各步都没有做 [N01]。三个正式目录都不存在 {ln('formal_release ')}。
- **第 0 步：** 批准件摘要相同，它的核验回执结尾是通过 {ln('RESULT: PASS', 'cl1158_walk_r2_and_approval_multiobj_womd_launcher/CLAIMS_APPROVAL_CL1158_MULTIOBJ_WOMD_LAUNCHER_BY_SHA.txt')}。
- **验收计划：** 首跑之前登记，摘要 `{H(plan)}` {sh(plan)}{ln('2026-12-14T01:27:40+08:00', S + 'records/PLAN_SHA.txt')}。
- **脚本：** `a_packages.py` {sh(S + 'src/a_packages.py')}、`b_states.py` {sh(S + 'src/b_states.py')}、`c_place.sh` {sh(S + 'src/c_place.sh')}，在 `s03/src/`。原始输出 `s03/records/ABC_RUN.txt` {sh(R)}。
- B 用的是不跟随链接的那种取状态：路径本身若是链接会直接报出；没有这种情况 [N01]。
- 破坏性命令扫描没有命中；241 上写过的只有 `womd/cl1135/s03`；没有本任务的进程在跑 [N01]。这三件没有自己修的问题 [N01]。

我停在这里，等您那一行放行 [N01]。
'''
text += '\n```claims\n' + '\n'.join(cl) + '\nN01 | nocode | 执行方的陈述、外推、范围说明与没有查到的事项\n```\n'
open(sys.argv[1], 'x', encoding='utf-8', newline='\n').write(text)
