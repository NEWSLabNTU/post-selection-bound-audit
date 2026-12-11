"""Apply supplement 07 to the accepted rehearsal evidence and preserve both first refusals."""
from hashlib import sha256
from pathlib import Path
import re


task = Path(__file__).resolve().parents[1]
name = 'SUPPLEMENT_07_CL812_CITING_FILES_WITH_PROTECTED_NAMES'
supplement_sha = '9ae71854ce488206c4446d554681cc162c7b42ed6e12051881d62b29a190c242'
original_report_sha = 'b9b36d13517eb01138e9d6288298ec181b6ec517f7fa5eca501042913e5af0b4'
report = task/'DELIVERY_CL812_S06_SCORING_ENTRIES_AND_SYNTHETIC_REHEARSAL.md'
original = 'drafts/DEV_TRUTH_ACCESS_LOG_ENTRY_DRAFT.md'
copy = 'drafts/ACCESS_LOG_ENTRY_DRAFT_CL812.md'


def check(label, observed, expected):
    print(label, 'expected', expected, 'observed', observed)
    if observed != expected:
        raise ValueError(label)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


check('supplement', digest(task/(name+'.md')), supplement_sha)
receipt = (task/('CLAIMS_'+name+'.txt')).read_text(encoding='utf-8-sig').splitlines()
check('supplement receipt', receipt[1], 'draft sha256 after fill: '+supplement_sha)
check('supplement result', receipt[-1], 'RESULT: PASS')
check('original report', digest(report), original_report_sha)
check('gate', digest(task.parent/'cl801_reviewer_tools_v5/commit_gate.py'),
      '755a908666bc260db8b5b671214490df46deae168bb4dd71fc0b791985360489')
old = report.read_text(encoding='utf-8')
line, = [x for x in old.splitlines() if x.startswith('C21 | sha | ')]
expected = line.split(' | ')[3]
check('original C21 path', line.split(' | ')[2], task.name+'/'+original)
check('draft', digest(task/original), expected)
raw = (task/original).read_bytes()
with (task/copy).open('xb') as dst:
    dst.write(raw)
check('copy byte equality', (task/copy).read_bytes() == raw, True)
check('copy SHA-256', digest(task/copy), expected)

new = old.replace(line, line.replace(original, copy))
marker = '## 工程处置与复现'
check('revision insertion point', new.count(marker), 1)
new = new.replace(marker, marker + '''

- 本版按补充 07 取代首次提交的报告。C21 引用 drafts/ACCESS_LOG_ENTRY_DRAFT_CL812.md。本任务编写的条目模板只含待填字段、填写说明和正式账本的登记摘要，不含来自真值文件的内容。副本与原草稿逐字节相同，原草稿名含受保护字样，提交检查不读。[C21][C31][C32]
- 首次报告因 C21 的路径被拒；首次停步记录因 Tier 行缺引证标签被拒。两份原始输出均已留档。此次只修订报告引证，演练结果沿用原回执。[C31][C32][C33]''')
end = new.rindex('```')
new = new[:end] + f'''C31 | sha | {task.name}/{name}.md | {supplement_sha}
C32 | output | {task.name}/records/S06_DELIVERY_GATE.txt | regex C21 REFUSED protected-looking path refused before reading | exactly 1
C33 | output | {task.name}/records/S06_STOP_GATE.txt | regex line 3: expectation without claim tag | exactly 1
''' + new[end:]
out = report.with_name(report.stem+'_r2.md')
with out.open('xb') as dst:
    dst.write(new.encode('utf-8'))
print('revision', out.name, out.stat().st_size, digest(out))
check('original after revision', digest(report), original_report_sha)
