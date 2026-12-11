# CL186 STEP2B 回报

- 派发文件的 SHA-256 与用户指定的完整值一致。
- v2 清单收入 32,285 个文件，共 885,025,869 字节。根目录 README 指向 v2 校验清单。
- `SHA256SUMS_FINAL_v2.txt` 的 SHA-256 为 `f91f61bc8ef304a7052075130899c01a902765a0cbd7ee74afa9ce9529dbb93c`。
- `CHANGED_SINCE_INVENTORY.tsv` 有 2 条。两个源文件重新扫描通过，复制件和清单已更新。
- 第 6 步通过。推送前本地备份的 32,285/32,285 条 SHA-256 匹配。
- 第 8 步通过。关闭换行转换后重克隆，确认 `HEAD` 为 `f5eec65bd3e1003bca823eb236cb6a657ede4860`、v2 清单哈希匹配、32,285/32,285 条校验匹配。Git 在提交和克隆时按命令启用 Windows 长路径支持。

## 移出本次备份的目录

| 目录 | 文件数 |
| --- | ---: |
| `cl185_seed1_consistency_review/` | 12 |
| `cl186_code_backup_repo/` | 1 |
| `cl187_third_model_candidates/` | 142 |
| `cl188a_lit_round3_codex/` | 1 |
| `cl188b_lit_round3_claudecode/` | 1 |
| 合计 | 157 |

## 提交与推送

### 第 1 批

- 目录范围 `(T5 root)` 至 `cl97_0001_accept_g1_g3`。本批共 336,079,852 字节。
- 提交哈希 `61d0756eb086913571ab493b4bfa223150d27cd4`
- 提交时间 `2026-11-14T17:06:28+08:00`

```text
To https://github.com/YatmingLuk/agent-selection-audit-code.git
 * [new branch]      main -> main
```

### 第 2 批

- 目录范围 `cl98_server_test_d0_tools` 至 `task_D_batch6_recovery_approval_final_v0_1`。本批共 390,448,457 字节。
- 提交哈希 `5b2a5caafae6b43da53d0c5d8e7645dd1d0abcf2`
- 提交时间 `2026-11-14T17:08:43+08:00`

```text
To https://github.com/YatmingLuk/agent-selection-audit-code.git
   61d0756..5b2a5ca  main -> main
```

### 第 3 批

- 目录范围 `task_D_batch6_recovery_approval_final_v0_2` 至 `task_D_v0_9_missing_root_close_recovery`。本批共 163,586,692 字节。
- 提交哈希 `f5eec65bd3e1003bca823eb236cb6a657ede4860`
- 提交时间 `2026-11-14T17:12:29+08:00`

```text
To https://github.com/YatmingLuk/agent-selection-audit-code.git
   5b2a5caa..f5eec65b  main -> main
```
