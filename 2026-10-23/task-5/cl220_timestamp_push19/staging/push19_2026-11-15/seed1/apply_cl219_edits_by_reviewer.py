import hashlib,sys
R="REPORT_CL219.md（318ae025973079c2d568eb99122b2f716af6c6f62b875be7c8004ba708bde18a）"
def edit(src,dst,pairs):
    t=open(src,encoding='utf-8').read()
    for a,b in pairs:
        n=t.count(a)
        if n!=1: sys.exit("count %d for %r in %s"%(n,a[:50],src))
        t=t.replace(a,b)
    open(dst,'w',encoding='utf-8',newline='').write(t)
    print(hashlib.sha256(t.encode()).hexdigest(),dst)
c="cl181_seed1_labelfree_and_gate/PROMPT_CL181_seed1_labelfree_and_gate_"
edit(c+"v3.md",c+"v4.md",[
("# CL181（v3）：","# CL181（v4）："),
("\nv3（2026-11-15 21:10）","\nv4（2026-11-15 21:30）：按 Codex 复审（"+R+"）乙-1 写准部署目录内的文件位置：job payload 在部署目录根层（`job_payload.json`），训练 stderr 另有 `logs/formal-s20261006-v3.stderr`。v3 为 5f333d437af3ae42a325941419815db0580e2d51253a14ec0c66444936858075。读取范围的两个根目录不变。\n\nv3（2026-11-15 21:10）"),
("（运行配置、`job/` 下的 job payload、`terminal.json`、stderr）",
 "（`configs/formal-s20261006-v3.json`；部署目录根层的 `job_payload.json`，用于核对训练源码绑定，不是 `job/job.json`；`job/terminal.json`；`job/stderr.txt` 与 `logs/formal-s20261006-v3.stderr` 的所需尾部）"),
("具体文件名先在该目录内 `ls` 定位","具体文件名仅在上述两个允许目录内 `ls` 定位"),
])
c="cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6_"
edit(c+"v4.md",c+"v5.md",[
("# CL182（v4）：","# CL182（v5）："),
("\nv4（2026-11-15 21:10）","\nv5（2026-11-15 21:30）：按 Codex 复审（"+R+"）乙-3 写明 B6 两次 `run` 各读一次真值、各记一条。v4 为 a97bc4d51403500472a317d5a7ffa22f668fbd6080d0594da6ec240210e0e3be。\n\nv4（2026-11-15 21:10）"),
("B6 的真值访问（ego 与非 ego 共 33,678 条记录，代码解锁用途 `scoring`）记一条（种子 1，记录用途 B6）。",
 "B6 的 preflight 不读真值；第 4 节预先规定的两次 `run` 各读取 ego 与非 ego 共 33,678 条记录（代码解锁用途 `scoring`）。两次读取各单独记录一条，写明种子 1、记录用途 B6 及 run1/run2，不合并，也不表述为只读一次。"),
])
c="cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices_"
edit(c+"v4.md",c+"v5.md",[
("# CL183（v4）：","# CL183（v5）："),
("\nv4（2026-11-15 21:10）","\nv5（2026-11-15 21:30）：按 Codex 复审（"+R+"）乙-2 区分表 4 与有 `--expect-*` 参数的输入，并要求调用前按出现次数核对清单条目。v4 为 15a8aae93f2fcfe28c7f88db50ce1bfeaa8890f43a4ca7125559b40ad8c60f96。派发前提改为 CL182 v5。\n\nv4（2026-11-15 21:10）"),
("种子 1 的 B7 逐窗表，以及 (1,2)、(1,3) 的 CL168 表 3、表 4，由本任务第 1、3 节产出：各节完成后先把产物的 SHA 写入本任务的中间清单 `SHA256SUMS_CL183_STAGE.txt`（只追加，不改），第 4 节以 `list::` 从它读取。",
 "(1,2)、(1,3) 的 CL168 表 3、表 4 在第 1 节完成后，种子 1 的 B7 正式逐窗表在第 3 节两次验重通过后，分别先将 SHA 写入 `SHA256SUMS_CL183_STAGE.txt`（只追加，不改）。条目名用各正式产物的实际 241 绝对路径，区分种子对和验重副本；每个条目名只写一行，调用前按出现次数核为恰好一次，不以包装器的去重检查代替。第 4 节的 `--expect-b7-a`（种子 1 放在 a 角色时）与 `--expect-cl168-t3` 以 `list::` 读取相应条目；CL168 表 4 没有 `--expect-cl168-t4` 参数，调用前另从本清单取期望 SHA 并核对表 4 文件，再将普通文件路径传给 `--cl168-t4`。不修改 CL189 冻结包装脚本。"),
])
