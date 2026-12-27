=== KEYS
ret = cl_mainline_next_keyan10_return_20261220/NEXT_KEYAN10_RETURN_20261220.md
co241 = cl131_post_seed2_tools/phase_b/ssh_log/10153_10.4.42.241/stdout.txt
wait2 = cl1329_keyan11/newnum/a03/waits/WAIT_b77elqq98_20261220.txt
net21 = net_tools/records/reconnect_20261221_044025.txt
pace21 = cl131_post_seed2_tools/phase_b/ssh_log/10303_10.4.42.241/stdout.txt
st21 = cl131_post_seed2_tools/phase_b/ssh_log/10302_10.4.42.241/stdout.txt
wait3 = cl1329_keyan11/newnum/a03/waits/WAIT_bv0ej3ofw_20261221.txt
net21b = net_tools/records/reconnect_20261221_174330_vpn_only.txt
pace91 = cl131_post_seed2_tools/phase_b/ssh_log/10352_10.4.42.241/stdout.txt
endst = cl131_post_seed2_tools/phase_b/ssh_log/10381_10.4.42.241/stdout.txt
pace107 = cl131_post_seed2_tools/phase_b/ssh_log/10385_10.4.42.241/stdout.txt
gsum = cl1329_keyan11/newnum/a03/GROUPSUM_a03_10385.txt
watchend = cl131_post_seed2_tools/phase_b/ssh_log/10386_10.4.42.241/stdout.txt
end = cl1329_keyan11/newnum/a03/END_a03_01.log.txt
exitj = cl1329_keyan11/newnum/a03/r2/e9_a03/event/exit241.json
timj = cl1329_keyan11/newnum/a03/r2/e9_a03/event/timing241.json
wk = cl1329_keyan11/newnum/a03/r2/e9_a03/worker24.py
r1651 = cl1329_keyan11/OWNER_RULING_K6_A03_20261219.txt
board = cl_mainline_board_20261221/MAINLINE_BOARD_20261221.md
=== WHEN
{{NOW}}
=== HEADLINE
**第三个模型还没有正式数字。** DenseTNT 的正控 K6 新号 a03 已在 241 上跑完 107 组，12 月 21 日 23:12:53 外层退出，退出码 0，用时 133,578.75 秒，在 64 小时上限内。[@endst][@exitj][@dir]

退出码 0 说明程序跑完了，不等于科学验收。正控能不能采信，要由原端按主线总表列的各项核实；核实通过，才能走到一次 T1，T1 仍要另批。[@board][@r1651]
=== STATE_K6
| DenseTNT K6 新号 a03 | 已跑完，退出码 0，待原端核实 | 107 组都跑完，12 月 21 日 23:12:53 外层退出；用时 133,578.75 秒，上限 230,400 秒；全程没有故障记号 [@endst][@exitj][@dir] |
=== STATE_MTR
已交回科研（10） | 交回前我做的部分已做完，没有在跑的东西 [@e.C17][@ret]
=== A03
**107 组都跑完了，12 月 21 日 23:12:53 外层退出，退出码 0。** 12 月 20 日 10:06 发号，10:15 起由 241 独立运行，10:43 由 241 自己决定跑满 107 组。全程没有故障、分支故障或终止故障记号。[@launch][@dec][@endst]

| 量 | 实测 |
|---|---:|
| 初始化 I | 980.93 秒 [@dec] |
| 首组 G | 1,225.92 秒 [@dec] |
| 按登记算式估的全程 | 171,842 秒，即 47.73 小时 [@dec] |
| 实际用时，12 月 20 日 10:06:34 起进程到外层退出 | 133,578.75 秒，即 37.11 小时 [@exitj][@endst] |
| 上限 | 230,400 秒，即 64 小时 [@dir] |
| 107 组每组用时 | 1,146.9 到 1,477.9 秒，平均 1,239.1 秒 [@gsum][@pace107] |
| 超过 1,650 秒的组 | 0 组 [@gsum] |
| 处理器时间，用户态与内核态 | 129,493.21 秒与 3,353.13 秒 [@exitj] |

- **依据。** 你 12 月 19 日 16:51 的裁定：a05 一结束就启动，三颗私表各用一次，数值环境按 a02 原绑定。分段对照的结果支持首组在预算内。[@r1651][@d.C04][@d.C05]
- **启动时的 241。** 可用主存 118.11 GiB，负载 1.63。[@ready]
- **107 组全程的主存。** 这一项照 16:51 裁定第 5 条记录，各项如下。[@r1651][@endst][@exitj]
  - 进程常驻内存的峰值 18.21 GiB，与外层记下的最大常驻 19,092,936 KiB 一致。[@endst][@exitj]
  - 进程匿名内存加内存里的数据行，合计峰值 44.98 GiB，出现在 12 月 20 日 13:03。[@endst]
  - 241 可用主存最低 45.18 GiB，出现在 12 月 20 日 16:48。[@endst]
  - 退出后 23:21，可用主存 103.38 GiB。[@endst]
- **收口。** 23:22 我用工具包自带的收口步骤读结束状态，`cached`、`timing`、`exit` 各一次，退出码都是 0。计时项写着 107 个组记号、外层已退出、没有故障。[@end][@timj]
- **预算收口记号。** 记号写着 107 组、`full107`、`release` 为 false。代码里这一项一律写 false，意思是程序本身不放行结果。[@exitj][@wk]
- **结果内容我没有打开。** 我读的都是管理记号。241 上我起的主存记录器在 23:12:57 写完最后一笔后自行停了，23:24 已没有这个进程。[@end][@watchend]
=== MTR_NOW
**MTR 这条线 12 月 20 日已交回恢复统筹的科研（10），我这边没有在跑的东西。** 下面是交回前我做过的部分。[@ret]
=== OTHER
- 12 月 21 日傍晚到 241 的 VPN 又断了一次，本机 16:56 和 17:41 两次看不到 241。WiFi 一直连着，17:43 我按规则只把两条 VPN 重连一次，四台机器的 22 端口都通了。a03 没有中断，17:31 已完成 91 组。[@wait3][@net21b][@pace91]
- Wayformer 线在 241 上自动跑过一次约 36 分钟的替身演练，用显卡，主线已批；a03 用处理器。[@d.C26]
=== NEXT
**没有要你现在裁定的事。**

- **K6 a03 的结束状态交主线和科研（10）。** 主线 12 月 21 日的总表写明，下面这些要由原端核实：共同过门名单、植入与打乱、独算、故障检出、双向交叉验证、真实退出与实耗。满足原 E8 与现场条件，才能走到一次 T1。T1 仍要另批，合并申请在科研（10）那边。[@board][@r1651]
- **我这边的事已收完。** 承接的 K6 a03 和 243 的 10 个窗都已收完，服务器上没有我在跑的东西。[@ret][@endst][@watchend][@ten]
