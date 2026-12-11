# -*- coding: utf-8 -*-
"""Write the one-page Supplement 07 evidence summary and scope scan."""

import hashlib
import json
import re
from pathlib import Path


HERE = Path(__file__).resolve().parent
TASK = HERE.parents[1]
T5 = TASK.parent


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write(path, contents):
    with path.open('x', encoding='utf-8', newline='\n') as f:
        f.write(contents)


def scope_scan():
    names = ('243_request.txt', '241_request.txt', '142_request.txt', '243_diagnostic_request.txt',
             '243_r2_request.txt', '142_guard_request.txt')
    shell_admin = re.compile(r'\b(?:sudo|kill|pkill|killall|rm|rmdir|mv|cp|chmod|chown|touch|nohup|systemctl)\s')
    open_write = re.compile(r"\.open\(\s*['\"][wax]")
    entries = ['Codex Supplement 07. Scan of the exact remote requests archived by the named wrappers.']
    for name in names:
        p = HERE / name
        source = p.read_text(encoding='utf-8')
        assert source.startswith('nvidia-smi -L\n')
        assert not shell_admin.search(source) and not open_write.search(source)
        entries.append(f'{name} | lines 1–{len(source.splitlines())} | SHA-256 {digest(p)} | 0 write/admin matches')
    entries.extend([
        'Manual review of those requests: status, sizes, process inventory scoped by effective UID, and timed metadata reads.',
        'Manual review of pc_readback.ps1: status and ownership queries, no signals. Local capture writes raw receipts and derived evidence to the task records.',
        'The named wrapper log directories receive their ordinary local receipts. The scan covers Supplement 07 actions, rather than the historical relay actions described by its evidence.',
    ])
    path = HERE / 'scope_scan.txt'
    write(path, '\n'.join(entries) + '\n')
    return path


def main():
    x = json.loads((HERE / 'readback_summary.json').read_bytes())
    up, w, p, e, g = (x[k] for k in ('upstream', 'womd', 'partial', 'eta', 'guard'))
    f, peak, last = (x[k] for k in ('relay_failure', 'guard_peak', 'guard_latest_relay'))
    times = x['observations']
    read_time = {key: value['end'][11:19] for key, value in times.items()}
    free = x['available_bytes']
    scan = scope_scan()
    paths = [TASK / 'SUPPLEMENT_07_CL722_STATUS_READBACK.md', TASK / 'CLAIMS_SUPPLEMENT_07_CL722_STATUS_READBACK.txt',
             HERE / '243_r2_stdout.txt', HERE / '142_stdout.txt', HERE / '241_stdout.txt', HERE / 'pc_stdout.txt',
             HERE / 'pc_relay_last_stderr.txt', HERE / 'pc_relay_events_snapshot.jsonl', HERE / 'readback_summary.json',
             HERE / '142_guard_stdout.txt', HERE / 'nuplan_batches.tsv', HERE / 'READBACK_PLAN.md',
             T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py', T5 / 'cl471_wayformer_training/remote/ssh142.py',
             HERE / '243_stderr.txt', HERE / '243_diagnostic_stdout.txt', HERE / '243_observer_correction.diff',
             HERE / 'derive_python39_diagnosis.txt', scan, HERE / 'derive_readback_r2.py']
    stamp = f"2026-12-01，台北，PC 观察 {x['pc_observed'][11:19]}"
    body = f'''# CL722 补充 07｜MTR 输入状态读回

Tier 1 - 这些读数用于下一份搬运与验收派发。收据和实测速度可复查。
Action: read-only

{stamp}。派发摘要与相邻 PASS 回执一致，沿用两路的任务边界。 [C01][C02][C12]

| 项目 | 观察时间与结果 |
| --- | --- |
| **1. nuPlan 243** | **{read_time['243_r2']}**，**20/20 批，705,832 笔**。0001 沿用已核验产物，0002–0020 各有构建证书，计数与 Wayformer 对照一致。最后一批证书时间为 11/30 17:51:32（243 服务器时钟）。启动器 {up['launch_pid']}、构建 {up['worker_pids_seen_at_start'][0]} 均已退出。逐批表覆盖 0001–0020。 [C03][C09][C11] |
| **2. nuPlan 142 与 PC** | **{read_time['142']}**，**0001–0008 已落地并通过整文件校验**，三文件的证书值与 243 一致。0009 有 **{p['receipts']} 个分块回执、{p['certified_chunk_bytes']:,} B**，首个欠缺 HDF5 偏移 **{p['first_missing_offsets']['0.h5']:,} B**。0010–0020 尚未落地。142 接收进程 0 个，PC 中转进程 0 个，最后 PID **{x['pc_last_pid']}** 已退出。 [C04][C06][C09][C11] |
| **3. WOMD 241** | **{read_time['241']}**，11/30 05:03:21 完成 **100/100 片，{w['records']:,} 笔**。LZF HDF5 **{w['lzf_h5']:,} B**，含清单与逐笔摘要 **{w['lzf_products']:,} B**。原始 HDF5 **{w['raw_h5']:,} B**，含原始清单 **{w['raw_products']:,} B**。启动器 {w['launch_pid']}、构建 {w['worker_pids_seen_at_start'][0]} 均已退出。可用空间为产物盘 `/home` **{free['/home']:,} B**、来源盘 `/mnt/evo` **{free['/mnt/evo']:,} B**、`/mnt/toshiba` **{free['/mnt/toshiba']:,} B**。 [C05][C09] |

**4. 停步与剩余工时。** 最后一条 PC 事件为 11/30 **{f['last_event_clock'][11:19]}**，0009 一轮分块写入 {f['last_event_bytes'] // 2**20} MiB。**{f['at_log_mtime'][11:19]}** 的退出日志显示发端 243 SSH 无响应（{f['sender_rc']}），142 收到短流（{f['receiver_rc']}）。0009–0020 仍需发送 **{e['send_left_bytes']/1e9:.2f} GB**，全文件校验覆盖 **{e['verify_bytes']/1e9:.2f} GB**。估算自恢复后起算：用 0002–0008 实测发送 **{e['send_rate_Bps']/1e6:.2f} MB/s**、校验 **{e['verify_rate_Bps']/1e6:.2f} MB/s**，约 **{e['usual_hours']:.1f} h**。若发送维持 0009 的 **{e['slow_rate_Bps']/1e6:.2f} MB/s**，约 **{e['slow_hours']:.1f} h**。两种估算都含批间等待，进一步断线的停顿另计。 [C07][C08][C09][C20]

**5. Wayformer 护栏。** **{read_time['142_guard']}** 第三颗种子仍在 GPU1 运行，训练 PID **{g['trainer']['pid']}**（{g['trainer']['state']}），守护 PID **{g['parent_daemon']['pid']}**（{g['parent_daemon']['state']}）。训练结束前中转受步时中位数 **+10%** 降速线约束。当前 96 步中位数 **{g['median_step_s']:.5f} s**，对应参考线 **{g['step_s_at_increase_threshold']:.5f} s**。最后一轮实际中转由 **{last['baseline']:.5f}** 到 **{last['during']:.5f} s**（{last['percent']:+.2f}%）。曾在 0005 测到 **{peak['percent']:+.2f}%**（{peak['steps']} 步），上限从 16 降至 12 MiB/s。 [C04][C08][C09][C10]

**前提与范围。** 第 1–3 项用证书、文件大小和本账户进程读回，第 4–5 项用中转原始记录和定点训练时序。243 沿用 `cl131_post_seed2_tools/phase_b/ssh_log.py`，SHA-256 `{digest(paths[12])}`，241 用同一包装器，142 用 `cl471_wayformer_training/remote/ssh142.py`。`records/supp07_20261201` 保存各 wrapper 请求、原始输出及回执，逐批表和估算可复算。243 首次读回的终止总数漏计沿用的 0001，已凭原始终止行修正。估算工具的 Python 3.9 兼容性修正在同份原始输出上复跑。范围扫描覆盖本轮六个远端请求及本机读回。本轮执行限于只读状态，交付后停步。 [C03][C04][C05][C06][C09][C11][C12][C13][C14][C15][C16][C17][C18][C19]
'''
    claims = '\n'.join(f'C{i:02d} | sha | T5\\{p.relative_to(T5)} | {digest(p)}' for i, p in enumerate(paths, 1))
    path = TASK / 'DELIVERY_CL722_SUPPLEMENT_07_STATUS_READBACK_20261201.md'
    write(path, body + '\n```claims\n' + claims + '\n```\n')
    print(path, digest(path))


if __name__ == '__main__':
    main()
