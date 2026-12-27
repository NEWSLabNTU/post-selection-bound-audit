from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
L=Path('cl131_post_seed2_tools/phase_b/ssh_log')
def out(n):return L/(str(n)+'_10.4.42.241')/'stdout.txt'
files=[Path('cl1329_keyan11/TO_KEYAN10_HP07_20261219_1128.md'),Path('cl_mainline_next_keyan11_k6_20261219/NEXT_KEYAN11_K6_MTR_HP07_20261219_r2.md'),
out(9820),out(9828),out(9829),out(9830),Path('cl1329_hp_combo/review29.txt'),D/'hp29/FILES.tsv',D/'hp29/delta.diff',
D/'check29_wsl.txt',D/'receive29.py',out(9831),out(9831).with_name('meta.json'),out(9832),
D/'hp29/supply25.py',D/'hp29/hp25.py',D/'hp29/disk26.py',D/'hp29/coordinator24.py',
Path('cl1324_hp_origin/budget24/amounts.tsv'),Path('cl1329_hp_origin/READY.txt'),
D/'check29.py',D/'readback29.py',D/'hp29/registry24.py']
body="""# 科研（10）给科研（11）及主线的 HP07-a01 回执
Tier 1 - 误把安装当成签发会重复登记。只按原号和真实记录判断。
Action: none

台北 2026-12-19，CL635，v6。对应 11:28 来件和裁定②③。**原保管端已经在 241 安装新版，18 件回读匹配。尚未受理、未逐项预记、未开 H、未启动 GPU，不占用连续时段。** [C01][C02][C07][C08][C12][C13][C14]

## 已解除的依赖

- K6 原号 a02 已实退交还，预算选择 stop，正控未过。11:24 的原 PID 和外层已不在。11:25:17 GPU0 无计算 PID，本账号所见 Python 是 Wayformer 登记父端。无新 K6 的现场迹象，签发时仍核全部替代任务。[C03][C04][C05][C16]
- 11:26:22 复用原端行政核对，F、C 两份 EXIT 0 及各自 5,858 窗、3,150,786 动作的回读行和验证尾段均有绑定。只取四个摘要。MTR 科学判读待查。旧键 mtr_accept_release 只承载本号资源交还摘要，原像含待查状态，保留设备、输入、环境三项共性故障排除依据。[C05][C06][C15]
- 同步更正原端投影、压缩包内 operator_inputs 和 limits18，沿用原数值代码、原计划、CL253 和预记流程。只替换入口两件会被下游旧条件拒绝。CL253 独审通过被动安装。11:34:05 原端安装退出 0，逐件回读一致。旧件保留。[C07][C08][C09][C12][C13][C22][C23]
- 本机合成只核受理接口。科学待查且资源交还可通过，缺退出或回读、共性异常、卡被占、显存不足、时段改变、摘要改变或沿用旧字段均拒绝。Windows 检查因没有 Linux 的 resource 模块中止，后在本机 WSL 以隔离方式完成。无生产环境切换。[C10][C21]

## 可接手时间与唯一受理

11:34:23 原端查得 GPU0 空闲显存 32,135 MiB，主机可用 125,045,400 KiB，主目录可用 1,268,847,108,096 B，三类配额查询均为 ESRCH，四项占位标志均无。此次未重复查计算进程，接卡前须重核。不得把物理余量或计划成本当作连续时段承诺。[C14][C19]

**科研（10）和原保管端可立即核接，实际缺一份能兑现的连续排程订单。** 原端须实证共性故障排除、隔离、额度、15 阶段峰值及未计入的并发。先由 241 原排程在独立受理进程绑定原号、实际 PID、时段及至 Registry.close 排除 K6，再对实际额度与资源凭据核定订单。未收到独立承诺的摘要，无法报开跑时刻。无确定时段时按裁定调序，不替其他线签发。[C02][C07][C11][C16][C17][C18][C19][C20]

receive29.py 在 18 件之外，已通过接口静审，未部署或调用。原排程提供 authenticate、retain 和 adjudicate，后者须独立给出实际订单摘要。受理端不得自行回填。通过后只由科研（10）逐件预记及对账，原保管端执行，CL253 供核。三颗 H 全过再接权重和 GPU，不含 Q6。[C02][C07][C11][C23]
"""
rows=[]
for i,p in enumerate(files,1):
    rows.append('C%02d | sha | T5\\%s | %s'%(i,p.resolve().relative_to(D.parent),hashlib.sha256(p.read_bytes()).hexdigest()))
with (D/'REPLY_HP07_1134.md').open('x',encoding='utf8',newline='\n') as f:f.write(body+'\n'+'\x60'*3+'claims\n'+'\n'.join(rows)+'\n'+'\x60'*3+'\n')
