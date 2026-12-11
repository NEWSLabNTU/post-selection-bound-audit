# REVIEW_CL219 — Codex 复审的复核

复核人：Claude（审查方），2026-11-15 21:3x +08:00。报告 REPORT_CL219.md（318ae025973079c2d568eb99122b2f716af6c6f62b875be7c8004ba708bde18a）。

## 结论：没有新的甲项；三个乙项的证据我在原文件上核实，全部成立，按 Codex 给的替换文字原样采纳。

- 乙-1（CL181 v3 的部署目录括注）：成立。第 8 次状态读取 FORMAL_JUDGEMENT.json 第 517 行的命令引用 `job_payload.json`（部署目录根层）与 `job/job.json`；第 1368–1405 行的 stderr 为 `code/task_CL107_formal_v3/job/stderr.txt` 与 `code/task_CL107_formal_v3/logs/formal-s20261006-v3.stderr`。v3 的"`job/` 下的 job payload"是审查方沿用 CL217 建议文字时没有核对到的。
- 乙-2（CL183 v4 的表 4）：成立。`wrap_cl176.py` 第 166 行把 `cl168-t4` 列为普通路径参数，第 169 行只对 store、windows、b7、cl168_t3 生成 `expect-*`；表 4 没有期望 SHA 接口。
- 乙-3（CL182 v4 的 B6 记录粒度）：成立，采纳"两次 run 各记一条"，与 CL182 §1"每一次真值读取都单独记一条"一致。
- Codex 指出包装器 `read_sha_list` 实际检查的是 `len(set(hits)) != 1`，不是出现次数；REVIEW_CL217 第 9 行与 CL182 v4 中"恰好出现一次"的说法比代码严格。CL183 v5 已要求调用前按出现次数核对，不依赖包装器。

## 新版（apply_cl219_edits_by_reviewer.py 逐条精确替换）

- CL181 v4：564e7c57d7d886c53505f73b2c88e2ceca4739ef43602a064c7c9d479e39d9a2
- CL182 v5：a17b9dead171c0bd361904a94c0a9678df30167f0be6a1e44b1be6838dd2856d
- CL183 v5：8f4a4e0fc77c17f4cab0c41f8ef598e6c1489e2801de6c8e3f72074095054363
- 第 18 次推送复核：verify 克隆 HEAD = origin/main = e82267282b8bd6b15c8c6c347ab361927905e1cc（21:07:33，父 bdacd57e…），10 个新增文件，9/9 一致。已核。
