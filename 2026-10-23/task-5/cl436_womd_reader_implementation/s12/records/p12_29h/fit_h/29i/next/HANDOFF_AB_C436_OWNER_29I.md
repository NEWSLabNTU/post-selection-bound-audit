# AutoBot P12 29I CL436 owner callback for C4501

Tier 1 - 本机接线与人工边界验收。
Action: none

## 第零步与接法

已核原第三颗 S0 派单、共用监督派单、科研（11）的交接、CL436 前件及各自相邻回执。按第 07 版两技能和 v4。采用 C4501 的 `worker(cell, owner)` 和 `supervise(cell, worker_entry)`。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11]

本岗文件 `autobot_c436_owner.py`。受托的独立子进程用 `bind_supervisor()` 匹配普通源码，`make_owner(...)` 生成 `owner(run)`。在原独占 attempt 内，owner 只调用一次 `run(read_ab)`，一次 read_ab 返回原 data、独立 F0 view 和 rep。C4501 的 AutoBot 分支调用固定的 `autobot_next_r2.autobot`，原选参、门分、残差和 traces 随同次结果进入受托域内 `retain(result)`。父端只写开始和持有确认，确认状态等实际子进程退出。正式终态、测量筛选和唯一 `after_wait` 由共用 `supervise` 完成。保留原独占和原模式的挂接，不调用原并列执行入口或旧选参接法。[C05][C07][C08][C12][C13][C14][C15][C16]

```python
# Inside the separately authorized custody worker:
from autobot_c436_owner import bind_supervisor, make_owner

common = bind_supervisor()
owner = make_owner(
    attempt, config_raw, manifest_raw, grant_raw, expected_grant_sha,
    view_raw, expected_view_sha, frozen_cl298, retain,
)
raise SystemExit(common.worker("AutoBot", owner))

# In the separate supervisor's isolated interpreter:
common = bind_supervisor()
receipt = common.supervise("AutoBot", approved_worker_entry)
```

共用父进程给固定 child entry 传 `--p12-meter-worker AutoBot` 并等待实际退出。本岗候选不自行发令。C07 §4 的共用 next 和 stage_r2 保留相对布局，共用 supervisor 目录由绑定器加入，受托 worker 仅需允许导入本岗文件所在目录。固定 `-I -B`、空 CUDA 可见设备及六个线程池上限一，先验普通源码再加载共用入口。其中共用链指定的 Wayformer 普通源码用于既有共用模块校验，Wayformer 原保管模块不在绑定或导入范围。第三颗重建继续匹配原正式清单所指定的 Python 和 NumPy 版本。[C07][C08][C09][C12][C13][C14][C17][C18]

## 逐件资格与仍缺

基础父端引用的 `autobot_source_29i.py` 摘要为 C19。本次唯一使用第三颗内存路径的 `autobot_source_29i_r2.py` 为 C13，要求受托方提供冻结写出源，旧第三颗 S0 不在允许的物理成员集合内。各真实成员仍须独立给出用途、原生产者、首读同摘要、整件无标签依据及获准角色。旧位置和软件回执只建立位置与代码事实。重建的整件字节同首读正式配置的独立固定摘要相等才在本进程内解析。[C01][C12][C13][C14][C15][C16][C19]

实际受托人尚需提供本次固定 worker 文件与确切释放令、原域入参与资源决定、可验的真实逐件准入登记及外部预期摘要。另给独立原锚登记与独立摘要，按全轴提供 `{purpose, cell, name, columns, rows}`，其中 purpose 为 `P12 AutoBot independent F0 anchors`，rows 为原窗键和原锚标识对。实际原锚不能从 data 的键重新编造，视图顺序和全窗列必须与读头一致。还需绑定受托域内结果接收端 `retain` 和实际 interpreter 布置。未实证第三颗全量摘要或整格资源。[C01][C03][C05][C07][C09][C12][C13][C15][C16]

## 验收与命令扫描

新 C4501 接口首轮十七项观察与预期相符，退出码为 0，标准错误空。核了实际共用监督器及 AutoBot 入口字节、一读及独占、视图三元组、同一结果和 traces、外部登记摘要与视图摘要错误的拒绝。人工 run 回调和人工读头只覆盖新增接缝，实际 after_wait 的外层等待顺序沿 C08 源码。初始草稿的夹具将另一次解码的视图当同一个 Python 对象，于读入边界即停。留首 stdout、stderr 和退出，收到 C4501 后没有重试旧例，改交新的 owner 合同核验。[C08][C12][C20][C21][C22][C23][C24][C25][C26][C27][C28]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/P12_AB_S0_MATCH_29I.md | 71f9291bf664e7f0bfd6dc53e544a273caac70e9c710ea3956917cc3eee8b79a
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AB_S0_MATCH_29I.txt | 2ad13d284fdb8606c58fa0784b449959fb66c0b05495888579891a54e2ea33bb
C03 | sha | cl_mainline_coord_resume_20261226/takeover/P12_SUPERVISOR_29I.md | 6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa
C04 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SUPERVISOR_29I.txt | af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516
C05 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_LIVE_AND_S0_29I.md | 7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f
C06 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/CLAIMS_HANDOFF_AB_LIVE_AND_S0_29I.txt | 35ce2664aa455616f3ea3b370d6c16b9ae83258670fa28d0fe745c56829d0d8b
C07 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md | a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e
C08 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py | 1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad
C09 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv | 4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01
C10 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C11 | sha | cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C12 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_c436_owner.py | d5820fd1fb654a08ae061d8e8c9b2be9d96536c5d2c6bcc8f9f749c08a47fdbb
C13 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py | d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065
C14 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/rebuild_s0_29i.py | 79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3
C15 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py | 241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c
C16 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_parent_29i.py | 35503c677dbbabbc54726e10d77cf5123ea57123d1c08bb005e67f26131a3d7f
C17 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C18 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py | 6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b
C19 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i.py | 40834bbdedec057d6a0af991daf9792a55f5b082dffe6caae55b060e83981bc7
C20 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/PLAN_AB_C436_OWNER.md | 2b762e95640a09327d16161825d90b8dc2ea3dc515fdd905214949fe92fb4d4a
C21 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/check_autobot_c436_owner.py | a9e9ef308cc8837e75924d3c46ac1c513fac2d216de0c7f8c3f7113952ebd950
C22 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_owner_first.stdout.txt | 761f7eaedf735b11b97e64fd45822dfa496c7bf0686c9be1f4115a030ade3c60
C23 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_owner_first.stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C24 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_owner_first.exit.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C25 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_next_first.stdout.txt | b102cee70f56f78e318188d7df1c0e03f24846ba81bd9e7f9d9ef509d4e62ea4
C26 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_next_first.stderr.txt | b00648864b957f5143ffe7e7b324105dc6d499fc768831e6fd9c38ac19372254
C27 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_next_first.exit.txt | 4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865
C28 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/command_scan_c436_owner.txt | SCAN_SHA_PENDING
```
