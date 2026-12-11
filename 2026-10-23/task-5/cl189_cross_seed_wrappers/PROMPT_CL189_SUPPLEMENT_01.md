# CL189 补充 01：停止报告 01 五项的处理

执行方：做 CL189 第 1 步的同一个 Claude Code 会话。审查方，2026-11-14。针对 `REPORT_CL189_STOP_01.md`（147d812d5a62e21c458638567646cfdfcd5c9aa68c40c40d2b89ebbdeecab61f）与 `WRAPPER_BINDING.md` 第 1 版（92487250c48acc7f0a33d0a4f511da0acae0059542478e2dc47f62732870c41a）。

审查方核对了你报告的事实：两份 `actions.csv` 的 SHA 确实不在 CL151、CL167 的 SHA 清单里；CL168 第 457–466 行失败时照样写出结果；CL176 的 `read_t3` 在第 330 行、由第 403 行的对账调用；种子 2 的 checkpoint 记录在 `REPORT_CL135.md` 第 9 行，种子 3 的全长 SHA 在 `REPORT_CL165.md` 第 11 行。原派发 §2 的"从 SHA 清单读取 actions.csv 的期望 SHA"与 §4 所指的报告是审查方写错，不是你的问题。

五项都按你建议的甲处理，补充如下：

1. **actions.csv 的期望 SHA**：取 CL169 两个包装记录 JSON（`results/t1/cl155_wrap.json`、`results/s3/cl155_A.wrap.json`）的 `seed_values.registered.actions`，先按 `SHA256SUMS_CL169.txt` 核对这两个 JSON 本身（b5241cf952b0fb4cdd1c5355781e407bb9423275b528335c7f3844dad196ef8b、cf476c172d224f827949688900eaf9a53b7655963fda4e971d03ec0ae9a99b88）。包装脚本的"期望 SHA 来源"做成可配置：种子 1 将来从 `SHA256SUMS_CL182.txt` 读取（CL182 已改为 v4，要求把留在 241 上的数据文件写进 SHA 清单）。
2. **失败时不写结果**：原脚本写到暂存目录，rc 为 0 才逐字节复制到正式输出目录并写 `WRAPPER_VALUES.json`；rc 非 0 时正式输出目录不写任何文件，暂存目录保留，不删。CL176 同样处理。暂存目录放在本任务的新目录下（241：`/home/thsxw/cl131/cl189_wrappers/` 内；本机：`T5\cl189_cross_seed_wrappers\` 内）。
3. **CL176 输出里的种子号文字**：输出不改。`WRAPPER_VALUES.json` 写明角色映射（`role 2`、`role 3` 各对应哪颗种子）。角色互换测试按映射比对。CL183 已改为 v3，要求报告种子 1 两对时注明映射。
4. **替换 `read_t3`**：接受。替换函数与原函数结构逐行相同，只把方向字典改成由两颗种子标识生成。另加两项要求：
   - 在 `WRAPPER_BINDING.md` 里给出原函数源码与替换函数源码的逐行差异，差异只能在方向字典这一处；
   - 等价性测试：种子标识取 (20261007, 20261008) 时，替换函数对 CL168 表 3 返回的字典与原 `read_t3` 完全相同。
   其余部分仍只替换取值，不替换别的函数。
5. **checkpoint**：种子 2 以 `REPORT_CL135.md` 为准（e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645，`/home/thsxw/cl131/formal_s20261007/ckpt/epoch=100-b32f9d9371c094e85.ckpt`，18,228,455 B）；种子 3 用派发给出的全长 SHA（2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381），路径以 `REPORT_CL165.md` 为准。复制后重算 SHA，不一致就停。

**你在第 6 节列出的 `M_MM`**：包装脚本同时替换模块级的 `M_MM` 与 `classify.__defaults__`，并断言替换后两处与 `RUN_CHECKS.json` 里的 `m_mm` 三者一致。种子 2、3 的测试用原值。

**访问记录**：第一条（补记审查方 17:4x 的查看）现在就可以追加；第二条在测试完成后追加。

其余照原派发（`PROMPT_CL189_cross_seed_wrappers.md`，96b2d49be3d2143cc230178d125e90905fb4debd33608f8c252b60f853025cb8）。冻结后把 `WRAPPER_BINDING.md` 更新为最终版，回复里给出 `REPORT_CL189.md` 与最终版 `WRAPPER_BINDING.md` 的完整 SHA-256。
