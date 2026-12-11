# INIT_DIAG_CROSSHOST：初始权重跨机诊断（CL123 W5）

只写事实；推断标【推断】。种子 20261006，rev11 入口的建模顺序（`diag_init.py` / `diag_init_v2.py`，见 CL117 D06 与本任务 D05）。
来源：139 sandbox_log #20（`evidence\139_diag\diag_stdout.txt`）；241 CL117 sandbox_log #21（只读引用）与本任务 #8–#13；243 本任务 #4–#7 与 #20 中 `param_sha_of_file.py` 的输出。

## 1. 整文件 SHA、参数字节 SHA、实际 cpu_capability

| 主机 | 变体 | initial_model_state.pt SHA256 | 参数字节 SHA256 | cpu_capability | ATEN_CPU_CAPABILITY | MKL_CBWR | 参数组 |
|---|---|---|---|---|---|---|---|
| 243 | T8 运行保存的文件（D03） | `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd` | `0358c2e7c4487cde8beda4a0c3733056d0e674eeaaaa235158f90261e897ea81` | 未测（243 只读；lscpu：AMD Ryzen 9 9950X，有 avx512f） | — | — | G1 |
| 241 | entry | `d19ee90cd4de500fc16ad08262dec6e4f3cf94f8b90a3686c917b01b3c869edb` | `82d5f5db833ee3c7337ff5422f2b74d9699e7945f293fb7c64c7f9b6e339403d` | AVX2 | （未设） | （CL117 未记录） | G2 |
| 241 | nocuda | `d19ee90cd4de500fc16ad08262dec6e4f3cf94f8b90a3686c917b01b3c869edb` | `82d5f5db833ee3c7337ff5422f2b74d9699e7945f293fb7c64c7f9b6e339403d` | AVX2 | （未设） | （CL117 未记录） | G2 |
| 241 | nocuda_avx2 | `d19ee90cd4de500fc16ad08262dec6e4f3cf94f8b90a3686c917b01b3c869edb` | `82d5f5db833ee3c7337ff5422f2b74d9699e7945f293fb7c64c7f9b6e339403d` | AVX2 | avx2 | （CL117 未记录） | G2 |
| 241 | nocuda_default | `8ee995c76cac361767dd3bc688ec17cee65d42e292f9cfe4849772950e3c150e` | `020ee22c47e9f54f0d6b1677246d36a25b0939fee631bcf4611ec4c328a516ec` | DEFAULT | default | （CL117 未记录） | G4 |
| 139 | entry | `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd` | `0358c2e7c4487cde8beda4a0c3733056d0e674eeaaaa235158f90261e897ea81` | AVX512 | （未设） | （未设） | G1 |
| 139 | nocuda | `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd` | `0358c2e7c4487cde8beda4a0c3733056d0e674eeaaaa235158f90261e897ea81` | AVX512 | （未设） | （未设） | G1 |
| 139 | nocuda_avx512 | `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd` | `0358c2e7c4487cde8beda4a0c3733056d0e674eeaaaa235158f90261e897ea81` | AVX512 | avx512 | （未设） | G1 |
| 139 | nocuda_avx2 | `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd` | `0358c2e7c4487cde8beda4a0c3733056d0e674eeaaaa235158f90261e897ea81` | AVX2 | avx2 | （未设） | G1 |
| 139 | nocuda_default | `a0752038d27352214fe89e609cb3febfb962695e4775b8597b511aaeda83adfd` | `27dd05857c331ea534836f88f2d85a12408250f5af94bb3a2dca9b7b068b5252` | DEFAULT | default | （未设） | G3 |
| 139 | nocuda_mklcompat | `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd` | `0358c2e7c4487cde8beda4a0c3733056d0e674eeaaaa235158f90261e897ea81` | AVX512 | （未设） | COMPATIBLE | G1 |
| 139 | nocuda_avx2_mklcompat | `85e6b420c82a4ae1c88ed40e253510cc56c7be36882ddf0af252d1bd226211cd` | `0358c2e7c4487cde8beda4a0c3733056d0e674eeaaaa235158f90261e897ea81` | AVX2 | avx2 | COMPATIBLE | G1 |

"参数组"：每个参数逐一 SHA256 完全相同的为同一组。139 上 `num_threads` = 16，241 上 = 24（DIAG 行）。torch 版本：两机均为 2.11.0+cu128。

另：139 上种子 20261007（S4/S5 用的 payload，rev11 建模顺序，不设 CPU 变量）`entry` 与 `nocuda` 均得 `af7e8bbc939845a55617b827c78aac32679c3fd43fdcff909f12940ae0010e28`（参数字节 `823994f54e5236f82577b0099796894713b3a99bb12dd23986fe063666a2129a`），与种子 20261006 的 `85e6b420…` 不同。

## 2. 参数组两两比较（按参数名列出不同的参数）

- G1：243 file (T8)、139 entry、139 nocuda、139 nocuda_avx512、139 nocuda_avx2、139 nocuda_mklcompat、139 nocuda_avx2_mklcompat
- G2：241 entry、241 nocuda、241 nocuda_avx2
- G3：139 nocuda_default
- G4：241 nocuda_default

### G1 对 G2：1 / 123 个参数不同

`pos_encoder.pe`

### G1 对 G3：58 / 123 个参数不同

`P`, `Q`, `agents_dynamic_encoder.0.weight`, `map_attn_layers.in_proj_weight`, `map_attn_layers.out_proj.weight`, `map_encoder.map_feats.0.weight`, `map_encoder.map_feats.3.weight`, `map_encoder.road_pts_attn_layer.in_proj_weight`, `map_encoder.road_pts_attn_layer.out_proj.weight`, `map_encoder.road_pts_lin.0.weight`, `mode_map_attn.in_proj_weight`, `mode_map_attn.out_proj.weight`, `output_model.observation_model.0.weight`, `output_model.observation_model.2.weight`, `output_model.observation_model.4.weight`, `prob_decoder.in_proj_weight`, `prob_decoder.out_proj.weight`, `prob_predictor.weight`, `social_attn_layers.0.layers.0.linear1.bias`, `social_attn_layers.0.layers.0.linear1.weight`, `social_attn_layers.0.layers.0.linear2.bias`, `social_attn_layers.0.layers.0.linear2.weight`, `social_attn_layers.0.layers.0.self_attn.in_proj_weight`, `social_attn_layers.0.layers.0.self_attn.out_proj.weight`, `social_attn_layers.1.layers.0.linear1.bias`, `social_attn_layers.1.layers.0.linear1.weight`, `social_attn_layers.1.layers.0.linear2.bias`, `social_attn_layers.1.layers.0.linear2.weight`, `social_attn_layers.1.layers.0.self_attn.in_proj_weight`, `social_attn_layers.1.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.0.layers.0.linear1.bias`, `temporal_attn_layers.0.layers.0.linear1.weight`, `temporal_attn_layers.0.layers.0.linear2.bias`, `temporal_attn_layers.0.layers.0.linear2.weight`, `temporal_attn_layers.0.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.0.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.1.layers.0.linear1.bias`, `temporal_attn_layers.1.layers.0.linear1.weight`, `temporal_attn_layers.1.layers.0.linear2.bias`, `temporal_attn_layers.1.layers.0.linear2.weight`, `temporal_attn_layers.1.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.1.layers.0.self_attn.out_proj.weight`, `tx_decoder.0.linear1.bias`, `tx_decoder.0.linear1.weight`, `tx_decoder.0.linear2.bias`, `tx_decoder.0.linear2.weight`, `tx_decoder.0.multihead_attn.in_proj_weight`, `tx_decoder.0.multihead_attn.out_proj.weight`, `tx_decoder.0.self_attn.in_proj_weight`, `tx_decoder.0.self_attn.out_proj.weight`, `tx_decoder.1.linear1.bias`, `tx_decoder.1.linear1.weight`, `tx_decoder.1.linear2.bias`, `tx_decoder.1.linear2.weight`, `tx_decoder.1.multihead_attn.in_proj_weight`, `tx_decoder.1.multihead_attn.out_proj.weight`, `tx_decoder.1.self_attn.in_proj_weight`, `tx_decoder.1.self_attn.out_proj.weight`

### G1 对 G4：59 / 123 个参数不同

`P`, `Q`, `agents_dynamic_encoder.0.weight`, `map_attn_layers.in_proj_weight`, `map_attn_layers.out_proj.weight`, `map_encoder.map_feats.0.weight`, `map_encoder.map_feats.3.weight`, `map_encoder.road_pts_attn_layer.in_proj_weight`, `map_encoder.road_pts_attn_layer.out_proj.weight`, `map_encoder.road_pts_lin.0.weight`, `mode_map_attn.in_proj_weight`, `mode_map_attn.out_proj.weight`, `output_model.observation_model.0.weight`, `output_model.observation_model.2.weight`, `output_model.observation_model.4.weight`, `pos_encoder.pe`, `prob_decoder.in_proj_weight`, `prob_decoder.out_proj.weight`, `prob_predictor.weight`, `social_attn_layers.0.layers.0.linear1.bias`, `social_attn_layers.0.layers.0.linear1.weight`, `social_attn_layers.0.layers.0.linear2.bias`, `social_attn_layers.0.layers.0.linear2.weight`, `social_attn_layers.0.layers.0.self_attn.in_proj_weight`, `social_attn_layers.0.layers.0.self_attn.out_proj.weight`, `social_attn_layers.1.layers.0.linear1.bias`, `social_attn_layers.1.layers.0.linear1.weight`, `social_attn_layers.1.layers.0.linear2.bias`, `social_attn_layers.1.layers.0.linear2.weight`, `social_attn_layers.1.layers.0.self_attn.in_proj_weight`, `social_attn_layers.1.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.0.layers.0.linear1.bias`, `temporal_attn_layers.0.layers.0.linear1.weight`, `temporal_attn_layers.0.layers.0.linear2.bias`, `temporal_attn_layers.0.layers.0.linear2.weight`, `temporal_attn_layers.0.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.0.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.1.layers.0.linear1.bias`, `temporal_attn_layers.1.layers.0.linear1.weight`, `temporal_attn_layers.1.layers.0.linear2.bias`, `temporal_attn_layers.1.layers.0.linear2.weight`, `temporal_attn_layers.1.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.1.layers.0.self_attn.out_proj.weight`, `tx_decoder.0.linear1.bias`, `tx_decoder.0.linear1.weight`, `tx_decoder.0.linear2.bias`, `tx_decoder.0.linear2.weight`, `tx_decoder.0.multihead_attn.in_proj_weight`, `tx_decoder.0.multihead_attn.out_proj.weight`, `tx_decoder.0.self_attn.in_proj_weight`, `tx_decoder.0.self_attn.out_proj.weight`, `tx_decoder.1.linear1.bias`, `tx_decoder.1.linear1.weight`, `tx_decoder.1.linear2.bias`, `tx_decoder.1.linear2.weight`, `tx_decoder.1.multihead_attn.in_proj_weight`, `tx_decoder.1.multihead_attn.out_proj.weight`, `tx_decoder.1.self_attn.in_proj_weight`, `tx_decoder.1.self_attn.out_proj.weight`

### G2 对 G3：59 / 123 个参数不同

`P`, `Q`, `agents_dynamic_encoder.0.weight`, `map_attn_layers.in_proj_weight`, `map_attn_layers.out_proj.weight`, `map_encoder.map_feats.0.weight`, `map_encoder.map_feats.3.weight`, `map_encoder.road_pts_attn_layer.in_proj_weight`, `map_encoder.road_pts_attn_layer.out_proj.weight`, `map_encoder.road_pts_lin.0.weight`, `mode_map_attn.in_proj_weight`, `mode_map_attn.out_proj.weight`, `output_model.observation_model.0.weight`, `output_model.observation_model.2.weight`, `output_model.observation_model.4.weight`, `pos_encoder.pe`, `prob_decoder.in_proj_weight`, `prob_decoder.out_proj.weight`, `prob_predictor.weight`, `social_attn_layers.0.layers.0.linear1.bias`, `social_attn_layers.0.layers.0.linear1.weight`, `social_attn_layers.0.layers.0.linear2.bias`, `social_attn_layers.0.layers.0.linear2.weight`, `social_attn_layers.0.layers.0.self_attn.in_proj_weight`, `social_attn_layers.0.layers.0.self_attn.out_proj.weight`, `social_attn_layers.1.layers.0.linear1.bias`, `social_attn_layers.1.layers.0.linear1.weight`, `social_attn_layers.1.layers.0.linear2.bias`, `social_attn_layers.1.layers.0.linear2.weight`, `social_attn_layers.1.layers.0.self_attn.in_proj_weight`, `social_attn_layers.1.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.0.layers.0.linear1.bias`, `temporal_attn_layers.0.layers.0.linear1.weight`, `temporal_attn_layers.0.layers.0.linear2.bias`, `temporal_attn_layers.0.layers.0.linear2.weight`, `temporal_attn_layers.0.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.0.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.1.layers.0.linear1.bias`, `temporal_attn_layers.1.layers.0.linear1.weight`, `temporal_attn_layers.1.layers.0.linear2.bias`, `temporal_attn_layers.1.layers.0.linear2.weight`, `temporal_attn_layers.1.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.1.layers.0.self_attn.out_proj.weight`, `tx_decoder.0.linear1.bias`, `tx_decoder.0.linear1.weight`, `tx_decoder.0.linear2.bias`, `tx_decoder.0.linear2.weight`, `tx_decoder.0.multihead_attn.in_proj_weight`, `tx_decoder.0.multihead_attn.out_proj.weight`, `tx_decoder.0.self_attn.in_proj_weight`, `tx_decoder.0.self_attn.out_proj.weight`, `tx_decoder.1.linear1.bias`, `tx_decoder.1.linear1.weight`, `tx_decoder.1.linear2.bias`, `tx_decoder.1.linear2.weight`, `tx_decoder.1.multihead_attn.in_proj_weight`, `tx_decoder.1.multihead_attn.out_proj.weight`, `tx_decoder.1.self_attn.in_proj_weight`, `tx_decoder.1.self_attn.out_proj.weight`

### G2 对 G4：58 / 123 个参数不同

`P`, `Q`, `agents_dynamic_encoder.0.weight`, `map_attn_layers.in_proj_weight`, `map_attn_layers.out_proj.weight`, `map_encoder.map_feats.0.weight`, `map_encoder.map_feats.3.weight`, `map_encoder.road_pts_attn_layer.in_proj_weight`, `map_encoder.road_pts_attn_layer.out_proj.weight`, `map_encoder.road_pts_lin.0.weight`, `mode_map_attn.in_proj_weight`, `mode_map_attn.out_proj.weight`, `output_model.observation_model.0.weight`, `output_model.observation_model.2.weight`, `output_model.observation_model.4.weight`, `prob_decoder.in_proj_weight`, `prob_decoder.out_proj.weight`, `prob_predictor.weight`, `social_attn_layers.0.layers.0.linear1.bias`, `social_attn_layers.0.layers.0.linear1.weight`, `social_attn_layers.0.layers.0.linear2.bias`, `social_attn_layers.0.layers.0.linear2.weight`, `social_attn_layers.0.layers.0.self_attn.in_proj_weight`, `social_attn_layers.0.layers.0.self_attn.out_proj.weight`, `social_attn_layers.1.layers.0.linear1.bias`, `social_attn_layers.1.layers.0.linear1.weight`, `social_attn_layers.1.layers.0.linear2.bias`, `social_attn_layers.1.layers.0.linear2.weight`, `social_attn_layers.1.layers.0.self_attn.in_proj_weight`, `social_attn_layers.1.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.0.layers.0.linear1.bias`, `temporal_attn_layers.0.layers.0.linear1.weight`, `temporal_attn_layers.0.layers.0.linear2.bias`, `temporal_attn_layers.0.layers.0.linear2.weight`, `temporal_attn_layers.0.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.0.layers.0.self_attn.out_proj.weight`, `temporal_attn_layers.1.layers.0.linear1.bias`, `temporal_attn_layers.1.layers.0.linear1.weight`, `temporal_attn_layers.1.layers.0.linear2.bias`, `temporal_attn_layers.1.layers.0.linear2.weight`, `temporal_attn_layers.1.layers.0.self_attn.in_proj_weight`, `temporal_attn_layers.1.layers.0.self_attn.out_proj.weight`, `tx_decoder.0.linear1.bias`, `tx_decoder.0.linear1.weight`, `tx_decoder.0.linear2.bias`, `tx_decoder.0.linear2.weight`, `tx_decoder.0.multihead_attn.in_proj_weight`, `tx_decoder.0.multihead_attn.out_proj.weight`, `tx_decoder.0.self_attn.in_proj_weight`, `tx_decoder.0.self_attn.out_proj.weight`, `tx_decoder.1.linear1.bias`, `tx_decoder.1.linear1.weight`, `tx_decoder.1.linear2.bias`, `tx_decoder.1.linear2.weight`, `tx_decoder.1.multihead_attn.in_proj_weight`, `tx_decoder.1.multihead_attn.out_proj.weight`, `tx_decoder.1.self_attn.in_proj_weight`, `tx_decoder.1.self_attn.out_proj.weight`

### G3 对 G4：1 / 123 个参数不同

`pos_encoder.pe`

## 3. 元素级差异（本地 torch 2.8.0+cpu 只读加载三个文件：243 `85e6b420…`、241 `d19ee90c…`、139 default `a0752038…`；`evidence\tensor_diff.json`）

| 比较 | 不同的张量数 | 说明 |
|---|---|---|
| 241_avx2 vs 139_default | 59 | 全部张量中最大绝对差 1.43e-06；pos_encoder.pe：147/2688 个元素不同，最大绝对差 1.43e-06，最多 128 ULP |
| 243 vs 139_default | 58 | 全部张量中最大绝对差 2.35e-07； |
| 243 vs 241_avx2 | 1 | 全部张量中最大绝对差 1.43e-06；pos_encoder.pe：147/2688 个元素不同，最大绝对差 1.43e-06，最多 128 ULP |

## 4. 139 上哪种设置得到 243 的 85e6b420…、哪种得到 241 的 d19ee90c…

- 得到 243 的 `85e6b420…`：139 的 `entry`、`nocuda`、`nocuda_avx512`、`nocuda_avx2`、`nocuda_mklcompat`、`nocuda_avx2_mklcompat` 六种（参数字节均为 `0358c2e7…`，与 243 文件在 139 上 `torch.load` 后算出的相同）。
- 得到 241 的 `d19ee90c…`：**没有**。139 的 `nocuda_default` 得 `a0752038…`，也不等于 241 的 `nocuda_default`（`8ee995c7…`）。

## 5. 只写事实的归纳与【推断】

- 事实：243/139 与 241 在 `ATEN_CPU_CAPABILITY` 相同（都为 avx2）时初始权重仍不同，且只差 `pos_encoder.pe` 一个张量；`default` 分派在两台机器上都改变同一组 58 个张量，两台的 default 结果之间也只差 `pos_encoder.pe`。
- 事实：`MKL_CBWR=COMPATIBLE` 在 139 上不改变任何参数。
- 【推断】58 个随 `default` 改变的张量是随机初始化的权重（Linear/attention 的 weight、部分 bias、P、Q），差异来自 ATen 向量化随机数/初始化内核在 DEFAULT 与 AVX2/AVX512 路径上的不同实现；AVX2 与 AVX512 在这些内核上结果相同。
- 【推断】`pos_encoder.pe` 是由 sin/cos/exp 计算出的固定位置编码缓冲区（不是随机数），241 与 243/139 的差异不随 ATen 分派变化，可能来自主机相关的数学库路径（例如 Intel 与 AMD CPU 上不同的 MKL/VML 或 libm 实现、或线程数 24 对 16）；本任务未做进一步区分。
- 【推断】由此，"在 241 上复现 243 的初始权重"不能靠 `ATEN_CPU_CAPABILITY`/`MKL_CBWR` 达到；而 139 与 243（同型号 CPU、同环境拷贝）不设任何变量即得到相同的初始权重。
