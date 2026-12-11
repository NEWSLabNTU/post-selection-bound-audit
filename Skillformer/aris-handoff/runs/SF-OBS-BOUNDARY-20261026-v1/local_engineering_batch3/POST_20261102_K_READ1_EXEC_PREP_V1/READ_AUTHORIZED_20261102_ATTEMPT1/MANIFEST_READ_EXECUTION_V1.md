# Manifest：k_read1_sur read唯一执行与验收

合同SF-OBS-BOUNDARY-20261026-v1。日期2026-11-02。
SHA-256按原件字节计算；本manifest自身SHA另在交付消息给出。

| 路径（相对本目录） | 字节 | SHA-256 |
|---|---:|---|
| `CLOSE_AUDIT_V1.json` | 806 | `156f6c9d9b50804d1e2de5a528197810a684f2775750f4a056216f932510ad8b` |
| `HOLD_RELEASE_RECORD_V1.json` | 853 | `5aa8ed72e60816cefa52bc960043495f288ccea7f3ef60bc13d0f66ba5679246` |
| `INIT_AUDIT_V1.json` | 805 | `8cb5237a91864d742f4fb438f69ff876a8bdf67ea16aa4a0388c2a5db22e70e1` |
| `METHOD_AFTER_V1.md` | 1185 | `b9e215e29137ef9e5609d23a798428559bffe86dc4f5eb131790e9409756da20` |
| `METHOD_BEFORE_V1.md` | 1302 | `cb491a74b7efd97aae0cd5aea7ecde52c6d0b9d674759194b9212daa7b2828e9` |
| `OPEN_AUDIT_V1.json` | 1012 | `4d0b3685019089328ec38e2b2748c8f4eb66ced48fffcc57273f6fa84473b477` |
| `READ_EXECUTION_AND_ACCEPTANCE_REPORT_V1.md` | 5645 | `32c4a980dcb81e82609a3a9ab1b3218d3758466045784567de625d484936d149` |
| `READ_SANITY_METRICS_V1.json` | 2576 | `1413b386980762c8999ef0e808a0b9a68ba96d8374926c90b1db32847a13c5bb` |
| `RESULT_AUDIT_V1.json` | 837 | `7932f300d22e596b3aa4af2267ba3560398d1ecc9d65e082c22a117ac16505d0` |
| `USER_APPROVAL_V1.json` | 4894 | `2092e09494c4353aa55a6235f83e2451e4fa6cf18a8f67915a0ceced4eb64eff` |
| `../../KR1/k_read1_sur/ATTEMPT1/METHOD.json` | 1632 | `41442fb952964716be9edb0c07b76b8750b56d54159a9af3d3a5ad48c39211bb` |
| `../../KR1/k_read1_sur/ATTEMPT1/report.json` | 89307 | `2543bd6bba311bfbf97d7bd55afa689af8c9fdc313be93f080846bb3f0d10826` |
| `../../KR1/k_read1_sur/ATTEMPT1/stderr.bin` | 0 | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `../../KR1/k_read1_sur/ATTEMPT1/stdout.bin` | 120773 | `e0f6bef827bfc3413e4cb9dc6896ba8070795178a151c4d35a5f199c94792e1b` |
| `../../KR1/k_read1_sur/ATTEMPT1/SUMMARY.json` | 667 | `6fcf4447c8ceb2f0deecc7669eee281a124a2d243bbfc1c45ff05c1cb509cd6c` |

结论PASS，runner/reader exit0；report89307字节，6父日志缺ego_pose均0；只对试跑scope成立。
最终policy SHA `046f3c25095ddbb12f8fdbbbf295ea1d75c90928018c947b11946e8e99d915a5`，全部开关全锁。
用户预定hold已释放：2026-11-02 23:15:05.597068+08:00。

本地动作包络：23:13:36.997468–23:14:12.387847+08:00。
服务器原始UTC：15:09:35.716515–15:10:10.156073。
reader wall4.391332293860614秒；均摊每唯一片0.337794792秒、每查询访问0.243962905秒、每D2帧67.207微秒。
不是逐分片独立计时，不含全量余量承诺。全量未执行、未批准。

无额外SSH、重试、清理、重连；未使用GPU、未读B/地图/mini/数组/排除文件，未改另一主线路径或环境；未运行K/A4/训练。
