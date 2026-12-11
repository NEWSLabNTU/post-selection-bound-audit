# V0R02G 精确重试包本地准备报告 V2

## 结论

- 新时钟工程验收和真实 driver 校验：`PASS`。
- `v0r02g` 精确 bundle 本地严格校验：`PASS`，状态仍为 `STRICT_BUNDLE_VALIDATED_LOCAL_ONLY_NOT_AUTHORIZED`。
- fresh cross-family exact-bundle review：尚未调用；只完成本地 prepare-only。
- `scaleout_batch_v0r02g`：真实 policy 中不存在，未 init、未 open、未执行。
- 真实 policy SHA：`fce0612675a178a0846e5aa6e32fdb023c16572337e0873b2a8cd251a3ae6a80`；时钟条目 `RESULT_PASS_RECORDED/PASS`，全部开关 false，`execution_forbidden=true`。

## 时钟

- clock record SHA：`6318b7466361552f9e0533c354f2abc71bddf859e25ed5c4e2f0d89eede6dccf`
- offset / round trip：`-159 s / 0.8909999999996217 s`
- driver 公式：`-190 >= -300`，PASS。
- 时钟验收报告 SHA：`21f6d5835b7dff2ec23342b999b477d03a202be7e9a61758341e0e09a067f27f`

## 精确 bundle

- plan：`564319a79d4257d1a1ca50691b9832c1b5c7ae11409c5b4b948793fdaa2f7b50`
- request：`8712af994dd83bf435d81fb30fb05145b346b215cde36c000dce9069a05db6fb`
- init draft：`965c04a0c63dec2045dd7d4104e44cfcd14a898806ae7ef5aae795e332c4f165`
- retry sidecar：`c8187c14154c11fab53fe0baf278daba0d16c1b8325f806ddba21ed3083762be`
- validation result：`8056fc2c8d96beba653710163e0c0b96d8a22451af96d9b76b3633b33d436371`
- control script / manifest：`08c7e2cd5005311d2bb869f669a1587f9ba9a32086b151dc529dff30abb5101e` / `1e53bd757dc3633005daee6594b4f0de2a87ec11b6d65f861f56051998b9ef58`
- worker request：`d31488e4ae673a221557af77bce954e7d5afc9b71f704bbadf49e055b0c74fe7`
- cutoff / deadline / expiry / next mainline：`20:00 / 20:05 / 20:50 / 20:53`（UTC+08:00）

严格校验确认：父日志 `2021.07.23.00.10.00_veh-47` 的 ledger 状态为 `FAILED_PRESERVED`；最长本机证据路径 234 `<240`；control script 21,803 B `<1 MiB`；`CUDA_VISIBLE_DEVICES=` 恰好一次且值为空；rchar 上限 `37,999,635,661 B`。没有打开数值数组或连接服务器。

本地首次运行 validator 时，缩进格式的 validation spec 被 canonical JSON 门禁拒绝；改为同值 canonical 单行后，canonical batch spec 的缩进格式又被同一门禁拒绝。两次均未生成结果文件、未改 bundle、未连接服务器。只做字节格式修正后，正式 validator exit 0。

## 复审封套

- review request SHA：`42b5236dff9a85473c6cb8078e2f5818dfd9da238411ec5f0a3f9a6a344bf317`
- API spec SHA：`aa29fb1564cc7096439ae64ad1a54f45625e3250f4dcd292e3198ba3a52378d1`
- prepare-only input manifest SHA：`232d8fb530845a5c85b052db499edd7cd464b96247ee72858b84cbdebb7ee861`
- prompt UTF-8：88,227 B；source：80,634 B；21 个文件。
- 模型：`claude-opus-5-5`，fresh single-turn，max_tokens 16,000。
- 参照近期同类调用，预计费用 US$0.40–0.58；建议授权上限 US$0.60。
- 尚未调用 Anthropic、未读取 API key、费用为 US$0。

## 当前边界

`v0r02g-clock-hold` 按用户批准继续保持 ACTIVE。下一步须先获得一次明确的付费外发复审批准；只有 exact-bundle review PASS 后，才可由用户另行批准 init/control-upload/batch-extract。20:00 cutoff 不会因复审延迟而自动改变。
