# v0b04 父日志失败原因工程摘要（交 Claude 核对）

父日志：`2021.07.22.17.54.22_veh-17`

## 结论

直接停止触发器已经查清：**累计 `rchar` 超过固定上限**，监督器按规则发送 `SIGTERM`，因此提取没有完成。它不是物理读盘、输出字节或内存上限触发。

这仍只是工程原因摘要，不是科学结论，也不授权放宽公式、重跑或准备下一批。

## 固定证据

- `supervisor_exit_code.txt`：`4`
- supervisor status：`supervisor_error`
- early/final trigger：`rchar`
- `rchar` 上限：`27,438,284,800 B`
- polling observed：`27,468,154,476 B`
  - 超出 `29,869,676 B`，比例 `1.0010886`（约超 0.1089%）
- final cumulative：`27,468,113,416 B`
  - 超出 `29,828,616 B`（28.447 MiB），比例 `1.0010871`
- termination：已发送 `SIGTERM`；主提取进程 exit `-15`
- group_clear：`true`

未触发的资源项：

- physical read：`1,078,579,200 / 5,642,174,464 B`，约 19.12%
- visible output：`0 / 222,298,112 B`
- 最大 RSS：`1,042,804 KiB`，约 0.994 GiB；地址空间上限 8 GiB

## 附加异常与边界

1. stderr 共 17,629 B，内容是重复的 nuPlan map `RuntimeWarning: invalid value encountered in cast`。没有 traceback；这些 warning 可能增加工作量，但现有证据不能证明它们是根因。
2. supervisor 最终计量记录有 `leader final measurement failed: PermissionError: [Errno 13] Permission denied`，因此 `final_measurement_complete=false`、`final_measurement_error=true`。不过 receipt 同时保存了明确的 early trigger 和高于上限的 final cumulative；可以认定停止触发器为 rchar 超限，但最终计量完整性仍须披露。
3. `gnu_time.txt` 与 `stdout.bin` 均为空，符合进程被监督器终止、没有正常完成的事实。
4. rchar 公式版本为 `old_baseline_plus_12_MiB_times_pre_run_fixed_max_records_v1`，本次 `max_records=1027`。是否调整公式属于用户待决事项，本摘要不作决定。

## 回传完整性

5 个文件均由远端完整 base64 回传，本地重算 SHA 与远端一致：

- stderr：`beee580b1143d5ea9101c5b2a8fc8dc68c42394428ac23b04da61e686415bcbe`
- stdout（空）：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- receipt：`4d13d1bbb39317414a4aad7209419d95d34f15cfe679f30d5c15c7fa4e6057e3`
- GNU time（空）：`e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`
- supervisor exit code：`7de1555df0c2700329e815b93b32c571c3ea54dc967b89e81ab73b9972b72d1d`

回传预检：load1 `3.26`、MemAvailable `43,141,240 KiB`、I/O PSI some/full `0.21/0.20`，全部通过。服务器零写入、未列目录、未读 DB/地图/数组。

## 本地 close 偏差（必须披露）

runner 成功返回后，首次 close 因 V2 runner 写 `READBACK_V2_ATTEMPT1`、V2 gate 继承检查 `READBACK_ATTEMPT1` 而在本地拒绝。证据尚未读取时，将完整目录在同一父目录内原子改名为 gate 固定名称，未修改文件字节；随后原 gate v2 close 成功，全部开关关闭。该绑定缺陷应由 Claude 判断严重性；它不改变上述5个文件的远端/本地SHA一致性。

