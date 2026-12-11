"""Prepare the third handover using published metadata and first-run check records."""
import csv
import hashlib
import os
import re
from collections import Counter
from pathlib import Path
from urllib.parse import quote

REC=Path(__file__).resolve().parent
OUT=REC.parents[1]
TASK=OUT.parent
ROOT=TASK.parent
REPORT=TASK/"REPORT_CL750_T5_INDEX_r3.md"
MANIFEST=OUT/"OUTPUT_FILES_supp02.csv"


def sha(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda:f.read(8<<20),b""): h.update(block)
    return h.hexdigest()


def link(path,label=None):
    rel=os.path.relpath(path,TASK).replace("\\","/")
    return "["+(label or rel)+"]("+quote(rel,safe="/-._~")+")"


def main():
    if REPORT.exists() or MANIFEST.exists(): raise FileExistsError("Existing handover")
    stats=dict(s.split("=",1) for s in (REC/"RUN_LOG.txt").read_text(encoding="utf-8").splitlines() if "=" in s)
    tests={}
    for key in ("P1b","P2","P3","P4","P5"):
        p=REC/(key+".txt")
        if p.exists():
            lines=p.read_text(encoding="utf-8-sig").splitlines()
            tests[key]=("PASS" if "RESULT: PASS" in lines and any(" exit=0 " in s for s in lines) else "FAIL",lines)
    roots,judgements=Counter(),Counter()
    n_nowfill=0
    with (OUT/"INVENTORY.csv").open(encoding="utf-8-sig",newline="") as f:
        for row in csv.DictReader(f):
            if not row["顶层目录名"]: roots[row["层"]]+=1
            elif "judgement" in row["顶层目录名"].casefold(): judgements[row["顶层目录名"]]+=1
            n_nowfill+=row["扩展名"]==".nowfill"
    files=sorted(p for p in OUT.rglob("*") if p.is_file())
    large=sorted(((p,p.stat().st_size) for p in files if p.suffix.lower()==".md" and p.stat().st_size>(2<<20)),key=lambda item:-item[1])
    with MANIFEST.open("x",encoding="utf-8-sig",newline="") as f:
        w=csv.writer(f);w.writerow(("相对 T5 路径","字节数","SHA-256"))
        for p in files: w.writerow((str(p.relative_to(ROOT)),p.stat().st_size,sha(p)))
    ready=all(k in tests and tests[k][0]=="PASS" for k in ("P1b","P2","P3","P4","P5"))
    out=[]
    write=out.append
    write("# CL750 补充 02 交付报告\n")
    write("**P1b、P2、P3、P4、P5 全部通过。**" if ready else "**验收停止，首次原始结果见下表。**")
    write(f"\n本次快照从 {stats['start']} 至 {stats['end']}，耗时 {float(stats['elapsed_seconds']):,.3f} 秒，共 {int(stats['files']):,} 个文件、{int(stats['bytes']):,} 字节。摘要缓存命中 {int(stats['cache.hits']):,} 个文件，新算 {int(stats['cache.new']):,} 个。")
    write("\n## 分层与表规模\n")
    write("|层|文件数|字节数|\n|---|---:|---:|")
    for k in ("doc","bulk","mirror","protected"):
        write(f"|{k}|{int(stats['layer.files.'+k]):,}|{int(stats['layer.bytes.'+k]):,}|")
    write("\n|索引表|数据行（不含表头）|字节数|\n|---|---:|---:|")
    for k,v in stats.items():
        if k.startswith("rows."):
            p=OUT/(k[5:]+".csv")
            write(f"|{link(p,p.name)}|{int(v):,}|{p.stat().st_size:,}|")
    for p in [OUT/"DISPLACED_DOC_DIRS.csv",*sorted((OUT/"problems").glob("*.csv"))]:
        with p.open(encoding="utf-8-sig",newline="") as f:
            reader=csv.reader(f)
            next(reader)
            count=sum(1 for row in reader)
        write(f"|{link(p,str(p.relative_to(OUT)))}|{count:,}|{p.stat().st_size:,}|")
    if "rows.LEDGER_LINKS" not in stats: write("\n本轮没有可索引的台账导出文本。")
    write("\n## 五处调整\n")
    write(f"1. 新的顶层目录名保护条件实际覆盖 {len(judgements)} 个名称含 judgement 的目录，共 {sum(judgements.values()):,} 个文件。P5 用独立的顶层路径判断检查完整清单与五张表。")
    write(f"2. 根目录散件共 {sum(roots.values()):,} 个，其中 doc {roots['doc']:,} 个，protected {roots['protected']:,} 个。")
    write(f"3. CL 页首分别列出 other 与 .nowfill 数量，两类可重叠。可浏览的文件行省去这两类；完整的问题明细仍可从 CSV 查询。完整清单有 {n_nowfill:,} 个 .nowfill。按负责人澄清，文档目录继续收录原范围的文本。")
    write("4. CSV 的原文摘录字段在写出时移除 Unicode Cc、Cf 控制和格式字符，并将制表符转为空格。")
    write("5. 查询输出有“层”列，doc 优先，同一优先级内按路径排列。"+link(OUT/"find_t5.py","查询工具")+" · "+link(OUT/"README_HOW_TO_FIND.md","使用说明"))
    write("\n## 验收记录\n")
    write("|性质|结果|首次原始输出|\n|---|---|---|")
    for k in ("P1b","P2","P3","P4","P5"):
        write(f"|{k}|{tests[k][0] if k in tests else '未运行'}|{link(REC/(k+'.txt'),k+'.txt') if k in tests else '—'}|")
    if "P1b" in tests:
        pos=next((s for s in tests["P1b"][1] if s.startswith("rows=")),"")
        if pos: write("\nP1b 正例 \x60"+pos+"\x60。")
    if "P5" in tests:
        write("\n|P5 出处表|检查行数|顶层 judgement 出处命中数|\n|---|---:|---:|")
        for line in tests["P5"][1]:
            m=re.fullmatch(r"(\w+) rows checked= (\d+) judgement sources= (\d+)",line)
            if m: write(f"|{m[1]}|{int(m[2]):,}|{m[3]}|")
    write("\n本轮只扩充了 P5 的验收性质。P2 在打开样本文件前同步了顶层目录保护条件。"+link(OUT/"ACCEPTANCE_PLAN_supp02.md","验收计划")+" · "+link(REC/"PLAN_BEFORE_RUN.txt","运行前摘要"))
    write("\n## 超过 2 MiB 的 Markdown 页面\n")
    if large:
        write("|页面|字节数|\n|---|---:|")
        for p,n in large: write(f"|{link(p)}|{n:,}|")
    else: write("0 个。本轮最大的分组页为 "+link(max((*((OUT/"by_cl").glob("*.md")),*((OUT/"by_kind").glob("*.md"))),key=lambda p:p.stat().st_size))+"。")
    write("\n## 来源与输出清单\n")
    write("派工及回执已核对，C01、C02 的文件摘要相符。规模来自本次 RUN_LOG、INVENTORY 与发布文件。P1b 和 P2–P5 的范围及反例见各自原始输出。"+link(REC/"RUN_LOG.txt","运行日志")+" · "+link(REC/"SESSION_SCAN.txt","本会话工具记录"))
    write(f"\n{link(MANIFEST,'输出清单')}逐项记录 {len(files):,} 个文件的 T5 相对路径、字节数和 SHA-256，包括索引、分页、缓存和保留的验收记录。清单自身 {MANIFEST.stat().st_size:,} 字节，SHA-256 为 \x60{sha(MANIFEST)}\x60。本报告在快照和验收之后生成，其 SHA-256 随聊天交付。")
    with REPORT.open("x",encoding="utf-8",newline="\n") as f: f.write("\n".join(out)+"\n")
    print("report",sha(REPORT),"oversized_pages",len(large),"largest",[(p.name,n) for p,n in large],"judgement",dict(judgements),"root",dict(roots))
    print("manifest",sha(MANIFEST),"files",len(files),"nowfill",n_nowfill)


if __name__=="__main__": main()

