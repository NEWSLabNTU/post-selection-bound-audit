# 本机 C 盘只读盘点（2026-12-24）

Tier 0 - 只是一份盘点；看错了不删任何东西，重量一次就能改 [N01]。
Action: read-only `c_scan_r2.py`

科研（11），按补充三第四节 [C01]。**这一节没有删任何东西。** 只量了大小和修改时间，没有打开任何文件的内容；SSH 密钥、凭据和浏览器资料的文件夹没有进去，系统还原点没有权限、没有提权。生成时间 2026-12-24 01:11。

## 一、结论

1. **近两天往 C 盘写得最多的，是 MTR WOMD（241）会话的草稿文件夹** `C:\Users\12254\AppData\Local\Temp\claude\s\424216203035`：现有 30.77 GB，其中 24.76 GB 是 12-23 00:00 以后写的，5.54 GB 是 12-23 18:00 以后写的，0.46 GB 是 12-24 00:00 以后写的 [C02]。这个文件夹是它自己的，它已经在同一目录交了自己的清单 `LEFT_MTR-WOMD-241_20261224.md`（自报 30.8 GB，其中 26.4 GB 可删）[C03]。
2. **现在已经不在快速下降。** 00:54:46 到 01:05:20 两遍之间，C 盘剩余从 23,528,173,568 字节降到 23,525,662,720 字节，只少了 2,510,848 字节 [C04][C05][C06]。量到的所有文件夹合计只多了 2,459,569 字节，几乎全是会话记录在长 [C07]。
3. 第二大的是 Claude 桌面应用自己的 `vm_bundles`（12.77 GB），文件在原地改写：两遍之间大小没变，但 10.94 GB 的文件修改时间在 12-24 00:00 以后 [C08]。它是应用程序的文件，不属于任何一个执行方，也不在可删之列。
4. 我自己（科研（11））留在 C 盘的东西合计不到 0.1 GB，清单见同目录 `LEFT_KEYAN11_20261224.md`。

## 二、各类合计（第二遍，01:04:58–01:05:20）

|类别|字节|10 分钟变化|条数|
|---|---|---|---|
|Claude Code 各会话的草稿文件夹（Temp\claude\s）|34,672,234,427|0|248 个文件夹 [C09]|
|Claude 桌面应用数据（含 vm_bundles）|13,735,490,643|+82,676|76 [C10]|
|Codex 用户数据（.codex）|9,213,142,342|0|112 [C11]|
|Claude Code 会话记录（.claude\projects，按编号）|4,138,388,342|+2,373,380|219 [C12]|
|Codex 应用数据（AppData\Local\OpenAI、Packages\OpenAI.*）|2,181,904,115|0|10 [C13]|
|Codex 临时目录（Temp\codex*）|1,656,931,511|0|6 [C14]|
|Claude Code 用户目录其余部分（.claude 下非会话记录、.claude.json）|171,799,691|+4,314|24 [C15]|
|Claude Code 每会话任务输出（Temp\claude\<项目>\<编号>）|56,516,552|+187|1,406 [C16]|
|Temp\claude 其余|55,858,536|−988|41 [C17]|
|**合计**|**65,882,266,159**|**+2,459,569**| [C07]|

另有系统文件：`pagefile.sys` 13,018,931,200 字节，`hiberfil.sys` 6,749,417,472 字节，`swapfile.sys` 16,777,216 字节 [C18][C48][C49]。

## 三、单项最大的几处

|路径|现有|12-23 00:00 后写入|12-24 00:00 后写入|是谁的|
|---|---|---|---|---|
|`Temp\claude\s\424216203035`|30.77 GB|24.76 GB|0.46 GB|MTR WOMD（241）会话 [C02][C03]|
|`AppData\Local\Claude-Data\claude_pzs8sxrjxfjjc\vm_bundles`|12.77 GB|10.98 GB（原地改写）|10.94 GB（原地改写）|Claude 桌面应用 [C08]|
|`.codex\sessions`|4.47 GB|0.28 GB|0|Codex [C19]|
|`Temp\claude\s\841274779629`|3.79 GB|0（最后写入 12-22 20:20）|0|某个 Claude Code 会话，认不出是哪个 [C20][C50]|
|`.codex\thread_history_1.sqlite`|1.82 GB|1.82 GB（12-23 16:25 改过）|0|Codex [C21]|
|`Temp\codex-lean-gate-paper-*`|1.65 GB|0（最后写入 2025-08-14）|0|Codex [C22][C51]|
|`Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache`|1.17 GB|0.10 GB|0|Codex 应用 [C23]|
|`.codex\packages`|1.13 GB|0|0|Codex [C24]|
|`Temp\claude\s\517896918089`|0.088 GB|0.065 GB|0|科研（11），本会话 [C25]|

“写入”按文件修改时间算：原地改写的文件按整份大小计，已经删掉的文件看不到 [C26]。

## 四、Claude Code 会话记录，按编号

219 个编号合计 4.14 GB [C12]，逐个编号的大小、最近修改时间、对上的会话和时间差在 `map01.tsv` [C27]。应用给出的会话列表里没有会话记录的编号，只能按“目录相同、最后活动时间最近”对；12-14 11:59 和 12-15、12-16 04:09 有一大批记录被同时改过时间，这一批对不上 [N02]。认得出的：

|编号|大小|最近修改|会话|依据|
|---|---|---|---|---|
|`1d76c98f-eaa2-463f-aa7b-74c5e904136f`|159.4 MiB|01:04:56|科研(11)，本会话|自己的编号 [C28]|
|`5d4331dc-768d-4222-841f-574e09df04b1`|337.0 MiB|00:55:56|MTR WOMD（241）|最后活动差 5.0 分钟，次近 25.2 分钟 [C29]|
|`872c300e-77fd-4ac5-8c01-f3f32c6c5c7e`|178.4 MiB|00:30:44|Dispatch novelty deep task|差 0.0 分钟，次近 20.2 分钟 [C30]|
|`37f4c331-2074-4f1d-a76c-a0a1d116f4a8`|242.9 MiB|12-22 16:58|Wayformer nuPlan Cluade|差 4.5 分钟，次近 52.0 分钟 [C31]|

其余编号（包括 218.6 MiB 的 `8b03a9f6…`、170.1 MiB 的 `0f44e22d…`、161.1 MiB 的 `e4024ce7…`）时间差在 20 分钟以上或有好几个候选，写“认不出”，不猜 [C32][C33][C34]。草稿文件夹（`Temp\claude\s\<号>`）的号也不是会话编号，除了本会话的和 MTR WOMD（241）自报的那个，其余都认不出 [N03]。

## 五、没有进去的、没有权限的

- 没有进去（只记了文件夹名和文件夹本身的修改时间）：36 个文件夹，其中 35 个是浏览器资料（Claude 桌面应用和 Codex 应用里的 Cache、Code Cache、GPUCache、IndexedDB、Local Storage、Session Storage、Network、Partitions 等，和 `.codex\browser`），1 个是凭据（`.codex\.sandbox-secrets`）[C35][C36]。`.ssh` 不在量的范围里；`.credentials.json`、`auth.json` 只取了文件本身的大小和时间，没有打开。
- 没有权限：`C:\System Volume Information`（还原点所在）写“没有权限”；`vssadmin list shadowstorage` 要管理员权限，没有提权，所以还原点占多少不知道 [C37]。
- 链接：117 个链接只记下、不跟进去 [C38]。

**要说明的一处偏差：** 第一版脚本 `c_scan.py` 00:52 冒烟时，对第一层就该跳过的 19 个文件夹（浏览器资料 17 个、`.codex\.sandbox-secrets`、`.codex\browser`）仍然往里列了文件名和大小，没有打开内容，结果在 `smoke01.json`/`smoke01.txt` 里 [C39]。我当即停了那一版的正式运行，改成 `c_scan_r2.py`，正式两遍用的是它 [C40]。

## 六、怎么量的

- `c_scan_r2.py` [C41]：只用 `os.scandir` 和不跟链接的 `stat`；00:54:46 和 01:04:58 各量一遍，隔 600 秒 [C04][C05]；结果 `scan02.json`、`scan02.txt` [C42][C43]。
- `c_recent_01.py` [C44]：同一批文件夹，按修改时间分四档累计字节，结果 `recent01.tsv` [C45]。
- `c_map_01.py` [C46]：会话记录编号对会话，结果 `map01.tsv` [C27]。
- 各类合计 `groups01.txt` [C47]。

```claims
C01 | sha | T5\cl1338_ndp_t1_prep\SUPP03_NDP_T1_WALK36_AND_C_DRIVE_20261224.md | 43ab8a2106f828dadf7733f2f73371e5fbb983df1113f9a01ea4834ae63fb3d0
C02 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 2 | contains "30766545195	30766479894	24756488551	5540494027	458694197"
C03 | line | T5\cl1343_c_drive_20261224\LEFT_MTR-WOMD-241_20261224.md | 8 | contains "26.4 GB"
C04 | line | T5\cl1343_c_drive_20261224\scan02.txt | 1 | contains "2026-12-24T00:54:46+08:00 .. 2026-12-24T00:54:58+08:00 free 23528173568"
C05 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2 | contains "2026-12-24T01:04:58+08:00 .. 2026-12-24T01:05:20+08:00 free 23526133760 .. 23525662720"
C06 | line | T5\cl1343_c_drive_20261224\scan02.txt | 3 | contains "-2510848"
C07 | line | T5\cl1343_c_drive_20261224\groups01.txt | 1 | contains "ALL bytes_pass2=65882266159 delta=2459569"
C08 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 3 | contains "12773972781	10978590824	10978590824	10978590824	10940841984"
C09 | line | T5\cl1343_c_drive_20261224\groups01.txt | 6 | contains "claude-temp-scratchpads bytes_pass2=34672234427 delta=0 rows=248"
C10 | line | T5\cl1343_c_drive_20261224\groups01.txt | 4 | contains "claude-desktop bytes_pass2=13735490643 delta=82676 rows=76"
C11 | line | T5\cl1343_c_drive_20261224\groups01.txt | 10 | contains "codex-user bytes_pass2=9213142342 delta=0 rows=112"
C12 | line | T5\cl1343_c_drive_20261224\groups01.txt | 2 | contains "claude-code-transcripts bytes_pass2=4138388342 delta=2373380 rows=219"
C13 | line | T5\cl1343_c_drive_20261224\groups01.txt | 8 | contains "codex-app bytes_pass2=2181904115 delta=0 rows=10"
C14 | line | T5\cl1343_c_drive_20261224\groups01.txt | 9 | contains "codex-temp bytes_pass2=1656931511 delta=0 rows=6"
C15 | line | T5\cl1343_c_drive_20261224\groups01.txt | 3 | contains "claude-code-user bytes_pass2=171799691 delta=4314 rows=24"
C16 | line | T5\cl1343_c_drive_20261224\groups01.txt | 7 | contains "claude-temp-sessions bytes_pass2=56516552 delta=187 rows=1406"
C17 | line | T5\cl1343_c_drive_20261224\groups01.txt | 5 | contains "claude-temp-other bytes_pass2=55858536 delta=-988 rows=41"
C18 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2148 | contains "13018931200"
C48 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2148 | contains "6749417472"
C49 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2148 | contains "16777216"
C19 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 5 | contains "4466755478	2020978379	281158926	261378462	0"
C20 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 4 | contains "3789611494	3789338661	0	0	0"
C21 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 6 | contains "1821646848	1821646848	1821646848	0	0"
C22 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 2143 | contains "1654924368	0	0	0	0"
C23 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 14 | contains "1166983252	153984108	98789563	76038982	0"
C24 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 2117 | contains "1133930039	0	0	0	0"
C25 | line | T5\cl1343_c_drive_20261224\recent01.tsv | 19 | contains "87684969	64921016	64662032	62237849	0"
C26 | line | T5\cl1343_c_drive_20261224\c_recent_01.py | 4 | contains "A file rewritten in"
C27 | sha | T5\cl1343_c_drive_20261224\map01.tsv | 47e43226ecab90f3fcae3c2321357952d20d07481c5d14d75fe3f4e981b15f0a
C28 | line | T5\cl1343_c_drive_20261224\map01.tsv | 85 | contains "1d76c98f-eaa2-463f-aa7b-74c5e904136f"
C29 | line | T5\cl1343_c_drive_20261224\map01.tsv | 108 | contains "MTR WOMD（241）	False	5.0	25.2"
C30 | line | T5\cl1343_c_drive_20261224\map01.tsv | 136 | contains "Dispatch novelty deep task	False	0.0	20.2"
C31 | line | T5\cl1343_c_drive_20261224\map01.tsv | 94 | contains "Wayformer nuPlan Cluade	False	4.5	52.0"
C32 | line | T5\cl1343_c_drive_20261224\map01.tsv | 137 | contains "1991.7	2026.0	weak"
C33 | line | T5\cl1343_c_drive_20261224\map01.tsv | 78 | contains "22.3	25.3	weak"
C34 | line | T5\cl1343_c_drive_20261224\map01.tsv | 207 | contains "15442.4	38259.7	weak"
C35 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2165 | contains "credentials or keys"
C36 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2149 | contains "NOT_ENTERED	browser profile"
C37 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2148 | contains "no permission"
C38 | line | T5\cl1343_c_drive_20261224\scan02.txt | 2169 | contains "LINK_NOT_FOLLOWED"
C39 | line | T5\cl1343_c_drive_20261224\c_scan_r2.py | 3 | contains "was still measured, so the smoke"
C40 | line | T5\cl1343_c_drive_20261224\c_scan_r2.py | 1 | contains "r2."
C41 | sha | T5\cl1343_c_drive_20261224\c_scan_r2.py | 8a39f74f06183a7aa781ffcb84b75bd850147e11818cbb896d3677af7f13f19f
C42 | sha | T5\cl1343_c_drive_20261224\scan02.json | 928ad119c9b7b9b85e39496508c005e46ce18b0a2672986911e509fe5aa223f6
C43 | sha | T5\cl1343_c_drive_20261224\scan02.txt | 7dde2106e5da8da6495b371cb8a1ff47ef11384d857d0558ef1ab52de2d0f96e
C44 | sha | T5\cl1343_c_drive_20261224\c_recent_01.py | 04ae9835a12644bf5f49a0f9e7dedc50dfd780dae7a1f9f62550b2021c1da720
C45 | sha | T5\cl1343_c_drive_20261224\recent01.tsv | 9ef962bfbda9d9b5c45dd3186cc119c73fe757bab1af85a468ea718c6a4c6843
C46 | sha | T5\cl1343_c_drive_20261224\c_map_01.py | a2f1c5015953f7529f5ab25795255b674bad4847f74873b8b7481fad313da63c
C47 | line | T5\cl1343_c_drive_20261224\groups01.txt | 11 | contains "awk sum of columns 2 and 3 per group"
C50 | line | T5\cl1343_c_drive_20261224\scan02.txt | 8 | contains "2026-12-22T20:20:05+08:00"
C51 | line | T5\cl1343_c_drive_20261224\scan02.txt | 10 | contains "2025-08-14T08:15:05+08:00"
N01 | nocode | 分级说明
N02 | nocode | 应用的会话列表没有记录编号，按时间对，对不上的写认不出
N03 | nocode | 草稿文件夹的号由应用分配，不是会话编号
```
