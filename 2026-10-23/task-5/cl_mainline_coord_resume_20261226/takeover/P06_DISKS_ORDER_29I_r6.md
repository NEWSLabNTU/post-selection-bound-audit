# 241　P06 原两卷行政实测 29I [C4038][C4200][C4222]
Tier 1 - 前台只读，容量与装机分开。双卷测量与软件、日志、正式四笔均独立 [C4038][C4055][C4102]。
Action: read-only
台北 2026-12-29 09:51。第 12765 号已连通。118 原岗第零步核齐、增量本机核通过、原日志口与权限有效，未见撤回、同号、同项或在途后，收到本件即占 241 唯一前台短口一次，最晚台北 2026-12-29 10:20 受理。无其他站端请求抢占。按第 07 版两技能和核对纪律 v4 全文执行。不重发、不改字节，保留首次原证。超时确认脚本没起跑不计次，未知即停报 [C27][C1800][C4201][C4038][C4200][C4222][C4223]。
1. 原岗在 T5 以原账户经 C3895 仅向 10.4.42.241 前台送 --script C4230 --timeout 90。标识 P06_29I_241_DISKS_118。严禁更改请求。只取静默设备帮助，原解释器隔离、禁卡和缓存。统筹已核原四件入缓冲、仅取双卷两轮相隔一秒。读取两固定父目录及控制根的路径分量与元数据、双卷对应系统设备身份和写扇区。设备原识别值仅进程内使用，出域限原行政帧。不开目录内容、日志正文、业务模块、研究输入、真值或封存，不部署、写站、评分或预约 [C3895][C4230][C4231][C4606][C4807][C4810][C4232][C4233]。
2. 独占留本机尝试与退出凭据，按原测量接收端核原号、请求、两流、元记录及真实退出并交还时段。先报状态与编号。异常停留首证，缺项如实回报，不猜盘或改路。实测由统筹独核，不能拿实测做预期。软件入口可并备，另外交位。按原交接提交前提、扫描和回执 [C4038][C4102][C4103][C4230][C1800]。

第二稿独行注释解析失败，第三稿文本替换未实际命中，原输出相同，两版留存。本版改行尾注释 [C4238]。原稿因包装器两处绝对路径字串未列被拒，保留首拒。本版仅补列本机第 12 行用于命令检查的两串常量及无写说明，限读常量本身，两个实目录都禁止访问。已核原包装第 36–58 行写出均在本机审计目录，原限权与请求不变 [C4236][C3895][C4230]。

```access
READ | pc | /home/thsxw/cl131/
NOWRITE | pc | /home/thsxw/cl131/  # [C3895] ssh_log.py:12,36-58 literals only
READ | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/
NOWRITE | pc | /mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL131_probe/  # [C3895] ssh_log.py:12,36-58 literals only
READ | 241 | /home/thsxw/cl829_mtr_scoring/dev0607_26
READ | 241 | /mnt/evo/thsxw/cl829_mtr_scoring/dev0607_26
READ | 241 | /home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/01_s06_f3
READ | 241 | /sys/dev/block
READ | 241 | /sys/devices
READ | 241 | /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10
RUN | 241 | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh
RUN | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE | pc | T5\cl131_post_seed2_tools\phase_b\ssh_log
WRITE | pc | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i
```
SUPERSEDED-OK ssh_log.py 原岗核定的本口包装器，已核前次实际回执，无关专用版本不适用 [C3895][C4201]。
SUPERSEDED-OK hold_disks_order29i.txt 初版拒绝与次版、第三版、第四版拒绝证据分列，审计须保留全部原件。第四版停于首拒的版本歧义，第五版拒于注释缺同行方括号，本版补全 [C4236][C4238][C4242][C3895]。

```claims
C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C1800 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C3895 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C4038 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_primary29h.json | e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2
C4055 | sha | T5\cl_mainline_coord_resume_20261226\takeover\P09_P06_APPOINTMENTS_29H.md | 11e5dfdad26e64e2c534e6a5564b3bbfc14a4b90cdc5d91b1e5876b5dfbebc35
C4102 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\HANDOFF_P06_29H.md | 8391e825fe5ee5c08d04870be3bf5fe4e6dbae7975d8bdfb1a748a4f5c03e01e
C4103 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\CLAIMS_HANDOFF_P06_29H.txt | b4b8dddadba1433f52b5b6500f14758951acb8843e2199cec99e9631394c2c3d
C4200 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\owner_resume_29i.json | 1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02
C4201 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\12765_10.4.42.241\meta.json | cbebeea7bdfc069fbb0e933c7e287ae674ad63282a6d0ef9ee059bf00c38c474
C4222 | sha | T5\cl_mainline_coord_resume_20261226\takeover\RESUME_PRIMARY_29I_r2.md | 28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180
C4223 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_RESUME_PRIMARY_29I_r2.txt | 97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460
C4230 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\29i\P06_DISKS_29I.sh | 0c02438c2894dbba19d0899b9324e3fef245dbbfffff92f134457a01669d7d55
C4231 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\admin_29d\receive06.py | 6b09e6be582cb176598139bc7987f7c81b8da7bb55369f8170d3c54256a56f33
C4232 | sha | T5\cl_mainline_coord_resume_20261226\takeover\verify_p06_disks29i.py | 91852fad22f0b307d29b24f7c98d12d3c937faafd2092672278efc30deb1756a
C4233 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\verify_p06_disks29i.txt | 1fe2dbdda0a6a561627852c2b394e8432967b895869036f306b43efba16b1ec6
C4236 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\hold_disks_order29i.txt | 650ff7dee18f1ebf8d2556a1de68accd9d2438fb49203946bdb9df2810ab8e1f
C4238 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\hold_disks_order29i_r2.txt | 426c084a0d651eab50c73f8b2972747fa42333f80355d5d090b7d88a5e00d2bd
C4242 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\disks_order_rejections34.txt | 678f7f616bac1b3f9feb499d0c17abc340cf6481a5d2f613bbc6482c28e4a09b
C4606 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\collect_29f\disks06.py | 69dc4635ea075d9783c481b89058aa325aa08be87ef5c50d00ea33d4a4bd09b6
C4807 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\P06_ENV_29H.in.json | 0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd
C4810 | sha | T5\cl1332_mtr_nuplan_118\primary_29a\env_29h\request_h_r2.py | 453800cfe5c692501a4ffe39ab4919d5d8cade1f6ba37f4d87bcc12cb6d019f1
```
