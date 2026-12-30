from pathlib import Path
from hashlib import sha256
import json,re,sys
print("Python",sys.version,"Stdlib for this transcript inventory. Local analysis using the historical ledger snapshot only.")
source=Path(r'C:\Users\12254\.codex\sessions\2026\12\22\rollout-2026-12-22T12-20-01-01a2920b-47dc-7981-b42b-9c08a501e3d5_01a29bfa-4b2c-7060-8ef6-27208287a6f0.jsonl')
turn='Continuation. Signing record, owner question and authorised relay.'
active=True
pattern=re.compile(r'\b(?:Directory\]::Delete|requests|claude_128_once|winreg|Remove-Item|send_message_to_thread|Move-Item|Clear-Content|Set-Acl|Remove-Acl|Stop-Process|ssh|scp|sudo|rm|rmdir|del|shutil\.rmtree|os\.remove|unlink|rename|truncate|rmtree|kill|sftp|start-process|urllib|urlopen|opener|send_once)\b',re.I)
calls=[]
bad=[]
line_i=0
start=27518
print('Source local own task',source.name,turn)
with source.open('rb') as stream:
    for line_i,raw in enumerate(stream,1):
        if line_i<=27517 or (not active and b'user' not in raw):continue
        try:j=json.loads(raw)
        except (ValueError,TypeError):
            if active:bad.append(line_i)
            continue
        p=j.get('payload',{})
        if not active and (p.get('type')=='user_message' or p.get('role')=='user') :
            active=True
            start=line_i
        if not active:continue
        if (p.get("type")=="user_message" or p.get("role")=="user") and "call_02796dbe18f24b138a0a8842e4cc7ec7" in str(p):
            print("Approval in this session",line_i,j.get("timestamp"),p.get("type"))
            data=p.get("message",p.get("content",""))
            if isinstance(data,list):data="".join(x.get("text","") for x in data)
            if isinstance(data,str) and len(data)<2500:print(data)
        if (p.get("type") in ("custom_tool_call_output","function_call_output")) and "01a2ba5b-2720-7403-9644-ab43ef058bbe" in str(p.get("output")) and len(str(p.get("output")))<580:
            print("Relay confirmation",line_i,j.get("timestamp"),str(p.get("output")))

        if p.get('type') in ('custom_tool_call','function_call'):
            arg=p.get('input') or p.get('arguments') or ''
            calls.append((line_i,p.get('name'),len(arg),sha256(arg.encode()).hexdigest(),pattern.findall(arg)))
print('start end',start,line_i,'malformed observed',bad,'expected []')
print('matched turn observed',active,'expected True')
if not active or bad:raise SystemExit(2)
for row in calls:print('tool line name chars sha256 pattern_hits',*row)
print('Nested helpers and calls after cutoff require manual accounting. Calls count',len(calls))
print('No other session, registration, data, product, or output examined by this scan.')










print("Sent only the following approved relay to coordination from this thread according to the tool input and response, not a release.")
print("给原主线统筹。本线程 01a2920b-47dc-7981-b42b-9c08a501e3d5 负责人亲答（call_02796dbe18f24b138a0a8842e4cc7ec7 两项）\n一、问「你是否现在签定补充 03 第十六版（7c46d0b1…）及附页（5f8b3f6f…），冲突处以附页为准？仅定方法和读法，不放行第二次读真值。」原答「同意签这两件，只定方法和读法」。\n二、问「签署生效后，是否授权我将这两件和签署范围转给统筹，安排科研（11）先写四格共用程序，用全合成账本和模拟真值跑通全链？跨会话发送须你明确授权。不转私人判断件，不接站、不读真实账本或标签，不代替原域验收。」原答「同意，签后代转并安排本机全合成演练」。仅转签署范围与本机全合成任务，请据原话登记并由你统一安排科研（11），核在办任务、避免重复。原四格 AutoBot、Wayformer、DenseTNT、NDPNet 共用一版程序。MTR WOMD 另案登记为第五格。补充 03 两件同用，冲突以附页为准。主件第五版、补充 01 与已签补充 02 第九版继续适用，不改。\nT5\\cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES_2.txt  SHA-256 67e0d7dfcb7715bbca183bcd62c2c340880c590f858e6a301082b1884bff4d19\nT5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md  SHA-256 7c46d0b1c881e2f4581908b440b693cfbb4c6c22d94612efa9246841674af752\nT5\\cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE_2.txt  SHA-256 e4663a781b901d67d912201393b9bcbcae95a990be70c26bdead8edcd4a28d60\nT5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md  SHA-256 5f8b3f6f3236bb54a1692af6356ce308ec4bf138835e400ce9349546101039b9\n任务仅限本机写程序和全合成账本、模拟真值的全链演练，可与补证并行。请你签发正式内部任务与回执，在科研（11）原范围新目录留痕。按原文先写验收项、核对程序与正反例，学生按先验单一特征硬门造例，恢复标准须事前定，若尚无科学裁定就把需要裁定的标准提出，不影响其他工程工作。四类模拟真值、独立小账本穷举、主件与各补充含配对抽次在合成数据上走全链。原点值所用块先依各块实际出现的折，用十进制网格整数交叉相乘，逐轴判定并固定，再重抽。性质 35 若缺供窗那笔统一写成 E[(1−I)(W−V)]，两条路径的其余项都先乘 I，再各加缺供窗一笔，分母不变。性质 33 卡上界仍用整截 W₂−V。\n不接站，不碰真实账本、研究数据、标签、封存或留出件，不放行真实读数、登记推送或新增科学项。合成演练不代替第五版 §5 各格自己的账本加模拟真值的原域验收。物料身份按原边界另核，不因本次安排扩大权限。工程由你处理，科学问题回报。请确认收悉与安排，接收、开工、跑通分别标明。\n**D 检索范围。** 内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。")
print("Tool receipt")
print("{\"threadId\":\"01a278fd-4f4d-72d1-9018-7cd1f5bd5826\",\"turnId\":\"01a2ba5b-2720-7403-9644-ab43ef058bbe\"}")
