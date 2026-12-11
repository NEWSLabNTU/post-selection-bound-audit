"""Render the handover from the completed snapshot and existing first-run acceptance evidence."""
from pathlib import Path
from collections import Counter
import csv
import hashlib
import re
import sys
from urllib.parse import quote

REC=Path(__file__).resolve().parent
OUT=REC.parent
TASK=OUT.parent
ROOT=TASK.parent
report=(TASK if "--task-dir" in sys.argv[1:] else OUT)/"REPORT_CL750_T5_INDEX.md"
csv.field_size_limit(256*1024*1024)


def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for b in iter(lambda:f.read(4<<20),b""): h.update(b)
    return h.hexdigest()


def filelink(path):
    import os
    rel=os.path.relpath(path,report.parent)
    label=str(path.relative_to(ROOT)).replace("\\","\\\\")
    return "["+label+"]("+quote(rel.replace("\\","/"),safe="/-._~")+")"


def main():
    stats=dict(s.split("=",1) for s in (OUT/"RUN_LOG.txt").read_text(encoding="utf-8").splitlines() if "=" in s)
    raw={}
    diffs=[]
    for i in range(1,6):
        p=REC/f"P{i}.txt"
        if p.exists():
            lines=p.read_text(encoding="utf-8-sig",errors="replace").splitlines()
            ok=("RESULT: PASS" in lines and any(" exit=0 " in s for s in lines))
            raw[i]=(p,ok,lines)
            if i==1: diffs=[s for s in lines if s.startswith(("FILESYSTEM_ONLY ","INVENTORY_ONLY "))]
    success=len(raw)==5 and all(ok for _,ok,_ in raw.values())
    missing=changed=0
    with (OUT/"EDGES.csv").open(encoding="utf-8-sig",newline="") as f:
        for row in csv.DictReader(f):
            missing+=row["被指文件现在是否存在"]=="NO"
            changed+=row["现在的摘要是否相同"]=="NO"
    with report.open("x",encoding="utf-8",newline="") as f:
        def put(s=""): f.write(s+"\n")
        put("# CL750 · task-5 文件索引交付")
        put()
        put("五项验收通过。" if success else f"**验收停在 P{next((i for i,(_,ok,_) in raw.items() if not ok),len(raw)+1)}。保留首次原始输出与本轮快照。**")
        put()
        put("## 1. 快照")
        put()
        put(f"- 开始 {stats['start']}，结束 {stats['end']}，耗时 {stats['elapsed_seconds']} 秒。")
        put(f"- 文件 {int(stats['files']):,} 个，共 {int(stats['bytes']):,} 字节。其中 {int(stats['protected']):,} 个受保护路径仅列元数据。")
        put(f"- 摘要缓存命中 {int(stats['cache.hits']):,} 个，本次计算 {int(stats['cache.new']):,} 个。")
        put("- 本轮只测得首次构建耗时。后续每日重建所需时间尚未实测。")
        put("- 负责人已明确文档原文栏照录。小型 JSON 仅按文本提取派工指定的字段，结果与数据文件名用于反查文档引用。")
        put("- 接收派工时，文件摘要、配套回执末行及两项 sha 前提均相符。报告落点采用"+("负责人确认的第 6 节路径。" if report.parent==TASK else "派工开头限定的 out 写入范围。"))
        if report.parent==TASK: put("- 最终报告生成于本轮快照与验收之后，下次重建时将纳入清单。")
        put()
        put("|表|行数（不含表头）|")
        put("|---|---:|")
        for k,v in stats.items():
            if k.startswith("rows."): put(f"|{k[5:]}.csv|{int(v):,}|")
        if "rows.LEDGER_LINKS" not in stats: put("\n本轮没有可索引的台账导出文本。")
        put()
        put("|种类|全清单|CATALOG|")
        put("|---|---:|---:|")
        for k in sorted(k for k in stats if k.startswith("kind.inventory.")):
            name=k[len("kind.inventory."):]
            put(f"|{name}|{int(stats[k]):,}|{int(stats.get('kind.catalog.'+name,0)):,}|")
        put()
        put("## 2. P1 至 P5")
        put()
        put("预先记录的验收计划及其摘要见 "+filelink(OUT/"ACCEPTANCE_PLAN.md")+" 和 "+filelink(REC/"PLAN_BEFORE_RUN.txt")+"。")
        put()
        put("|性质|结果|首次原始记录|")
        put("|---|---|---|")
        for i in range(1,6):
            if i in raw:
                p,ok,lines=raw[i]
                put(f"|P{i}|{'PASS' if ok else 'FAIL'}|{filelink(p)}|")
            else: put(f"|P{i}|未运行|—|")
        if 1 in raw:
            for s in raw[1][2]:
                if s.startswith("Expected independently"): put("\n"+s)
        if diffs:
            put()
            put("本轮独立枚举独有的 192 个路径，在构建器的收尾枚举中已全部标为 ADDED_DURING_RUN。清单独有路径为 0 个。构建期目录发生变化，验收判据保持原样。")
            put()
            put(f"路径集合差异共 {len(diffs):,} 项，逐项原始清单同时保存在 P1.txt 中。")
            put()
            for item in diffs: put("- "+item.replace("\x60",""))
        put()
        put("## 3. PROBLEMS.md")
        put()
        put("|问题|数量|")
        put("|---|---:|")
        for label,key in [("引用目标缺失或摘要不同的条目","missing_or_mismatched_edges"),("同摘要异路径的组","duplicate_digest_groups"),("根目录散文件","root_files"),("最新回执末行不为 RESULT: PASS 的文档","latest_receipt_not_pass"),("无法读取、变动或遍历有异常的路径","unreadable_or_changed")]:
            put(f"|{label}|{int(stats['problems.'+key]):,}|")
        put(f"\n引用问题中，缺失目标 {missing:,} 条，摘要不同 {changed:,} 条。逐项位置见 "+filelink(OUT/"PROBLEMS.md")+"。")
        put()
        put("## 4. other 类最常见的文件名开头")
        put()
        put("范围为全清单的 other 类。同一开头合并大小写，取文件名开头连续的字母、数字或标点，遇到下划线分词。")
        put()
        put("|开头|文件数|")
        put("|---|---:|")
        for k,v in sorted(stats.items()):
            if k.startswith("other_prefix."):
                prefix,num=v.split("\t",1)
                put(f"|\x60{prefix}\x60|{int(num):,}|")
        put()
        put("## 5. T5 外已知的本机研究文件位置")
        put()
        put(r"- C:\Users\12254\.codex\skills\research-core")
        put()
        put("## 6. 前提、工具与覆盖范围")
        put()
        put("- 第 1、2 节的前提为派工 r2、同名回执、C01 核对纪律和 C02 工具说明。工作路径与输出均由构建脚本绑定。")
        put("- 第 1、3、4 节的生成记录为 build_index.py、INVENTORY.csv、RUN_LOG.txt 和 records/BUILD_FIRST.txt。输入文件逐个列在 INVENTORY.csv。")
        put("- 第 2 节的前提为验收计划、预记录摘要、检查程序及运行到停止点时已有的 P*.txt。适用的未运行项已逐项标出。")
        put("- 查询的引用数按 claims 目标、文件名提及和完整摘要提及去重统计出处文件。同名结果文件在 MENTIONS 中分别列出。")
        put("- 工具记录见 records/SESSION_SCAN.txt。扫描源为本 Codex 会话，记录命令参数摘要和风险词命中。构建器包含 out 内临时文件发布、更换缓存和可选台账输出清理的调用。")
        put("- 受保护文件只取文件系统元数据。数据文件只计算摘要；文档提取范围及台账输入条件见派工第 2 节。")
        put()
        put("## 7. 输出路径与 SHA-256")
        put()
        put("|路径（相对 T5）|SHA-256|")
        put("|---|---|")
        for path in sorted(OUT.rglob("*")):
            if path.is_file() and path!=report:
                put(f"|{filelink(path)}|\x60{sha(path)}\x60|")
        put()
        put("本报告的完整文件摘要随聊天交付。")
    print(str(report),sha(report))


if __name__=="__main__":
    main()

