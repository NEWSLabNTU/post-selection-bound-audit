"""Create the report and output-size manifest after the two builds and the acceptance stop point."""
import csv
import hashlib
import json
import os
import re
import sqlite3
from collections import Counter
from pathlib import Path
from urllib.parse import quote

REC=Path(__file__).resolve().parent
OUT=REC.parents[1]
TASK=OUT.parent
ROOT=TASK.parent
REPORT=TASK/"REPORT_CL750_T5_INDEX_r2.md"
MANIFEST=OUT/"OUTPUT_FILES_supp01.csv"
csv.field_size_limit(256<<20)


def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(8<<20),b""): h.update(chunk)
    return h.hexdigest()


def log(p):
    return dict(line.split("=",1) for line in p.read_text(encoding="utf-8-sig").splitlines() if "=" in line)


def link(p,label=None):
    relative=os.path.relpath(p,REPORT.parent).replace("\\","/")
    return "["+(label or relative.replace("/","\\").replace("\\","\\\\"))+"]("+quote(relative,safe="/-._~")+")"


def read_csv(p):
    with p.open(encoding="utf-8-sig",newline="") as f:
        yield from csv.DictReader(line.replace(chr(0),chr(0xfffd)) for line in f)


def number(x): return f"{int(x):,}"


def main():
    if REPORT.exists() or MANIFEST.exists(): raise FileExistsError("Supplement handover already exists")
    first=log(REC/"RUN_LOG_1.txt")
    final=log(REC/"RUN_LOG_2.txt")
    prior=json.loads((REC/"prior_metadata.json").read_text(encoding="utf-8"))
    checks={}
    for key in ("P1b","P2","P3","P4","P5"):
        path=REC/(key+".txt")
        if path.is_file():
            lines=path.read_text(encoding="utf-8-sig",errors="replace").splitlines()
            checks[key]=("PASS" if "RESULT: PASS" in lines and any(" exit=0 " in s for s in lines) else "FAIL",lines)
    passed=len(checks)==5 and all(s=="PASS" for s,_ in checks.values())
    old=(OUT/"records/P1.txt").read_text(encoding="utf-8-sig").splitlines()
    top_counts=Counter()
    for row in read_csv(OUT/"INVENTORY.csv"):
        top=row["顶层目录名"]
        if top and re.search(r"_s$|judg",top,re.I): top_counts[top]+=1
    for p in ROOT.iterdir():
        if p.is_dir() and re.search(r"_s$|judg",p.name,re.I): top_counts[p.name]+=0
    displaced=list(read_csv(OUT/"DISPLACED_DOC_DIRS.csv"))
    obvious=[r for r in displaced if int(r["有命名种类的文档"])>=3 and int(r["md/txt"])*2>=int(r["直接文件数"])]
    obvious.sort(key=lambda r:(-int(r["有命名种类的文档"]),r["目录"]))
    db=sqlite3.connect((OUT/"QUERY.sqlite3").as_uri()+"?mode=ro",uri=True)
    try:
        all_types=dict(db.execute("SELECT kind,count(*) FROM files GROUP BY kind"))
        prefixes=Counter()
        for (name,) in db.execute("SELECT name FROM files WHERE kind='other'"):
            m=re.match(r"[^\W\d_]+|\d+|[^\w]+",name,re.UNICODE)
            prefixes[m[0] if m else name]+=1
    finally: db.close()
    edge_counts=Counter()
    for r in read_csv(OUT/"EDGES.csv"):
        if r["被指文件现在是否存在"]=="NO": edge_counts["missing"]+=1
        if r["现在的摘要是否相同"]=="NO": edge_counts["changed"]+=1
    outputs=sorted(p for p in OUT.rglob("*") if p.is_file() and p!=MANIFEST)
    sizes={p:p.stat().st_size for p in outputs}
    bigpages=[p for p in outputs if p.suffix.lower()==".md" and sizes[p]>(2<<20)]
    with MANIFEST.open("x",encoding="utf-8-sig",newline="") as f:
        writer=csv.writer(f);writer.writerow(("相对T5路径","字节数","SHA-256"))
        for p in outputs: writer.writerow((str(p.relative_to(ROOT)),sizes[p],sha(p)))
    lines=[]
    put=lines.append
    put("# CL750 分层索引与 P1b 验收")
    put("")
    put("**P1b、P2、P3、P4、P5 全部通过。**" if passed else "**验收停在 "+next((k for k,(s,_) in checks.items() if s=="FAIL"),"待运行项")+"。**")
    put("")
    seconds=float(final["elapsed_seconds"])
    put(f"第二次快照从 {final['start']} 至 {final['end']}，共 {number(final['files'])} 个文件、{number(final['bytes'])} 字节。第二次重建耗时 {seconds/60:.2f} 分钟，摘要缓存命中 {number(final['cache.hits'])} 个文件。")
    put("")
    put("## 1. 两次连续重建")
    put("")
    put("|本轮顺序|开始（UTC+08:00）|结束（UTC+08:00）|秒|文件数|命中已有摘要|新算摘要|文档缓存命中|")
    put("|---|---|---|---:|---:|---:|---:|---:|")
    for label,d in (("第一次",first),("第二次",final)):
        put("|"+"|".join([label,d["start"],d["end"],d["elapsed_seconds"],number(d["files"]),number(d["cache.hits"]),number(d["cache.new"]),number(d["document_cache.hits"])])+"|")
    put("")
    put("该耗时来自本机连续两次运行。每日重跑所需时间还取决于目录变化和新增文档。"+link(REC/"RUN_LOG_1.txt","第一次日志")+" · "+link(REC/"RUN_LOG_2.txt","第二次日志"))
    put("")
    put("## 2. 四层规模与索引表")
    put("")
    put("|层|文件数|字节数|")
    put("|---|---:|---:|")
    for k in ("protected","mirror","bulk","doc"):
        put(f"|{k}|{number(final['layer.files.'+k])}|{number(final['layer.bytes.'+k])}|")
    put("")
    put("|CSV|数据行|字节数|")
    put("|---|---:|---:|")
    for k,v in final.items():
        if k.startswith("rows."):
            p=OUT/(k[5:]+".csv");put(f"|{link(p,p.name)}|{number(v)}|{number(sizes[p])}|")
    if "rows.LEDGER_LINKS" not in final: put("\n本轮无可索引的台账导出文本。")
    put("")
    put("## 3. 原 P1 与本次验收")
    put("")
    put("原 P1 要求两个时刻的路径集合完全相等，首次为 FAIL。"+link(OUT/"records/P1.txt","首次原始输出"))
    put("")
    put(next(s for s in old if s.startswith("Expected independently")))
    put("")
    put("原清单独有 0 个路径，独立枚举独有的 192 个路径全部已在当轮记录为 ADDED_DURING_RUN。P1b 继续要求清单独有为零，并对独立枚举独有的每个路径核对新增记录或创建、修改时间。")
    put("")
    put("|性质|结果|证据|")
    put("|---|---|---|")
    for k in ("P1b","P2","P3","P4","P5"):
        if k in checks: put(f"|{k}|{checks[k][0]}|{link(REC/(k+'.txt'),'首次原始输出')}|")
        else: put(f"|{k}|未运行|—|")
    if "P1b" in checks:
        counts=[s for s in checks["P1b"][1] if s.startswith("rows=")]
        if counts: put("\nP1b 正例 "+counts[0])
        if len(counts)>1: put("\n删去一个旧文件后的反例 "+counts[1])
    put("")
    put("计划 "+link(OUT/"ACCEPTANCE_PLAN_supp01.md")+" · "+link(REC/"PLAN_BEFORE_RUN.txt","运行前的摘要记录")+"。旧脚本及首次 P1 原始输出均已保留。")
    put("")
    put("## 4. 指定顶层目录与首轮打开记录")
    put("")
    put("|顶层目录|本次快照文件数|首轮清单数|首轮实际算过摘要|首轮进入 CATALOG|首轮曾打开|")
    put("|---|---:|---:|---:|---:|---|")
    for name in sorted(set(top_counts)|set(prior["prior_access_by_dir"])):
        d=prior["prior_access_by_dir"].get(name,{})
        h=d.get("prior_hashed",0);c=d.get("prior_catalog",0)
        put(f"|{name}|{top_counts[name]}|{d.get('prior_inventory',0)}|{h}|{c}|{'是' if h or c else '否'}|")
    put("")
    put("首轮打开记录依据覆盖前保存的旧清单与文档目录统计。"+link(REC/"prior_metadata.json","历史元数据统计"))
    put("")
    put("## 5. 被划入 bulk 或 mirror 的文档目录")
    put("")
    put("bulk 目录按直接文件数排列，并列出字节数与三个最常见扩展名。"+link(OUT/"BULK_DIRS.md"))
    put("")
    put(f"按文件名可识别 {len(displaced):,} 个待查看目录。候选目录至少有一份命名规则识别的 Markdown/文本文件，或其中至少半数文件是 Markdown/文本。完整目录表列出各项计数。"+link(OUT/"DISPLACED_DOC_DIRS.csv","全部候选"))
    put("")
    put(f"其中有 {len(obvious):,} 个目录至少半数文件为 Markdown/文本，并有至少 3 份可识别种类的文档。按命名文档数列出前 20 个，分类沿用派工规则。")
    put("")
    put("|目录|层|直接文件|Markdown/文本|命名文档|")
    put("|---|---|---:|---:|---:|")
    for r in obvious[:20]: put("|"+"|".join([r["目录"],r["层"],r["直接文件数"],r["md/txt"],r["有命名种类的文档"]])+"|")
    put("")
    put("## 6. 问题与超过 2 MiB 的页面")
    put("")
    put("|问题|数量|")
    put("|---|---:|")
    for name,k in [("缺失或摘要不同的引用","missing_or_mismatched_edges"),("doc 层内部重复摘要组","duplicate_digest_groups"),("根目录散文件","root_files"),("最新回执末行异常","latest_receipt_not_pass"),("读取失败或快照期间变化的路径","unreadable_or_changed")]:
        put(f"|{name}|{number(final['problems.'+k])}|")
    put(f"\n引用目标缺失 {edge_counts['missing']:,} 条，摘要不同 {edge_counts['changed']:,} 条。"+link(OUT/"PROBLEMS.md"))
    put("")
    put(f"本次输出目录中超过 2,097,152 字节的 Markdown 文件共 {len(bigpages)} 个。")
    for p in sorted(bigpages,key=lambda p:-sizes[p]): put(f"- {link(p)} · {number(sizes[p])} 字节")
    put("")
    put("## 7. 种类与 other 开头")
    put("")
    put("|种类|全部文件|doc 层|CATALOG 文档|")
    put("|---|---:|---:|---:|")
    for k,n in sorted(all_types.items()): put(f"|{k}|{n:,}|{number(final.get('kind.doc.'+k,0))}|{number(final.get('kind.catalog.'+k,0))}|")
    put("")
    put("|全清单 other 开头|文件数|doc 层 other 开头|文件数|")
    put("|---|---:|---|---:|")
    alltop=sorted(prefixes.items(),key=lambda kv:(-kv[1],kv[0]))[:20]
    doctop=[s.split("\t",1) for k,s in sorted(final.items()) if k.startswith("other_prefix.")]
    for (a,n),(b,m) in zip(alltop,doctop): put(f"|\x60{a}\x60|{n:,}|\x60{b}\x60|{number(m)}|")
    put("")
    put("## 8. 前提、工程记录与交付清单")
    put("")
    put("- 第 1 至 3 节依据 r2 派工、补充 01、配套回执、两个构建日志及各项原始验收输出。收件时两份被引文件摘要、C03 指定行与回执均已核对。")
    put("- 第 2、4 至 7 节依据旧索引的元数据统计、本次 INVENTORY、EDGES、QUERY 和 RUN_LOG。首轮 358,137 行；含嵌套 task-5 或 .git 的旧路径有 101,555 个，含至多 200 个文件的 699 个顶层目录共 13,815 个文件。")
    put("- 旧 CATALOG 含两个 NUL 字节。历史统计的第二版读取器仅替换进入 CSV 解析器的内存字符，路径和源文件字节保持原样。首次错误与字节计数见 "+link(REC/"prior_metadata_first.txt")+" 和 "+link(REC/"prior_metadata_diagnostic.txt")+"。构建器源码分两段写入以适配 Windows 单条命令长度。")
    put("- 本次受保护文件只取元数据，历史打开记录只从旧索引提取。报告在两次快照和验收之后写入。首次会话扫描未识别当前记录格式的用户消息，已依据记录的 response_item/message/user 字段重新定位本补充的起点。工具调用扫描见 "+link(REC/"SESSION_SCAN_v2.txt")+"。")
    put("- T5 外已知本机研究位置为 \x60C:\\Users\\12254\\.codex\\skills\\research-core\x60。")
    put("")
    put(f"{link(MANIFEST,'完整输出清单')}列出 {len(outputs):,} 个文件的 T5 相对路径、字节数和 SHA-256，包括每个分页、问题明细、缓存及验收记录。清单文件自身为 {number(MANIFEST.stat().st_size)} 字节，SHA-256 为 \x60{sha(MANIFEST)}\x60。")
    put("")
    put("本报告的字节数为 {{REPORT_SIZE}}，完整文件 SHA-256 随聊天交付。")
    linestr="\n".join(lines)+"\n"
    n=0
    while True:
        output=linestr.replace("{{REPORT_SIZE}}",f"{n:,}").encode("utf-8")
        if len(output)==n: break
        n=len(output)
    with REPORT.open("xb") as f: f.write(output)
    print("REPORT",REPORT.stat().st_size,sha(REPORT),flush=True)
    print("MANIFEST",MANIFEST.stat().st_size,sha(MANIFEST),flush=True)
    print("oversized_pages",len(bigpages),"displaced",len(displaced),"obvious",len(obvious),"acceptance",[(k,s) for k,(s,_) in checks.items()])


if __name__=="__main__": main()

