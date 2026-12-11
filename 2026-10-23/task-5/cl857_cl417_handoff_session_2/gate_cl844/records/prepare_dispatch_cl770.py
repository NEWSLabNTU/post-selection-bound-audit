"""Create the final local implementation dispatch; verify unchanged premise bytes and P1-P11."""
from pathlib import Path
import hashlib, re
root = Path(r'D:\Codex\2026-10-23\task-5')
out = root / 'cl857_cl417_handoff_session_2/gate_cl844'
old = out / 'DISPATCH_CL770_IMPLEMENTATION_DRAFT.md'
new = out / 'DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md'
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
def check(label, observed, expected):
    print(label, 'observed='+str(observed), 'expected='+str(expected))
    if observed != expected:
        raise RuntimeError(label)
check('old_dispatch', sha(old), '531e9b64b9c0d1438428e67be927f6281cc3246724561aac70762b976f0df684')
review = root / 'cl844_cl417_design_amendment_01/codex/CODE_REVIEW_CL844_CODEX.md'
check('review', sha(review), '365f1f9e55ac113828b5f2d5d5c4a8fab2e3f4c20b2e2dcf3591f1b5199b9ec5')
n = 0
for line in review.read_text(encoding='utf-8').splitlines():
    if re.match(r'^C\d+ \| sha \| ', line) and '\\b_eval\\' in line:
        cid, _, rel, expected = line.split(' | ')
        p = root / rel.removeprefix('T5\\')
        if p.suffix not in ('.py', '.md') or p.parent != root / 'cl770_cl417_eval_implementation/cl770_resume_01/b_eval':
            raise RuntimeError('unexpected baseline path')
        check(cid+' '+p.name, sha(p), expected)
        n += 1
print('baseline_source_bindings_checked', n)
s = old.read_text(encoding='utf-8')
original_rows = [l for l in s.splitlines() if re.match(r'^\| P\d+ ', l)]
check('original_properties', len(original_rows), 11)
s = s.replace('# CL770 实现派发草稿：CL417 修订 01 与正式放行入口', '# CL770 实现派发：按已确认修订 01 r5 接通正式放行入口')
start = s.index('写于 ')
end = s.index('\n\n## 1', start)
s = s[:start] + '''写于 {{NOW}}。使用 research-core [C01]、CL635 纪律 v4 [C02]、提交检查 v5。收件会话为交付 REPORT_CL770_SUPP02B.md 的 CL770 执行会话 [C17]；较早 B/C 主交付作为历史基线 [C03]。依据独立把关 [C04]、已确认修订 r5 [C05][C16]、负责人 B4 改判 [C06]、冻结设计 [C07]。本件替代原实现派发草稿 [C18]，供负责人直接转交；输入为点名代码/条文，写入本机新目录，交回实现与合成证据及既有放行包草稿；预算为本机工作，不占 GPU 或服务器。[N01]

当前科学选择已经确认：S3 纳入，M1 单对不写方向保留，两个 r5 及解释/版本附记按 C16 生效。接件即可按本派发开展本机实现和合成验收，不必再次等待 S3 或版本选择。接件不构成训练、部署或真实评价授权。[C16][N01]

本轮服务的论文句：在登记的联合删表、固定拟合与共同设计日上，按已定精度/重复条件描述 e(J)、e(H)、e(Hdel)；保留灵敏度、选择及机制不可识别的限制。工程结构由执行方决定。[C05][C07][C16][N01]''' + s[end:]
start = s.index('S3 与修订 r5 尚待签字：')
end = s.index('\n\n## 2', start)
s = s[:start] + '''正式候选配置绑定 C05 与 C16 的确切字节，按已确认的 S3 实现，不能再保留运行时按首对结果选择 J-only/S3 的自由。两个 r5 原件中的待签标签是历史状态，以 C16 的确认记录为准。本件不批准训练、远端部署、真实标签访问或任何现有一次性入口；不直接运行已有远端准备/冻结/启动脚本。[C05][C10][C16][N01]

旧草稿读取范围漏列 B4 接入需要的 store/converter 源码，本件补齐源代码许可与摘要，未增加真实数据许可。CL173 原入口只接受既定 SYSTEMS 的事实不能用冒用旧种子身份绕过；新臂入口仍遵守 B4 补充和 P7–P8，工程方案自行处理。[C06][C19][C20][C21][C22][N01]

资源停止等待的建议没有变成已授权的任意取消规则；本轮按 r5 的等待/已确定不可用边界实现。若正式放行需要资源/期限收口，交回事前约束方案，不自行填数字期限或读后决定。[C16][N01]

可使用子代理或工作流，但其结论进入交付前由保存的脚本核实；交回调用范围记录，并继承本派发的检索、数据及服务器限制。交付完成后停在本机交付，不自动进入真实流程。[C01][C02][N01]''' + s[end:]
s = s.replace('READ | pc | T5\\cl857_cl417_handoff_session_2\\gate_cl844\n', '''READ | pc | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md
READ | pc | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\GATE_CL844_CODE_REVIEW.md
READ | pc | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md
READ | pc | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\DISPATCH_CL770_IMPLEMENTATION_DRAFT.md
READ | pc | T5\\cl770_cl417_eval_implementation\\cl770_supp02b\\REPORT_CL770_SUPP02B.md
READ | pc | T5\\cl169_seed3_posthoc_replication\\cl169_store.py
READ | pc | T5\\cl173_label_converter\\code\\cl173
READ | pc | T5\\cl131_post_seed2_tools\\tools\\cl131
READ | pc | T5\\cl149_seed2_usability_gate\\cl149_gate.py
''')
s = s.replace('CHECK | pc | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\DISPATCH_CL770_IMPLEMENTATION_DRAFT.md', 'CHECK | pc | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\DISPATCH_CL770_IMPLEMENTATION_CONFIRMED.md')
s = s.replace('访问块的 B 目录许可限顶层源代码与四说明；', '访问块的 B 目录许可限顶层源代码与四说明，CL131/CL173 目录限程序源代码，均不递归到运行产物；')
s = s.replace('SUPERSEDED-OK d5.py', '''核对纪律的完整附文为 C02 绑定的现行文件，随本件一并适用；不把源码注释里的真实路径、历史报告的输入路径或代码的导入关系当成真实数据访问许可。合成用例只消费本轮新建或已明确标为合成且同摘要的输入。[C02][C17][N01]

阅读/继承范围：原 P1–P11 的性质逐行保留；先前已读的 b_eval 基线源码与四说明按同摘要继承，接入所需 store、convert 源码本轮全文复核；最新 02b 报告只作为收件会话识别及可复用合成证据的入口，不扩大为新规则或真实链验收。未打开服务器、真实 store/切片或受保护数据。[C04][C17][C19][C20][N01]

SUPERSEDED-OK DISPATCH_CL770_IMPLEMENTATION_DRAFT.md 本件替代其待确认状态；旧稿保留作性质逐行差异基线
SUPERSEDED-OK d5.py''')
idx = s.index('N01 | nocode |')
s = s[:idx] + '''C16 | sha | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\RULING_AND_ADDENDUM_CL417_S3_R5_CONFIRMED.md | e292b86cfc9d9d3bbb1deb2774bf4b81895c9a4d33513c2ce8d4859b51981998
C17 | sha | T5\\cl770_cl417_eval_implementation\\cl770_supp02b\\REPORT_CL770_SUPP02B.md | 69dac5a0bc3186a86314f936f06bffe4a25202cec2ab85713e12b92dc6b01e3c
C18 | sha | T5\\cl857_cl417_handoff_session_2\\gate_cl844\\DISPATCH_CL770_IMPLEMENTATION_DRAFT.md | 531e9b64b9c0d1438428e67be927f6281cc3246724561aac70762b976f0df684
C19 | sha | T5\\cl169_seed3_posthoc_replication\\cl169_store.py | cfdd44d38d3f333d6e9de1602de4deee549ecbe1ae4d3cc7f5da5dd26914c959
C20 | sha | T5\\cl173_label_converter\\code\\cl173\\convert.py | 42e191d5d361abc8daef513d86e70f150009be4e76df1305f6ef87c58e643233
C21 | sha | T5\\cl173_label_converter\\code\\cl173\\common.py | 429a7af0e7da0a8430cf51a9e392b1d2b1341923e165e4fc03bc042372a11c50
C22 | line | T5\\cl173_label_converter\\code\\cl173\\convert.py | 118 | contains "if system not in SYSTEMS:"
''' + s[idx:]
s = s.replace('Proposed scientific acceptance properties and scope of a local implementation draft', 'Scientific acceptance properties and scope of a local implementation dispatch')
check('P1-P11 unchanged', [l for l in s.splitlines() if re.match(r'^\| P\d+ ', l)] == original_rows, True)
check('obsolete pending sentence absent', 'S3 与修订 r5 尚待签字' in s, False)
check('new output path unused', new.exists(), False)
with new.open('x', encoding='utf-8', newline='\n') as f:
    f.write(s)
print('new_dispatch', str(new), sha(new))
print('RESULT: PASS')
