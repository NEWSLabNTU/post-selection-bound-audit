# Wayformer nuPlan 06　发令后的独立复核

Tier 3 - 错认是否启动会影响一次性开发集使用记录。保留原锁与原号。
Action: none

**本次结论为 HOLD，拟合未调用。** 台北时间 20:10:51，管理发令一次，行政入口退出码 1。拟合启动、开发读取器、开发取窗及未知访问均为 0。拟合程序没有子进程退出码。桌面保管端已按失败结账，不能据此续 07、08。原 r3 技术独审只适用于当时的字节，不支持复用旧票。[C02][C03][C05][C07][C08][C09][C14][C15][C19]

| 241 同号观测 | GPU0 可用 MiB | 可用主存 B | 已驻留抵扣 B | 保护 DenseTNT 后净主存 GiB |
|---|---:|---:|---:|---:|
| 20:07:56 预检 | 32,132 | 82,709,794,816 | 45,522,169,328 | 25.425 |
| 20:10:51 发前实测 | 28,680 | 66,667,073,536 | 48,162,008,560 | 12.943 |

- 净主存按前两项字节数之和除以 2 的 30 次方再减 94。间隔 174.470 秒，净余降低 12.482 GiB。显存仍高于 7,449 MiB，主存离 16 GiB 差 3.057 GiB。未识别其他占用者，不能据此归因。[C01][C05][C11][C15]
- 对 #10259 的同号外部回执逐帧重算长度、摘要，核预记与实际票据摘要，intent、terminal、admin 与 done 的对应摘要一致。room 独立核帧与同号，本身未列入 done 的摘要表。第 318 行在写 room 后、写 consume 前阻断。外层明确写入 NOT_INVOKED，这个分支在调用拟合进程之前。缺 child 或缺首次回执本身不足以判断。第 69 行只是派发端发现已经停止。[C02][C03][C04][C05][C06][C07][C10][C11][C12]
- 两次先前的合成故障是另一件事。修订后合成执行将净余固定在 16 GiB，验证了串行接线，未模拟动态跌破。管理端实际已能写入发前实测，拟合进程创建尚未发生。[C05][C11][C13][C17][C18]
- 建议下一次只处理续办权限。新行政尝试关联旧失败，先由服务器等到实测满足，再进入一次性调用，发前仍复核。维持实际时限、原锁、数值环境、首次成功和后续逐颗条件。原授权未给自动重试。本文没有签发或重新解锁。[C14][C15][C19]

按现行研究复核流程核本机原件。未读私有目录、真实日志正文、票据原文或标签，未调用服务器。[C16]

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10256_10.4.42.241\stdout.txt | 4c132fec75b8988610d8eb45264adc19a259d84a16c340f1e51e505e72ec0f38
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10258_10.4.42.241\meta.json | aa8992d18d426c85b2e936afc5a8be6dcd1c10c3a55a7ba6b25a61f22958abc2
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10258_10.4.42.241\stderr.txt | 7b956d1c44b61cc5a0d5fb03678821daef308fbb6a05b2a072cfe3eb09bcabdb
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10259_10.4.42.241\meta.json | 13208c35f177816a0906ab30c690dca21549c56a3d06f50accc4c8683f803f10
C05 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10259_10.4.42.241\stdout.txt | 067e34c7dc9bc29575f1affb01da0ccb289deb624f21c79cab7da801b766d71f
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\hold06.sh | 2660d4a47a21973071832cb23c2b87632a60841d53dbe1105a15b15d00cfa250
C07 | sha | T5\cl1330_keyan10\records\wf_pre_6_10256.txt | e70b1ca543d337b3ff5f5ab1fcc1aa662ebcffb6c7d45cf3bba8b1a11b521c0c
C08 | sha | T5\cl1330_keyan10\records\wf_original_account06.txt | 2f1344e761a3f8535ea4ca6f06a0977aa124766230021915ca32403b9908611f
C09 | sha | T5\cl1330_keyan10\wf\settle06.py | 869bfa150dff897156cef37a81fe53ba93e9b2174edd25f1b14edec5486b093c
C10 | sha | T5\cl1330_wf241_cuda_issuer\outer.py | 008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\entry_r3.py | f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\dispatch.py | c18e597f6d81b01c2eec39702bfb768adc9a422539ea9aad30e09554068af717
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\synthetic_r3.sh | b64007534a6a9b08322cba7eb218d69aa4ae267cec9a235e0fdd9b3fc39d1c58
C14 | sha | T5\cl1330_keyan10\wf\OWNER_WF241.md | a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22
C15 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C16 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C17 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10252_10.4.42.241\stdout.txt | aa3703f57621fa03009e82af2e97e338435fc8b0c35f108bf7909acfddb55372
C18 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10254_10.4.42.241\stdout.txt | 7fef2fc5d01fe67beac2f0f852dcb7da9d280b3aa63d192d0d57ac6a72c7790c
C19 | sha | T5\cl_mainline_wf241_final_20261220\INDEPENDENT_WF241_r3.md | 428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a
```
