# 补充 CL1020-30c：P7 第一段让第一版等待程序照跑；不要放 R2 放行文件；取代放行 R2 [C01]

Tier 2 - 判错的代价是两个等待程序都起跑、在同一张卡上重复跑第一段。恢复途径：不读标签，可以重跑 [N01]。
Action: none [N01]

写于 2026-12-12 16:41，会话「科研（7）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_SUPP01_20261212.md` 的「Wayformer WOMD 缓存构建执行」[C02]。

## 1 实况（统筹已核）

- 16:28 你按放行 R1 [C03] 放了 `RELEASE_P7_S06.json`，返回码 0，摘要读回 OK [C04]。
- 第一版等待程序 PID 260014 已认这份文件：release ok，判据 ours_absent_free，当时空闲 22,403 MiB [C05]。
- P6 已落地，CPU 预检通过：8 窗，两次前向逐位相同 [C06]。
- 放行 R2 [C01] 是在这之后才发的，你还没读到。

## 2 裁定

1. **第一版照跑，不撤它的放行文件。** 理由 [N01]：
   - 第一段跑的程序 `ref_xy30.py` 两版是同一份 [C07]；
   - 判据都是 ours_absent_free、28,000 MiB；
   - 两版的差别只在 r2 多了逐次判定日志和每 5 秒采样，不影响结果。
   - 撤文件等于在服务器上删除，要负责人亲笔写明主机和路径 [C08]。
2. **放行 R2 作废，不要放 `RELEASE_P7_S06_R2.json`。** r2 等待程序 PID 1168751 没有这个文件就不会起跑，两个程序不会重复跑 [N01]。r2 就让它空转，不要给它发信号 [N01]。
3. **补上 r2 那两样记录：** 第一段起跑后约 1 分钟内、跑完前后，各在 241 上只读记一次 `nvidia-smi`，看卡上进程、用户和显存 [N01]。峰值和耗时用 `ref_xy30.py` 自己记的 [C09]。第一段跑完后按负责人的要求报速度。
4. 12-13 07:00 还没起跑就报我，这条照旧 [N01]。

```access
READ   | pc  | T5\cl992_wayformer_womd_training_package
WRITE  | pc  | T5\cl992_wayformer_womd_training_package\s3_exec\*
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
READ   | 241 | /mnt/evo/thsxw/womd_eval/wf_p7_cl1020
```

SUPERSEDED-OK ssh_log.py 本线 241 的记录包装；ssh_log_cl447_s15.py 是 CL447 专用变体

```claims
C01 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P7SEG1_S06_R2.md | 728dd74c74d67f1b8ae648b635c5d90660d6350fbc44fde6aaa7497938926aa5
C02 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\DELIVERY_CL1020_30_BATCH1_SUPP01_20261212.md | 7c92fa9d7331b1ba623f3042f8bdcc46be4b4c091c71e0608eb304aaab77e2ab
C03 | sha | T5\cl1020_mtr_resume_release\RELEASE_CL1020_30_WFWOMD_P6_P7SEG1_S06.md | 911296a0f00e1209b0748a6d93bbbe51510121f1f2d51a0cff1b2c716c6a28b5
C04 | output | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PLACE_RELEASE_B_console.txt | regex ^RELEASE_P7_S06\.json: OK$ | exactly 1
C05 | output | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PLACE_RELEASE_B_console.txt | regex "release": "ok", "seen": \{"compute_pids": \[3628197, 2051123\], "free_mib": 22403 | exactly 1
C06 | output | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\records\PREFLIGHT_S06_console.txt | regex ^PREFLIGHT_RC 0$ | exactly 1
C07 | sha | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7\ref_xy30.py | e5e30cf44a05cec987a11a800134f5578d23ff79d4e648e344c68ca64d3b7393
C08 | sha | T5\cl1017_ndp08_243_and_118_reuse\SUPPLEMENT_CL1017_25_SERVER_DELETE_RULE.md | 9998a9f460b47f5cfc41ca4eb952062c3d807a6a52b35948ca4b326e9ab3b731
C09 | line | T5\cl992_wayformer_womd_training_package\s3_exec\p6_p7_cl1020\code\p7_r2\ref_xy30.py | 169 | contains "peak_reserved_bytes=torch.cuda.max_memory_reserved()"
N01 | nocode | coordinator's ruling
```
