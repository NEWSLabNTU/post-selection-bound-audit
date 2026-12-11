"""Write the authorized mechanical revisions to fresh paths."""

from hashlib import sha256
from pathlib import Path


RECORDS = Path(__file__).resolve().parent
OUT = RECORDS.parent
ROOT = OUT.parent
SPEC = "cl430_womd_reader_spec/out/SPEC_WOMD_READER_v0_3.md"
AMEND = ("cl436_womd_reader_implementation/s12/stage/dev33/governing/projection_sign/"
         "SPEC_WOMD_READER_v0_3_AMENDMENT_01_r3_projection_sign.md")
REG = "cl428_womd_addendum04_freeze/WOMD_REGISTRATION_ADDENDUM_04_FROZEN.md"
T3 = "RULING_CL436_TABLE_CITATIONS_03.md"
T4 = "RULING_CL436_TABLE_SCOPE_04.md"
MAIN = "DESIGN_CL436_RESULTS_TABLES_r3.md"
INDEX = "FIELD_INDEX_CL436_r3.md"
ALLOW = "PUBLICATION_FIELD_ALLOWLIST_r3.md"
PLAN = "ACCEPTANCE_PLAN_r3.md"
CHECK = "check_design_r3.py"
SCAN = "scan_codex_session_04.py"


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, content):
    with path.open("x", encoding="utf-8", newline="\n") as output:
        output.write(content)


def replace(source, old, new):
    if source.count(old) != 1:
        raise ValueError(f"Expected one authored occurrence of {old[:100]!r}")
    return source.replace(old, new)


def digest(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


def claim(cid, name):
    return f"{cid} | sha | {name} | {digest(name)}"


def add_claims(doc, *claims):
    content, end = doc.rsplit("```", 1)
    return content + "\n".join(claims) + "\n```" + end


def update_claim(doc, cid, new):
    line = next(x for x in doc.splitlines() if x.startswith(cid + " | "))
    return replace(doc, line, new)


def compose_main():
    doc = read(OUT / "DESIGN_CL436_RESULTS_TABLES_r2.md")
    doc = replace(doc, "# CL436 WOMD 结果表设计草案 r2", "# CL436 WOMD 结果表设计草案 r3")
    doc = replace(doc, "本版取代 DESIGN_CL436_RESULTS_TABLES.md，供统筹复核。",
                  "本版取代 DESIGN_CL436_RESULTS_TABLES_r2.md，更新配套引用与阅读范围，供统筹独立复审。[C15]")
    doc = replace(doc, "[C14]`□`", "[C14] `□`")
    doc = replace(doc, "FIELD_INDEX_CL436_r2.md", INDEX)
    doc = replace(doc, "PUBLICATION_FIELD_ALLOWLIST_r2.md", ALLOW)
    doc = replace(doc, "records/ACCEPTANCE_PLAN_r2.md", "records/" + PLAN)
    doc = replace(doc, "records/SESSION_SCAN_r2.txt", "records/SESSION_SCAN_04.txt")
    doc = replace(doc, "此会话未开正式数据、留出结果或封存判断，未运行读取器或使用 SSH。[C01][C08]",
                  "历史检索偏离与未知接触范围见验收计划。本轮有限恢复用定点来源，未另行点开正式数据、"
                  "留出结果或封存判断，未运行读取器或使用 SSH。[C01][C08][C15]")
    return add_claims(doc, claim("C15", T4))


def compose_index():
    doc = read(OUT / "FIELD_INDEX_CL436_r2.md")
    doc = replace(doc, "# CL436 逐量字段索引 r2", "# CL436 逐量字段索引 r3")
    return replace(doc, "本版取代 FIELD_INDEX_CL436.md，与主表和发布字段白名单 r2 联用。",
                   f"本版取代 FIELD_INDEX_CL436_r2.md。逐量表沿用 r2，与 {MAIN} 和 {ALLOW} 联用。")


def compose_allow():
    doc = read(OUT / "PUBLICATION_FIELD_ALLOWLIST_r2.md")
    doc = replace(doc, "# CL436 发布字段白名单草案 r2", "# CL436 发布字段白名单草案 r3")
    doc = replace(doc, "本表补充主稿 r2 和逐量索引 r2。",
                  f"本版取代 PUBLICATION_FIELD_ALLOWLIST_r2.md，补充 {MAIN} 和 {INDEX}。[C12]")
    doc = replace(doc, "## 第 145 行", "## 登记量 145")
    doc = update_claim(doc, "C02", claim("C02", SPEC))
    doc = replace(doc, "/seed_main.py | 318 |", "/seed_main.py | 319 |")
    return add_claims(doc, claim("C12", T3))


def compose_plan():
    doc = read(RECORDS / "ACCEPTANCE_PLAN_r2.md")
    doc = replace(doc, "# CL436 本地修订验收与前提 r2", "# CL436 本地修订验收与前提 r3")
    doc = replace(doc, "本版取代同目录 ACCEPTANCE_PLAN.md。受检版本为 r2 主稿、r2 逐量索引与 r2 发布字段白名单。"
                  "K 为本目录 `check_design_r2.py`，S 为 `scan_codex_session.py`。",
                  f"本版取代同目录 ACCEPTANCE_PLAN_r2.md。受检版本为 r3 主稿、r3 逐量索引与 r3 发布字段白名单。"
                  f"K 为本目录 `{CHECK}`，S 为 `{SCAN}`。[C18][C19]")
    doc = replace(doc, "以下为 r2 新增或重核范围。", "以下为 r2 与本轮新增或重核范围。")
    doc = replace(doc, "核数量全集、列宽、唯一性、行 129 指向及 218/221 的文义和引用，v0.3、r3 和裁定 | 129 对 N1 | 129 改为 N1b",
                  "按 v0.3 逐量合同及 S1 r3 扩展核数量全集、列宽、不重复、方法键和句内引用。"
                  "列宽是文档检查，218/221 核全文。[C08][C13][C14][C18] | 登记量 129 接 N1。[C15] | "
                  "试把 129 的方法改为 N1b，违背其 N1 定义。[C15]")
    doc = replace(doc, "重测见证，Addendum 04 §7 | 已定义负上端即使伴有缺带仍可留见证 | 改唯一负上端为缺失",
                  "重测见证依 Addendum 04 与 v0.3，先满足第 1 步、清除完整性问题。[C16][C17] | "
                  "已定义负上端即使伴有缺带仍可留见证。[C16][C17] | "
                  "把唯一已定义负上端改为缺失，原有其他缺带保留，读法回到只报数值。[C16][C17]")
    doc = replace(doc, "扫描用本会话精确路径下的 JSONL，运行 S 输出 `SESSION_SCAN_r2.txt`。",
                  "扫描用本会话精确路径下的 JSONL，运行 S 输出 `SESSION_SCAN_04.txt`。"
                  "S 增加了第二次越界的命令定位，过滤为工具调用输入和审计元数据，不复述工具输出。[C06][C19]")
    doc = replace(doc, "正式候选的执行态、受保护输入及结果均未读取。",
                  "本轮未另行打开正式候选执行态、受保护输入及结果。历史检索的触及范围有未知。[C19]")
    doc = replace(doc, "没有新增应有却缺的本地治理输入。首版未解析的补充报告名见旧计划。",
                  "首版未解析的补充报告名见旧计划，相应依赖仍待核。")
    deviations = (
        "4. 第三次裁定的两份拒绝分别为 v0.3 摘要录入、seed 写出位置或局部引用标签问题。"
        "白名单和计划另存，规格摘要直接读取原文件计算，引用由定点文本绑定。"
        "r2 主稿及索引保留字节，r3 更新组合引用和盲态说明。不更改科学定义。[C18][C19][C20][C21]\n"
        "5. 两次偏离的工作目录均为项目根目录。第一次命令为 `rg --files --hidden -g '! .git' -g '*CL436*' "
        "-g '*C03*' -g '*research-core*' -g 'AGENTS.md'`，返回跨任务的匹配文件名。"
        "第二次命令为 `rg -n '^Each row identifies|quantity table contains|propriate diagnostic for|Count excluded scenes|129 ·'`，"
        "因漏路径而检索正文，可见为历史规格与检查文档片段，工具输出截断，触及范围未知。"
        "只保留原会话记录，未重放输出。独立语义复审由统筹承担。[C19]\n"
    )
    doc = replace(doc, "\n## 2 文档验收计划", "\n" + deviations + "\n## 2 文档验收计划")
    doc = replace(doc, "\n```claims\n",
                  "\n本轮新增前提为第三、第四次裁定及对应回执，v0.3 数量合同与重测分支，"
                  "S1 修订的继承声明，登记的重测见证段，以及 seed 写出调用，支撑 §1 第 1、4、5 项。"
                  "生成与工具证据为同目录 build_citations_04.py、固定来源脚本、K、S 及同一会话工具输入。"
                  "K 输入为本计划和三份 r3 草案的 PASS 回执、首版及 r2 保留件、"
                  "v0.3 与 S1 r3 数量合同、dev33 的 joint_main.py 和 items18.py。"
                  "K 比较首版与 r3 索引的逐行差异，以及 r2 到 r3 三份草案的变动行。"
                  "保留既定测试及预期和两个计数边界。原始验收输出为 DESIGN_CHECK_04.txt。"
                  "[C02][C03][C04][C05][C06][C13][C14][C16][C17][C18][C19][C22][C23]\n\n```claims\n")
    for cid, name in (
        ("C02", "cl436_results_table_design/" + MAIN),
        ("C03", "cl436_results_table_design/" + INDEX),
        ("C04", "cl436_results_table_design/" + ALLOW),
        ("C05", "cl436_results_table_design/records/" + CHECK),
        ("C06", "cl436_results_table_design/records/" + SCAN),
        ("C08", SPEC),
    ):
        doc = update_claim(doc, cid, claim(cid, name))
    return add_claims(
        doc,
        f'C13 | line | {SPEC} | 159 | contains "Each row identifies one statistic"',
        f'C14 | line | {AMEND} | 20 | contains "Rows 001–272 of v0.3 are unchanged"',
        f'C15 | line | {SPEC} | 290 | contains "129 · 9 · N1"',
        f'C16 | line | {REG} | 282 | contains "没有已知负上端而所需输入缺失时，只报数值"',
        f'C17 | line | {SPEC} | 121 | contains "With no witness, any missing required band gives numbers only"',
        claim("C18", T3),
        claim("C19", T4),
        claim("C20", "cl436_results_table_design/CLAIMS_PUBLICATION_FIELD_ALLOWLIST_r2.txt"),
        claim("C21", "cl436_results_table_design/records/CLAIMS_ACCEPTANCE_PLAN_r2.txt"),
        claim("C22", "cl436_results_table_design/records/find_citation_04.ps1"),
        claim("C23", "cl436_results_table_design/records/build_citations_04.py"),
    )


def main():
    write(OUT / MAIN, compose_main())
    write(OUT / INDEX, compose_index())
    write(OUT / ALLOW, compose_allow())
    write(RECORDS / PLAN, compose_plan())


if __name__ == "__main__":
    main()
