# CL999H 补充 01：取回 24 个无命中的汇总；3 个含车辆日名的文件在 241 上另存一份把名字换成序号的副本再取回，原件不动 [C02][C03]

Tier 1 - 判错的代价是把留出车辆日名带回本机，或取回的字节与封存不一致；恢复途径：只读私有根，副本写在私有根之外，可重做。
Action: read-only
写于 2026-12-11 13:43，会话「留出线7b」。收件方：「留出套用连接」，最近交付 `exec_glue\cl999h\STOP_CL999H_SCAN_HITS.md` [C01]。打开 7b 封存汇总、逐项对照登记解读，不重跑、不再开标签，是负责人 12-11 12:09 定的（统筹转达）[C02]。本件补充 CL999H 派发（文件名含 sealed，提交检查不读这类路径，所以只按名字引用，摘要 4269657b…），第 1、2 步沿用，以下改写第 3 步。[N01]

## 0 把关停下报告

- 停得对。27 个文件的摘要与清单全部相符，24 个各类计数为 0，3 个含 `YYYY.MM.DD_veh-N` 样式的车辆日名，没有时间戳、录制名或窗口键 [C05][C06]。[N01]
- 你对“16 位时间戳”的读法照准：JSON 浮点数小数点后的长串数字不算。`policy.json` 里 3 个 15 位整数另作处置，见第 2 节第 3 条。[N01]

## 1 取回 24 个无命中的文件

- 两份清单与 22 个无命中的汇总文件按原字节取回，放到 PC 的 `exec_glue\cl999h\summaries\`（目录名不用 sealed），到本机再核一次摘要 [C06]。`policy.json` 先照第 2 节第 3 条处理后再取回。[N01]

## 2 三个含车辆日名的文件

1. 对 `contrasts_theta.json`、`displacement_v11.json`、`theta_descriptors.json`，在 241 上把每个车辆日名换成一个序号，另存为副本，原件不动 [C03]。序号规则：取三个文件里出现的全部车辆日名，按 UTF-8 字节序排列后从 1 编号；同一名字在三个文件里用同一序号。对照表只留在 241，不取回。副本写在私有根之外的 `W/summaries_indexed`（`W` 即 `/home/thsxw/cl999_ho7b_decision`）。[N01]
2. `theta_descriptors.json` 的 `top5_days` 字段（入口代码第 169 行写出）单独计数 [C03][C07]：报这一字段里名字的个数与不同名字的个数，不报名字。另两个文件也按字段路径分别报计数。[N01]
3. `policy.json` 的 3 个 15 位整数：只报它们所在的 JSON 键路径，不报数值。键路径含 time、ts、stamp、date 之一的，照第 1 条换成序号后取回副本；否则按原字节取回。[N01]
4. 核对副本：在 241 上用对照表把副本里的序号换回名字，解析后的 JSON 必须与原件解析后完全相等；再扫一次副本，五类计数都要为 0。任一不符就停。[N01]
5. 副本取回到同一目录，文件名加 `.indexed`；交回每个副本的摘要、替换个数、换回后与原件相等的核对结果。[N01]

## 3 交回与停下

- 交回取回文件的本机摘要清单、上面各项计数与核对结果，不写任何读数或解读。之后停下，解读由我来做。[N01]
- 不重跑程序，不读 H5，不碰访问记录，不改私有根里的任何字节。不懂的地方停下问，不猜。[N01]

```access
READ   | 241 | /home/thsxw/cl999_ho7b_decision/label_join_7b_release_20261209_coverage_r2/private_once
WRITE  | 241 | /home/thsxw/cl999_ho7b_decision/summaries_indexed
WRITE  | pc  | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
```

```claims
C01 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\STOP_CL999H_SCAN_HITS.md | ebacdfa7c3cb9dd4b588f7134d94dc343f8eb82587ceb69da2f17d94e4f5c13a
C02 | ruling | T5\cl999_heldout_protected_build_prep\COORD_RELAY_2026-12-11_1341.txt | 4 | contains "抬头里“科研（6）已同意”改为“负责人 12-11 12:09 定”"
C03 | ruling | T5\cl999_heldout_protected_build_prep\COORD_RELAY_2026-12-11_1341.txt | 3 | contains "在 241 上把名字换成序号后另存一份取回，原件不动"
C05 | output | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\DIGESTS_SCAN_CL999H_241.tsv | regex MATCH.*ZERO | exactly 22
C06 | sha | T5\cl999_heldout_protected_build_prep\exec_glue\cl999h\DIGESTS_SCAN_CL999H_241.tsv | aa262607c76b188fe64f2da10acb6530d74bfb42e049e5193945eb94580a612b
C07 | line | T5\cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\code\join_registered.py | 169 | contains "r['top5_days'] = st.top_days(values, names)"
N01 | nocode | answers to the CL999H stop: fetch of clean files, indexed copies of the three files with vehicle-day names
```
