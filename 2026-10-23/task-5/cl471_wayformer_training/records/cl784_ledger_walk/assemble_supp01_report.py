"""Assemble the CL784 supplement report from exactly named local receipts."""
import ast
import hashlib
import json
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TASK = Path('cl471_wayformer_training')
RECORDS = HERE.relative_to(ROOT)
DISPATCH_DIR = Path('cl784_wayformer_ledger_walk')
STEM = 'CL784_WAYFORMER_LEDGER_WALK_20261130'
old_report = TASK / f'REPORT_{STEM}.md'
old_receipt = TASK / f'CLAIMS_REPORT_{STEM}.txt'
old_manifest = TASK / f'SHA256SUMS_{STEM}.txt'
new_report = TASK / f'REPORT_{STEM}_r2.md'
new_manifest = TASK / f'SHA256SUMS_{STEM}_r2.txt'
ssh = TASK / 'remote/ssh142_log/0165_10.2.15.142'
supplement = DISPATCH_DIR / 'GATE_AND_SUPPLEMENT_01_CL784.md'
supp_receipt = DISPATCH_DIR / 'CLAIMS_GATE_AND_SUPPLEMENT_01_CL784.txt'
gate = Path('cl637_reviewer_tools_v4/commit_gate.py')
split_sentences = re.compile(r'((?<=[.。;；!?！？])\s+)')
tag_pattern = re.compile(r'\[C\d+\]')

def read(rel):
    return (ROOT / rel).read_text(encoding='utf-8')

def sha(rel):
    return hashlib.sha256((ROOT / rel).read_bytes()).hexdigest()

def write_new(rel, body):
    with (ROOT / rel).open('x', encoding='utf-8', newline='\n') as handle:
        handle.write(body)

def assert_count(replacements, want, what):
    if replacements != want:
        raise ValueError(f'{what}: expected {want} replacements, saw {replacements}')

def replace1(text, old, new):
    assert_count(text.count(old), 1, old[:100])
    return text.replace(old, new, 1)

def add_tag(sentence, tags):
    if sentence[-1] in '.。;；!?！？':
        return f'{sentence[:-1]} {tags}{sentence[-1]}'
    if sentence.endswith('|'):
        return f'{sentence[:-1].rstrip()} {tags} |'
    return f'{sentence} {tags}'

def fix_rejected_sentences(text):
    tags = {
        30: '[C07][C11]', 31: '[C06][C07]', 38: '[C05][C07]',
        40: '[C03][C06][C07][C09]', 44: '[C05][C07]', 49: '[C07]',
        51: '[C07][C11]', 55: '[C03][C07][C10][C11]', 59: '[C07]',
        60: '[C07][C13]', 61: '[C07]', 72: '[C10][C11]', 73: '[C10]',
        74: '[C10]', 75: '[C10][C11]', 77: '[C10]',
    }
    flags = re.findall(r'^line (\d+): line reference without claim tag: (.*)$',
                       read(old_receipt), flags=re.MULTILINE)
    assert_count(len(flags), 17, 'refused sentence list')
    lines = text.split('\n')
    for raw_n, preview in flags:
        n = int(raw_n)
        parts = split_sentences.split(lines[n-1])
        matches = [i for i in range(0, len(parts), 2)
                   if parts[i].strip()[:120] == preview and not tag_pattern.search(parts[i])]
        assert_count(len(matches), 1, f'refused sentence on original line {n}')
        i = matches[0]
        parts[i] = add_tag(parts[i], tags[n])
        lines[n-1] = ''.join(parts)
    return '\n'.join(lines)

def sha_claim(cid, path):
    return f'{cid} | sha | {path.as_posix()} | {sha(path)}'

def line_claim(cid, path, index, value):
    return f'{cid} | line | {path.as_posix()} | {index} | contains "{value}"'

def lint_prose(prose):
    definitions = ast.parse(read(gate)).body
    keys = {'LINEREF', 'EXPECT', 'STATUS'}
    expressions = {}
    for node in definitions:
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            key = node.targets[0].id
            if key in keys and isinstance(node.value, ast.Call):
                expressions[key] = re.compile(ast.literal_eval(node.value.args[0]),
                                              re.I if len(node.value.args) == 2 else 0)
    assert set(expressions) == keys
    for n, line in enumerate(prose.splitlines(), 1):
        for sentence in split_sentences.split(line)[::2]:
            if any(pattern.search(sentence) for pattern in expressions.values()) and not tag_pattern.search(sentence):
                raise ValueError(f'report assembly left an unbound sentence on line {n}: {sentence[:140]}')

expect_original = {
    old_report: 'd552b9c6667eee8e4a5d36ad1f43270ae5b7f46bd6a2fb7730d65ece113838e0',
    old_receipt: '1ddef6931fd5003957fe5382ce14e5759972e489b35a440ac21005499e8bdf89',
    old_manifest: 'c54aa7f95f345b599b857d29c42e9cbb99c8951e550f07e3569937d0112ad1c0',
    supplement: 'cd1564a50c05fb79e31f14582f69a7d336089e2c0275b42a7a34c212673f9039',
}
for path, want in expect_original.items():
    if sha(path) != want:
        raise ValueError(f'bound source changed: {path}')
if not read(supp_receipt).endswith('RESULT: PASS\n'):
    raise ValueError('supplement receipt is not PASS')

raw = read(ssh / 'stdout.txt').splitlines()
checkpoints = {}
states = {}
for n, line in enumerate(raw[1:], 2):
    kind, data = line.split(' ', 1)
    entry = json.loads(data)
    if kind == 'CHECKPOINT':
        checkpoints[entry['seed']] = (n, entry)
    elif kind == 'DAEMON':
        states[entry['seed']] = entry
assert sorted(checkpoints) == sorted(states) == [20261006, 20261007, 20261008]
assert json.loads(read(ssh / 'meta.json'))['rc'] == 0 and (ROOT / ssh / 'stderr.txt').stat().st_size == 0
assert all(x['lineage_read_stable'] and x['lineage_tail_is_checkpoint'] for _, x in checkpoints.values())

text = fix_rejected_sentences(read(old_report))
text = replace1(text, '# CL784 Wayformer 正式账本与证书账本只读走查\n',
                '# CL784 Wayformer 正式账本与证书账本只读走查 r2\n')
old = '本次没有打开、列举或重新计算任何 H5、标签、场景或检查点文件的摘要，没有运行模型、打分或测速。服务器调用限于 142 上两份守护记录和已知源码树的三个文件，均以 ' + chr(96) + 'nvidia-smi -L' + chr(96) + ' 开始，完整请求、标准输出、标准错误与回执另存 [C04][C06]。'
new = ('r2 根据补充 01 纠正原 C14 和 17 处同句引用，并增加 #165 的三个种子检查点文本记录。原草稿和拒收回执保留。'
       '本次只读训练文本记录、守护状态和原走查已列的源码，没有打开或哈希检查点、H5、场景或标签，没有前向、打分、测速或服务器写入。'
       '原 #163、#164 与补充 #165 均先运行 nvidia-smi，原始 SSH 记录独立留存 [C04][C06][C15][C16]。')
text = replace1(text, old, new)

def short_digest(value):
    return f'{value[:12]}…{value[-12:]}'

compact_time = checkpoints[20261008][1]['lineage_mtime'].replace('T', ' ').split('+')[0]
status_section = [
    '## 1. 三颗种子（执行方读数）',
    '',
    f'观察时刻为 **{raw[0].replace("T", " ").split("+")[0]}（台北时间）**。补充 SSH 回执 #165 的 stdout 第 2–9 行含守护状态、检查点记录与前两颗终态交叉核对 [C16]。',
    '',
    '| 种子 | 守护状态及完成轮数 | RUN_LINEAGE 记录的检查点绝对路径 | 记录 SHA-256 与定位 |',
    '| --- | --- | --- | --- |',
]
for seed, cid in ((20261006, 'C17'), (20261007, 'C18'), (20261008, 'C19')):
    n, rec = checkpoints[seed]
    state = states[seed]
    if state['state'] == 'finished':
        ended = state['ended'].replace('T', ' ').replace('+0800', '')
        summary = f'正常完成 **150 / 150**，退出 0，{ended} 结束'
    else:
        summary = f'运行中，最新完整记录 **{rec["epoch"]} / 150**'
    status_section.append(f'| {seed}，v{state["version"]} | {summary} | {chr(96)}{rec["checkpoint_path"]}{chr(96)} | '
                          f'{chr(96)}{short_digest(rec["recorded_sha256"])}{chr(96)}。谱系记录行 {rec["lineage_line"]}，完整 SHA 见声明 [{cid}] 和原始 stdout 行 {n} |')
status_section.extend([
    '',
    '前两颗 RUN_LINEAGE 的末轮路径和记录 SHA 与各自 run_end_record 的 last_complete_checkpoint 一致，守护均报 finished、退出 0 和 150 轮。三颗选中的记录也各有唯一匹配的 after_save 和 post_complete，均为 passed=true [C16][C17][C18][C19]。',
    '',
    f'**20261008 的 epoch 68 在 {compact_time}（台北时间）写入谱系记录。** 该时点是 RUN_LINEAGE.jsonl 的末次写入时间。'
    '第 69 行是此文件的最后一条完整记录，读取期间文件大小及 mtime 稳定，记录行没有独立时间字段。'
    '因此报告的是登记时间，作为检查点发布时间的近似。未查询检查点文件本身，也无法从这些记录得到精确的发布时刻 [C16][C19]。',
    '',
])
start, stop = text.index('## 1. 三颗种子（执行方读数）'), text.index('## 2. 正式账本，按调用顺序')
text = text[:start] + '\n'.join(status_section) + '\n' + text[stop:]
text = replace1(text, '确切文件摘要未读，账本部署主机和输入搬运身份未见已绑定证据',
                '前两颗末轮路径及记录摘要见第 1 节，第三颗仍在训练，账本部署主机和输入搬运身份未见已绑定证据 [C16][C17][C18]')
text = replace1(text, '142 两颗的真实末轮路径和 SHA、第三颗的最新检查点时间；',
                '第三颗独立的精确检查点发布时间，现以谱系末次写入时刻近似 [C16][C19]；')
text = replace1(text, '两份守护源码、入口和 publisher | 第 1 节：终态、轮数、记录字段及其限制。#163 的实际观察时间见该节。 |',
                '两份守护源码、入口和 publisher | 原走查训练状态与记录结构。#163 观察于 11 月 30 日 02:07:55（台北时间） [C04][C07][C12]。 |\n'
                '| 前提 | 补充 01 及旁置回执、#165 的 request、stdout、stderr、meta 与补充验收记录 | 第 0–1 节范围修订、150 轮的路径和 SHA、第三颗最新完整记录及时间代理。#165 观察于 11 月 30 日 02:34:05（台北时间） [C15][C16][C17][C18][C19]。 |')
text = replace1(text, '实际远端操作只有 #163 读守护记录、#164 读三个代码文件。',
                '原走查远端操作为 #163 读守护记录、#164 读三个代码文件。补充 01 的 #165 只读守护 JSON、三份 RUN_LINEAGE、三份预算日志、两份终态 JSON [C04][C06][C15][C16]。')
text = replace1(text, '最后生成报告、摘要清单和本机 CLAIMS，均属当前任务目录 [C04][C06][C08][C14]。',
                '补充的本机操作为保存新核对脚本、验收记录、生成 r2 和 LF 摘要清单并提交检查。'
                '补充的 Codex 父层工具调用单列原样扫描，报告生成及之后的本机提交和摘要复核属于扫描快照之后的人工补项。'
                '补充时一次可选源码检索点名了不存在的 entry_runtime.py，保留其工具输出，未用替代文件冒充该来源。'
                '完整范围见原扫描和补充扫描，旧稿、原摘要清单与拒收回执保留原字节 [C14][C15][C20][C21]。'
                '\n\n[补充 01 Codex 原样扫描](records/cl784_ledger_walk/CODEX_SCOPE_SCAN_SUPPLEMENT_01.txt) · '
                '[补充验收记录](records/cl784_ledger_walk/ACCEPTANCE_SUPPLEMENT_01.md) · '
                '[#165 原始输出](remote/ssh142_log/0165_10.2.15.142/stdout.txt)。')

c14_path = RECORDS / 'CODEX_SCOPE_SCAN.txt'
c14_old = 'C14 | sha | ' + c14_path.as_posix() + ' | f96048c464c0dd4867cf4375c2589b7801dabf15364f7fe42b67bdf20c878fab'
c14_new = sha_claim('C14', c14_path)
assert c14_new.endswith('f96048c464c0dd4867cf4375c2589b7801dafb15364f7fe42b67bdf20c878fab')
supp_claims = [sha_claim('C15', supplement), sha_claim('C16', ssh / 'stdout.txt')]
for seed, cid in ((20261006, 'C17'), (20261007, 'C18'), (20261008, 'C19')):
    n, rec = checkpoints[seed]
    supp_claims.append(line_claim(cid, ssh / 'stdout.txt', n, rec['recorded_sha256']))
supp_claims.extend([sha_claim('C20', RECORDS / 'CODEX_SCOPE_SCAN_SUPPLEMENT_01.txt'),
                    sha_claim('C21', old_receipt)])
text = replace1(text, c14_old, '\n'.join([c14_new] + supp_claims))
fence = chr(96) * 3 + 'claims\n'
lint_prose(text.split(fence, 1)[0])

old_list = []
for line in read(old_manifest).splitlines():
    want, raw_path = line.split('  ', 1)
    rel = Path(raw_path)
    if not rel.is_relative_to(TASK) or sha(rel) != want:
        raise ValueError(f'original summary mismatch: {rel}')
    old_list.append(rel)
assert_count(len(old_list), 27, 'original manifest members')
extra = [new_report, old_manifest, supplement, supp_receipt,
         RECORDS / 'ACCEPTANCE_SUPPLEMENT_01.md', RECORDS / 'read_lineage_supp01_142.sh',
         RECORDS / 'scan_cl784_supp01_codex.py', RECORDS / 'CODEX_SCOPE_SCAN_SUPPLEMENT_01.txt',
         RECORDS / Path(__file__).name,
         *(ssh / name for name in ('request.txt', 'stdout.txt', 'stderr.txt', 'meta.json'))]
write_new(new_report, text)
manifest = ''.join(f'{sha(path)}  {path.as_posix()}\n' for path in old_list + extra)
write_new(new_manifest, manifest)
assert b'\r' not in (ROOT / new_manifest).read_bytes()
print(f'original manifest matches={len(old_list)}; corrected original missing citation tags=17; manifest entries={len(old_list)+len(extra)}; LF confirmed')
print(f'{sha(new_report)}  {new_report.as_posix()}')
print(f'{sha(new_manifest)}  {new_manifest.as_posix()}')
