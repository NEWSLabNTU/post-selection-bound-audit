# Dispatch CL625-F: Fable 5.2 rebuttal round via the Anthropic API (executor: Claude Code)

Written 2026-11-23 21:05 (UTC+08:00) by the reviewer.
Recipient: the session that delivered `D:\Codex\2026-10-23\task-5\cl623_external_view_skills\response_fable52\META.json` (or a fresh Claude Code session).
Sending condition: sending this dispatch approves exactly one API call as described. Nothing is deleted.
Subagents are allowed but not needed; rule 13 binds them.
Purpose: no paper sentence directly; tests the countermeasures of the planned change to the reviewer's gatekeeping skills.

## 1 Basis (verify by your saved check script; stop on mismatch)

- Rebuttal: `D:\Codex\2026-10-23\task-5\cl625_skills_rebuttal\REBUTTAL_CL625_FOR_FABLE.md`, SHA-256 `a35489546d61e85ea0a37a6eb06bcc8223b31956c41849f460873337267adb6c`
- Earlier packet: `D:\Codex\2026-10-23\task-5\cl623_external_view_skills\PACKET_SKILLS_CL623.md`, SHA-256 `f036a654a23cf38c6d8924d5e9d33bfe874528fc6d72690f8fe8eb27acdfa6f7`
- Earlier raw answer: `D:\Codex\2026-10-23\task-5\cl623_external_view_skills\response_fable52\raw_response.json`, SHA-256 `70352c654d14fb022b89f294a6488e2758ea48c2c20e8bf117cb054c00de4c83`
- Earlier answer text: `D:\Codex\2026-10-23\task-5\cl623_external_view_skills\response_fable52\RESPONSE_CL623.md`, SHA-256 `8748775d429df157917da928407a76797357e88b10963ab3ab7c28dc852945bd`
- A sealed reviewer prediction exists elsewhere with SHA-256 `2069b4628d575e6573fac5dee70da769ef3d52ffee1260e309289337410aeac7`; its path is not given; do not search for it.

## 2 What to do

1. Verify the four digests above with a saved script. Stop if any differs.
2. Build the conversation of three messages:
   - user: exactly the CL623 user message (the same first line as `records\call_cl623.py` used, a blank line, then the CL623 packet). Its SHA-256 must equal `0810b516b35efa91a65c0d7cc2ecf4dedd2bccc96e5d8eb5ce3b7bc0ed43825d`; stop if not.
   - assistant: the `content` array of the earlier raw answer, unchanged (thinking block with its signature, then the text block).
   - user: the line `Here is the reviewer's reply to your answer. Answer its section 3 (Q1 to Q5) in the format and length it sets, and commit to one view per question.`, a blank line, then the rebuttal file text unchanged.
3. One Messages API call: model `claude-fable-5-2`; no system prompt; no tools; default temperature; `max_tokens` 64000; streaming. Use the API key already configured; never print or store it.
4. Fallback, decided now: if the API rejects the request because of the assistant turn's thinking block (a 400 error naming thinking or signature), rebuild the assistant turn as one text block equal to `RESPONSE_CL623.md` and call once more; record this in META as `assistant_turn: text_only`. Any other error before output: retry once. `stop_reason: max_tokens`: save with suffix `_attempt1`, stop and report.
5. Save to the new folder `D:\Codex\2026-10-23\task-5\cl625_skills_rebuttal\response_fable52`: `RESPONSE_CL625.md` (text blocks only), `raw_response.json`, `META.json` (same fields as CL623's META, plus `assistant_turn` = `raw_blocks` or `text_only`, and the SHA-256 of each of the three messages).
6. Report the SHA-256 of the three files, stop_reason, token counts. Stop.

## 3 Scope and failure modes

- Read only the files named in section 1 and `records\call_cl623.py` (for the first line). Do not open the sealed file, other folders, or any server. Do not edit the rebuttal or the answers.
- Run the rule-12 scan with a saved script over this session's tool calls since your CL623 report, and attach its output; if you cannot obtain the calls by script, say so and list them by hand, as last time.
- When unsure, stop and ask.

## 4 Check discipline v3 (rules 1-13 apply)

Source `D:\Codex\2026-10-23\task-5\cl527_check_discipline_v3\DISPATCH_CHECK_DISCIPLINE_v3.md`, SHA-256 `e91b0c2fe8310d71ba4dba06d81bbedb8a5237a39a44f7ee4e8a3f09ddfad9d9`. Application notes:
- `D:\Codex\2026-10-23\task-5\cl530_rule13_application\NOTE_RULE13_APPLICATION.md` `7085ab3bfeaf5b80931a85095e733c0d12e080c6772672611c88910a9cf2f83d`
- `D:\Codex\2026-10-23\task-5\cl534_server_first_and_three_rulings\NOTE_02_r2_SELF_RESOLVED_AND_WHERE_TO_RUN.md` `60a5cb6e65fa358902889cb0ec8019656a3e90bde565a94dc0e6de9b8329a185`
- `D:\Codex\2026-10-23\task-5\cl536_rulings_0025\NOTE_02_r2_SUPPLEMENT_01.md` `d048f2c0da4b1babec74b460c0bc6982bee3a3afdbaddb6a365584d6fb7346e1`

**核对纪律（必须遵守）**

核对的价值在于发现问题，不在于让流程继续。下面任何一条做不到，就停下来，把情况写进报告问审查方，不要自己想办法绕过去。

1. **报不一致就停。** 任何核对、断言或比较报了不一致、失败或异常时：
   - 保存第一次的原始输出，列出不一致的具体项，停下报告；
   - 不得修改核对脚本、阈值、容差或输入数据去迁就结果；
   - 不得换一种比较方法重跑，直到通过为止。
2. **核对脚本先定后跑。** 运行前写好核对脚本，在报告里给出 SHA-256；跑完后 SHA 必须不变。确需修改时，另存新文件名，先写明为什么改、改后比较哪些项，再运行；新旧两次的输出都要保留。
3. **写出核对范围。** 每项核对写明实际比较了多少项、具体是哪些项、哪些项没比，以及原始输出文件的路径。不得用"逐项核对过""全部一致""没有发现别的问题"概括超出实际范围的事。
4. **只报告核实过的事。** "已启动""已通过""已完成""不存在"必须以当场查过的进程状态、退出码或输出文件为据，并写出依据。推断要写明是推断。
5. **不确定就停下问，不要猜。**
6. **已交付的文件不原地改。** 要改就另存新文件名，并写明取代关系和改动。
7. **读真值的步骤一次通过。** 读取前，全部比较代码先在已存结果上跑通；读取中失败就停，记录失败点，不修复、不重跑，由审查方裁定；参照值一律由脚本从原文件读取，不手抄。
8. **工具拒绝就停。** 任何工具、守卫或检查拒绝执行时（报错、`unsafe`、`refused`、权限不足、校验失败），先查清它为什么拒绝，写进报告。不得删除目标、换参数、缩小范围、换工具或换路径去绕过它。
9. **不删除、不覆盖。** `rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发里点名授权的路径做。失败后要重来，就用新的目录名，旧的原样留着。
10. **核对必须落成文件。** 核对和审计代码一律先存成脚本文件，再运行，输出写入 `records\` 下的文件。不得用内联代码（heredoc、`python -c`）做任何要写进报告的核对。
11. **一次性步骤只跑审过的脚本。** 读真值、封存、正幅预测、推送、删除，以及任何做了就不能原样重来的步骤，只能运行派发里点名、并且审查方已经审过 SHA 的脚本。执行时不即兴改命令、不补步骤。开跑前，这个脚本要先在替身数据或已存结果上完整跑通一次。中途出现任何意外，停下，不修复。
12. **每次交付附破坏性命令扫描。** 用脚本扫描自上次交付以来本会话的全部工具调用，列出所有 `rm`、`mv`、覆盖写、`kill`，以及对已交付文件和核对脚本的写入，原样附在报告里。没有就写"0 处"，并写明扫描范围。
13. **检索只在点名的范围内做。** 内容检索（`grep -r`、Grep、`find` 加内容匹配、任何递归读文件的工具）只对派发点名的文件和目录做；派发没有点名而你认为需要的，先停下问。不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做递归检索或遍历。交给子代理或工作流的提示里原样带上这一条。发现自己或代理越了范围：立即停下，列出每一次越界的命令、范围、输出里出现了什么，写进报告，由审查方裁定是否需要登记。
