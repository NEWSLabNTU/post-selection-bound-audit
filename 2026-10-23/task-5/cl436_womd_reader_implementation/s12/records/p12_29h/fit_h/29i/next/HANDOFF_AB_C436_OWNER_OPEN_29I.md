# AutoBot P12 29I CL436 custody attachment to C4513

Tier 1 - 本机受托接口及共用监督接线。
Action: none

## 第零步及替换范围

共用监督派单、原第三颗 S0 派单、新共用计划及各自相邻回执已核。新候选为 `autobot_c436_owner_r2.py`，从前稿只替换监督模块名及固定 SHA-256，唯一接入 `supervise_p12_open.py`。旧 C4501 和它在受控写钩子下实退 73 的原证保留。新监督的一个行政流在 `owner(run)` 前打开，原域回调返回后写；无需在本岗添加流的例外或改写入钩子。[C01][C02][C03][C04][C05][C06][C07][C08][C09][C10][C11]

## 唯一调用路径

受托 worker 先导入本岗 r2，再用 `bind_supervisor()` 取得 C4513。原岗用 `make_owner` 交同签名 `owner(run)`。独占目录内将 `read_ab` 一次交给 `run`，依次提供 data、独立 F0 view 和 rep。C4513 调同一 `autobot_next_r2.autobot`，包含同轮 traces 的结果直交本进程受托 `retain(result)`。外层 C4513 `supervise` 等实际子进程退出后调用一次原 `after_wait`。本岗保留开始和持有状态，执行终态由外监督判定。[C05][C09][C12][C13][C14][C15]

```python
# Authorized custody worker, in a fresh isolated interpreter:
from autobot_c436_owner_r2 import bind_supervisor, make_owner

common = bind_supervisor()
owner = make_owner(
    attempt, config_raw, manifest_raw, grant_raw, expected_grant_sha,
    view_raw, expected_view_sha, frozen_cl298, retain,
)
raise SystemExit(common.worker("AutoBot", owner))

# Separate authorized supervisor imports bind_supervisor in its own interpreter:
receipt = bind_supervisor().supervise("AutoBot", approved_worker_entry)
```

工作进程和外监督均使用 `-I -B`，统一空 CUDA 可见设备和六个线程池单线程限制，按共用依赖表保留普通源码布局，核后导入。原基础父端引用 `autobot_source_29i.py`，本版固定 `autobot_source_29i_r2.py`。后者需要冻结 S0 写出源与原签 Python、NumPy 版本，并固定第三颗只从独立准入的整件无标签原账缓冲重建。旧第三颗 S0 从物理许可排除。重建在原签配置的整件摘要相符后才交现有解析器，且不落盘。[C09][C13][C14][C15][C16][C17][C18]

实际仍需原保管方给出逐件登记和其外部 SHA、独立 F0 原锚登记和独立 SHA、固定受托 worker、域内接收端、批准的 attempt 与真实执行放行。独立 F0 文档是 `{purpose, cell, name, columns, rows}`，rows 为原窗键和原锚标识，核全轴顺序与全窗列。资格与现场位置、普通代码同摘要分开认定。[C01][C05][C09][C14][C15][C18]

## 本机验收

本稿只核新增的两处绑定差异、隔离加载实际 C4513、原 worker 签名、行政流与退出次序及共同 `after_wait` 唯一调用。本机九项通过，退出 0，标准错误空。此前十七项本机 owner 回调证据沿原字节复用，未重跑。更早的草稿夹具把另一次解码的视图对象拿来比较身份，首证保留，该草稿未续用。实际整格、真实资格和站端状态此次未检。命令扫描与回执在本目录。[C10][C19][C20][C21][C22][C23][C24][C25][C26][C27][C28][C29]

```claims
C01 | sha | cl_mainline_coord_resume_20261226/takeover/P12_AB_S0_MATCH_29I.md | 71f9291bf664e7f0bfd6dc53e544a273caac70e9c710ea3956917cc3eee8b79a
C02 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AB_S0_MATCH_29I.txt | 2ad13d284fdb8606c58fa0784b449959fb66c0b05495888579891a54e2ea33bb
C03 | sha | cl_mainline_coord_resume_20261226/takeover/P12_SUPERVISOR_29I.md | 6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa
C04 | sha | cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_SUPERVISOR_29I.txt | af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516
C05 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py | ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e
C06 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/PLAN_SUP_OPEN.md | 8d771baa170a1176795c8f022f0ac0ca0c8028fe796b2009dd77159265a59081
C07 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_PLAN_SUP_OPEN.txt | 2f99eea312ab5e21f791f2d3171dc5af0b3e2964b569a54914cbf4c55c3b5dcc
C08 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/probe_hook.txt | 9b50ad573c0bd9b1c7364ac7672a3b1c1c8fd52fe4aaf82795be9a0bb01c9ef7
C09 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_c436_owner_r2.py | 3ccc6ddeeadb747d71d5ba6b535a7b470cb40fac82cd10ec8280fa43f99e26c3
C10 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_c436_owner.py | d5820fd1fb654a08ae061d8e8c9b2be9d96536c5d2c6bcc8f9f749c08a47fdbb
C11 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py | 1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad
C12 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py | 241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c
C13 | sha | cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv | 4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01
C14 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i_r2.py | d1531c99765a691e1dc28168a5a71d82fde532e1802c097f8da89f1a1acca065
C15 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_LIVE_AND_S0_29I.md | 7990e4f716b205954ce37a3e960ee2dd68c341ebf82a39670b48f1d062249b0f
C16 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/autobot_source_29i.py | 40834bbdedec057d6a0af991daf9792a55f5b082dffe6caae55b060e83981bc7
C17 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/rebuild_s0_29i.py | 79deaa1cb487e2f09ff4793592397e88b00de0c06a5e33727bcd5ed0f1d1e3b3
C18 | sha | cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json | c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987
C19 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/PLAN_AB_C436_OWNER_OPEN.md | 2335a3e699527cfa6d3422684e2e8748ff7a5798fd282f9f2ea2cb20a9a6cc43
C20 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/check_autobot_c436_owner_open.py | 944c54929942c468f7a2fbc9f6ec53a16438916679bef10b861c038cdba88283
C21 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_owner_open_first.stdout.txt | 5619eb99ab2971995c521e29e600006b4906426c1687320d05e27eb4ce04d6b0
C22 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_owner_open_first.stderr.txt | e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
C23 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_owner_open_first.exit.txt | 9a271f2a916b0b6ee6cecb2426f0b3206ef074578be55d9bc94f6f3fe3ab86aa
C24 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_owner_first.stdout.txt | 761f7eaedf735b11b97e64fd45822dfa496c7bf0686c9be1f4115a030ade3c60
C25 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/c436_next_first.stderr.txt | b00648864b957f5143ffe7e7b324105dc6d499fc768831e6fd9c38ac19372254
C26 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/HANDOFF_AB_C436_OWNER_29I.md | 9b4d2f7c5ccdc3b0fc658d5a7d4b8b11a7309ca0adeafe3a89b5c8ed715cce83
C27 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/command_scan_c436_owner.txt | 7c3c9e3fbf49f3b0ea2b92f03dbbcf0e67378f8c29a8590fea4dad8c0c8095d1
C28 | sha | cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/next/records/command_scan_c436_owner_open.txt | 353e9af1c14e4fcb89f09adb5d1763ee29ad2bcce991813a076005cec5af2278
C29 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
```
