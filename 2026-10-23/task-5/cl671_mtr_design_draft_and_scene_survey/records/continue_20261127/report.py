from pathlib import Path
import hashlib, json,re
here=Path(__file__).resolve().parent
task=here.parents[1]
workspace=task.parent
old=workspace/"cl447_wayformer_train_h5_build"
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p): return p.read_text(encoding="utf-8-sig").splitlines()
def artifact(p): return str(p.relative_to(workspace)).replace("\\","/")
doc=[]
claims=[]
def cite(p):
    key=f"C{len(claims)+1:02}"
    claims.append(f"{key} | sha | T5\\{p.relative_to(workspace)} | {sha(p)}")
    return "["+key+"]"
cfg=old/"evidence/inputs/wf_config_v4.json"
c=cite(cfg)
fin=old/"REPORT_CL447_FINAL20_20261123_1255.md"
f=cite(fin)
d=cite(old/"REPORT_CL447_SUPPLEMENT_13.md")
main=cite(old/"REPORT_CL447.md")
sup=cite(old/"REPORT_CL447_SUPPLEMENT_11.md")
local=cite(here/"lookup.txt")
plan=cite(here/"PLAN.md")
check=cite(here/"verify.py")
qc=cite(here/"quotes_check.txt")
lc=cite(here/"live_check.txt")
ssh={h:cite(here/f"stdout_{h}.txt") for h in [243,241,142]}
bind=cite(here/"bindings_v2.txt")
rawsize=cite(old/"raw/s11/p2_243.txt")
receipt=old/"evidence/s13/inputs/inputs_0001.sha256"
r1=cite(receipt)
dispatch=cite(task/"DISPATCH_CL671_NUPLAN_SCENE_STORE_SURVEY_r2.md")
rule=cite(workspace/"cl674_survey_ruling_design_r4_womd_survey/RULING_CL674_SCENE_SURVEY_CONTINUE.md")
prev=cite(task/"STOP_CL671_SCENE_SURVEY_20261127.md")
scan=cite(here/"scan.txt")
corr=cite(here/"binding_correction.md")
diag=cite(here/"request_diag.txt")
roots=json.loads((here/"historical_roots.json").read_text())
allcfg=json.loads(cfg.read_bytes())["batches"]
raws={h:read(here/f"stdout_{h}.txt") for h in ssh}
def put(s=""): doc.append(s)
put("# CL671 nuPlan 场景库与 Wayformer 构建记录摸查 · 2026-11-27")
put("级别 1 — 主机选错会浪费构建时间，可在构建派发前重新核实。")
put("Action: read-only")
put(f"\n按 CL674 继续原派发，保留此前停止记录。{rule} {dispatch} {prev}")
put(f"\n**主机选择依据。** 243 同时有全部 20 个历史训练入口和开发集目录，/mnt/disk1 可用 5.225 TB（十进制）。241 的开发集位于 /mnt/evo，该分区可用 50.2 GB。243 有直接的同批构建记录。第 0002–0020 批入口为索引目录，场景实体今天是否仍在映射目标处未证实。现有证据不足以确认两机开发集逐文件相同，也不能直接给出 MTR 工期。{c} {f} {ssh[243]} {ssh[241]}")
put("\n## S1 · 训练入口逐批核对")
put(f"下表各行主机均为 243。历史行号来自已部署的 evidence/inputs/wf_config_v4.json，路径从每批 scenario_root 提取。现场逐个 stat 完整路径，仅测试目录类型。SSH 行号指本报告附件 stdout_243.txt。11 月 22 日逐批源文件大小的历史取证见 raw/s11/p2_243.txt；它使用了各批绑定清单。{c} {ssh[243]} {rawsize}")
put("\n| 批 | 历史根目录 | 配置行 | SSH 行 | 当前目录状态 |\n|---|---|---:|---:|---|")
for batch,path,n in roots["243"][:-1]:
    i,raw=next((i,l) for i,l in enumerate(raws[243],1) if l.startswith("ROOT\t"+batch+"\t"))
    put(f"| {batch[-4:]} | \x60{path}\x60 | {n} | {i} | {raw.split()[-1]} |")
put(f"\n0001 的历史 SHA 清单还列出了根目录下 scenarios 中的场景文件。0006 的旧报告明确说明副本 B 只有 index，writer 经 mapping 找场景。其余索引目录也只按已测的层级报告。{r1} {main}")
put("\n## S2 · 开发集")
for host in (241,243):
    b,path,n=roots[str(host)][-1]
    row=next(l for l in raws[host] if l.startswith("ROOT\tdev"))
    put(f"\n- {host}，\x60{path}\x60。现场状态 {row.split()[-1]}。历史出处为补充 13 第 {n} 行。{d} {ssh[host]}")
put(f"\n历史大小为 241 的 11,124,978,405 B 和 243 转引的 11,124,966,117 B。此次没有重测大小或内容。{d}")
put("\n## S3 · 转换出处")
put(f"0001 的配置以 start_tokens 绑定输入；0002–0020 各批配置指向自己的 conversion_binding.json 并记录摘要。转换时的 ScenarioNet 版本或提交、实际转换时刻，训练 20 批与两个开发集副本均未取得。以下四个本地目录按记录名称查找未命中独立转换绑定或清单原件：records、raw、remote、evidence。检索边界见 lookup.py。{c} {local}")
put(f"\n开发集目录名中的日期不能确定转换时刻。补充 11 的包及模块核对发生在运行 writer 时，补充 13 描述开发集构建时使用的源码。它们没有建立版本与场景转换作业之间的对应。逐字引文见附录。{sup} {d}")
put("\n## S4 · Wayformer 耗时与输出")
put(f"单位为实际尝试耗时（秒）及该次成功产物 0.h5 的字节数。主机 243。各批可以重叠执行，秒数不能直接相加作为日历工期。{f}")
put("\n| 批 | 成功尝试 | 耗时 s | 输出 B | 终报行 |\n|---|---:|---:|---:|---:|")
quotes=[json.loads(l) for l in read(here/"quotes.jsonl")]
for q in quotes:
    if q["item"]=="S4" and 784<=q["line"]<=803:
        fields=[v.strip() for v in q["quote"].strip("|").split("|")]
        put(f"| {fields[0]} | {fields[1]} | {fields[9]} | {fields[8]} | {q['line']} |")
put(f"\n0006 尝试 1 用时 **34,311.4 s**，XCHECK 失败；尝试 2 用时 **18,649.5 s**，只续做 XCHECK，复用同一份 62,919,169,279 B 产物。另有 0001 尝试 1 用时 6,290.8 s，0011 尝试 1、2 分别用时 3,147.4 s 和 2,963.9 s。20 个成功训练产物合计 1,067,547,467,066 B。{f}")
put("\n## S5 · 当场分区读数")
put(f"以下为 df 的原始字节行。分区来自本线历史记录，用途为容量盘点。142 在本次可达，原探针目录已在历史任务中删除；此次仅查既有输出分区 /tmp3。未做写入权限试验。{d} {f}")
for h,raw in raws.items():
    stamp=next(l for l in raw if re.match(r"^\d{4}-\d\d-\d\dT",l))
    put(f"\n**{h}**，服务器时钟 {stamp}。{ssh[h]}")
    put("\n```text")
    put(next(l for l in raw if l.startswith("Filesystem")))
    for l in raw:
        if l.startswith("/dev/"): put(l)
    put("```")
put(f"\n142 的 nvidia-smi 标准输出同时提示 GPU infoROM 警告。该主机 df 已返回且整份请求 rc 为 0。{ssh[142]} {bind}")
put("\n## 验收与工程处理")
put(f"预先记录的计划为 records/continue_20261127/PLAN.md，摘要见 plan_before.txt。S1、S2 对比 22 个目录并逐一改变路径；S3、S4 的每条附录引文分别做原文和单字符反例；S5 检查四条分区数据并逐个删行。原始结果为 live_check.txt、quotes_check.txt。验收覆盖所列证据；S3 的转换版本与时间仍未知。{plan} {check} {qc} {lc}")
put(f"\n前次 rg 位置参数带星号，系统返回错误 123。首次输出在 records/stop_20261127/first_error_event.jsonl；本次改为 \x60rg -n -i 'scenes/recordings|scenes/index' cl447_wayformer_train_h5_build -g 'REPORT_CL447*.md'\x60，匹配到 0006 的索引行。{prev} {main}")
put(f"\n首次回执解析把 Windows 本地 request.txt 的 CRLF 字节与包装器发送的 LF 脚本摘要直接比较，触发 AssertionError。依据纪律 E，先诊断，另存 bind_v2.py；对同三份已存回执重跑一次。原请求、stdout/stderr、返回码均核实；没有重发 SSH。首次输出 bindings.txt、诊断 request_diag.txt、原因 binding_correction.md、差异 bind_diff.txt、复核 bindings_v2.txt。{diag} {corr} {bind}")
put("\n## 前提、范围与命令扫描")
put(f"第 0 步：CL674 的 SHA 与收件值相同，配套回执末行为 PASS；前次停止记录与首次错误相符。0006 的 index 性质与裁定中要求核实该线索一致。{rule} {prev} {main}")
put(f"\n前提 S1/S2 为部署配置、补充 13、批 0001 清单及两机 SSH 输出；S3 为配置中的转换绑定、上列 CL447 报告及 metadata 名称检索；S4 为 CL447 终报附表；S5 为三机 SSH 输出。前提文件摘要由下方 claims 绑定。原始 SSH 日志的每次 request.txt 全文即发送命令范围，stdout.txt 全文为观察范围，stderr 为空。{bind}")
for h,folder in [(243,"cl131_post_seed2_tools/phase_b/ssh_log/3042_10.4.42.243"),(241,"cl131_post_seed2_tools/phase_b/ssh_log/3043_10.4.42.241"),(142,"cl447_wayformer_train_h5_build/remote/ssh142_log/0038_10.2.15.142")]:
    put(f"\n- {h} 原件 \x60{folder}/\x60，request 第 1–{len(read(here/f'probe_{h}.sh'))} 行，stdout 第 1–{len(raws[h])} 行。{ssh[h]}")
put(f"\n背景为 CL447 的历史探针与构建记录、发布环境及核对纪律；工具为既有 SSH 包装器、prepare.py、quotes.py、verify.py、lookup.py、两版绑定解析器和本机审计脚本。未取得的前提为转换原件及映射至场景实体的本日状态。未打开场景、H5、检查点或受保护数据。未用子代理。{local}")
put(f"\nCodex 会话调用底单 session_calls.jsonl，扫描原件 scan.txt。实际远端命令按已绑定的请求文件逐行扫描。文本模式扫描不会展开 rg 的每个匹配文件或本机解释器依赖。截点之后的操作为本机组装、核对报告与提交门。{scan}")
put("\n```text")
doc.extend(read(here/"scan.txt"))
put("```")
put("\n## 附录 · S3 与 S4 逐字引文")
for source,tag in [("REPORT_CL447.md",main),("REPORT_CL447_SUPPLEMENT_11.md",sup),("REPORT_CL447_SUPPLEMENT_13.md",d),(fin.name,f)]:
    put(f"\n**{source}** {tag}")
    for q in quotes:
        if q["source"]==source:
            put(f"\n第 {q['line']} 行 {tag}\n\n> "+q["quote"]+" "+tag)
put("\n```claims")
doc.extend(claims)
put("```")
target=task/"REPORT_CL671_SCENE_SURVEY_20261127.md"
with target.open("x",encoding="utf-8") as file: file.write("\n".join(doc)+"\n")
# Re-read the actual report and compare all source quote lines.
written=target.read_text(encoding="utf-8")
for q in quotes:
    original=read(old/q["source"])[q["line"]-1]
    assert "> "+original+" [" in written
print("Report quote readback",len(quotes),"expected",len(quotes),"report",sha(target))
