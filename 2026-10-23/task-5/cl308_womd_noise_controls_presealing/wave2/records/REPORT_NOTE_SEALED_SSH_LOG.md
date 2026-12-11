# 供 REPORT_CL308_WAVE2.md 原样收入的一句说明（已封存的 SSH 调用日志）

写于 2026-11-22 17:11:35（+08:00，脚本读时钟）。依据补充 04（`50f89cf20cbe1db6aaad972be319007148c0ef9dcc8a12d036ff719599557792`）第 2 项。

`wave1/records/ssh_calls.jsonl` 封存后追加了 16 行第二波调用（封存时 146 行，`26f9c3ee7273ce5dda12acc424a5fdc5d1bb8b086d2ab688dcbb7c973d6ffbed`；现为 162 行，`946498c73fafe2d92ebc98bbdd4d1762d63bc05e687a69234e0b7adc7feafda7`）；封存版本见 `wave2/records/ssh_calls_wave1_as_sealed.jsonl`。

核对范围：6 项，全部相同。封存摘要与 `SHA256SUMS_CL308_WAVE1_RESUME4.txt` 第 178 行相同；前缀按字节比较；追加的每一行只核了脚本归属与行数，没有核对各次调用的 SSH 日志内容。原始输出：`wave2/records/S04_LOG_NOTE_CHECK_OUTPUT.txt`。没有恢复或改动该日志。
