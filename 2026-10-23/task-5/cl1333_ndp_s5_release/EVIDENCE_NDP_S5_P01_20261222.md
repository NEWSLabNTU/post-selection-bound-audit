# NDPNet S5 新号 p01：证据表

Tier 2 - 若漏记一件，跑完以后补不出来，只能换号重跑 [N01]。
Action: none
写于 2026-12-22 20:51，统筹（Claude 会话）。

|谁要用|要什么|由哪一行写下|过了什么时候就没有了|谁来核|状态|
|---|---|---|---|---|---|
|正控本身|107 组逐组结果、七项对照、两视图、三颗|`E9.json`，由 `Sink.receive` 写 [C01]|归约之后|写之前由 `verify_output` 逐组核 [C01]|本次运行会留|
|正控本身|定向故障 24 对、两种 CV 分支|随 `summary` 写进同一文件 [C01]|桶 0 的进程退出|同上|会留|
|出问题时查因|第一次报错的阶段、类型、时刻、包内行号|`lanes5.py` 的 `fault` 记录 [C02]|进程退出|本机十四处抛错都核过一条不多、一条不少 [C03]|会留。原 S5 就缺这一件|
|定 T1 的时长|每组墙钟、CPU、峰值内存|`group` 和 `stage` 记录 [C02]|进程退出|日志本身|会留|
|证明每桶只跑一次|桶登记、每包摘要、每路退出码|`bNN.used`、`bNN.done`、`X.exit.json` [C04][C05]|运行期间|归约前由 `collect` 核 [C02]|会留|
|T1 引用正控|跑正控的确切程序|授权里的包摘要；每路启动前逐文件核 [C06]|启动之后|T1 入口装配时比对|会留|
|T1 引用正控|正控与 T1 用同一套读取程序|T1 入口还没换这批提速文件 [C07]|不受本次影响|装 T1 时核|**要做**：T1 必须换成同一批文件，否则这份正控不能给它作证|
|收货|三路退出码的核收程序|原核收程序认 20 个退出，新做法只有三路加 20 份桶登记 [N02]|不受本次影响|科研（11）改后交我|**要做**，不挡启动|

没有“取不到”的行。两件“要做”的都不依赖运行当中的状态。

```claims
C01 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\site_custody.py | 93907e518680a82106396fa7458c5369ee71fca65149562218e80ebc109e7979
C02 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\lanes5.py | 146a4f23ced7ddad2230b43fa1e8b8aad0715a55cfce4c6789c3df497036789d
C03 | line | T5\cl1329_keyan11\ndp_s5_port\runs\RECEIPT_PC_BATTERY_f4.txt | 26 | contains "checks: 24, as expected: 24"
C04 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\rec5.py | d1514b9df495b7aa0b1d366948843b2dfe4d0646f452b34222e13ed79d91c843
C05 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\outer5.py | 3f9f711c46c1e502edca8c2c018b3b97fd89b425e0c589586a29928c744354dc
C06 | sha | T5\cl1329_keyan11\ndp_s5_port\nl04\code\entry5.py | 569874b5b25283fdc7aa5dff11769518995f5de36cc58d9b28b8bc77802031c4
C07 | line | T5\cl1329_keyan11\ndp_s5_port\nl04\code\s5_source_pins.json | 45 | contains "1201d3d09145ccc3246f1a40233f230f4171d30547502c36fcfb7"
N01 | nocode | 分级说明
N02 | nocode | 原核收程序的做法取自 START_S5.md 第 5 条的描述，程序本身由科研（11）改时再读
```
