# Claude cross-model review request — v0b04 failure-evidence readback v2

请做一次二级工具复审。只读本地文件，不连接服务器，不修改真实 policy，不打开数组。

V1 已限定 PASS，但只支持 `running=false`；用户实际批准需要 `running=true + WK V2`，因此V1在执行前fail-closed、attempts=0并已释放hold。V2只修复共存证据兼容性。

请重点核对：

1. gate/runner 是否都以固定 SHA 加载 evidence v1，并在 `running=true` 时校验五项字段及决定JSON同目录回复原件的实际SHA。
2. `running=false` 时五项是否必须全null。
3. V1的固定白名单、大小上限、四项预检、单次运行、零服务器写入及所有禁止范围是否未改变。
4. adapter 对 pinned V1 的 `__file__`、gate/request/record绑定是否正确，init/open/close是否绑定V2字节。
5. 两个正例是否都使用真实gate+runner+policy副本走到SSH Popen；四个负例是否覆盖job、原文、回复SHA、false非null。
6. request v2和init draft v2的SHA及字段是否一致。

请给出 PASS/BLOCK、blocking与non-blocking清单，并记录审查者身份、模型家族和会话是否fresh。PASS只表示V2可由用户重新批准，不授权服务器动作、下一批或任何额外读取。

