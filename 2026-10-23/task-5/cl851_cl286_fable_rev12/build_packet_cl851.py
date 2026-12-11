"""Build the CL851 Fable packet: copy code excerpts and dispatch text verbatim by line number, never retyped."""
import hashlib, re, sys
from pathlib import Path

T5 = Path(sys.argv[1])
truth = T5 / 'cl286_noise_controls_execution/amendment04_revision11_candidate/amendment04/cl286_truth.py'
assert hashlib.sha256(truth.read_bytes()).hexdigest() == 'eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed'
code = truth.read_text(encoding='utf-8').split('\n')
disp = (T5 / 'cl849_cl286_revision12_capacity_resume/DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md').read_text(encoding='utf-8').split('\n')
start = next(i for i, l in enumerate(disp) if l.startswith('**要的性质'))
end = next(i for i, l in enumerate(disp) if l.startswith('## 3 '))
cases = [l for l in disp if l.startswith('- **F4')]
props = '\n'.join(disp[start:end]).rstrip() + '\n\n演练情形（241，合成真值，真实次序）：\n\n' + '\n'.join(cases)
props = re.sub(r'\s*\[(?:C|N)\d+\](?:\[(?:C|N)\d+\])*', '', props).replace('依据终审第 3 节与 CL848 第 2 节。', '')
props = '```text\n' + props + '\n```'
SECTIONS = [('原子写入（回执、应答、心跳、终态都经这里，不判容量）', 25, 59),
            ('角色结果落盘（读完标签后在子进程里调用；104-105 判容量）', 79, 110),
            ('接续前拒绝不完整的开访', 242, 248),
            ('接续资格与对账', 318, 371),
            ('运行会话（439 为终态分类）', 389, 451),
            ('日志交换（等待应答）', 465, 493),
            ('子进程角色与父进程收回', 711, 810),
            ('中断回执', 821, 848),
            ('主流程（1000、1011 判容量）', 965, 1062)]
parts = ['# CL851 附录 A（脚本生成，逐字抄录，不是审查方的叙述）', '', '## 第 1 部分：修订 11 cl286_truth.py 原文', '']
for title, a, b2 in SECTIONS:
    parts += ['### ' + title, '', '```python'] + [f'{n:5d}  {code[n - 1]}' for n in range(a, b2 + 1)] + ['```', '']
parts += ['## 第 2 部分：审查方为修订 12 提出的性质与演练情形（派发原文）', '', props, '']
out = '\n'.join(parts)
target = T5 / 'cl851_cl286_fable_rev12/APPENDIX_A_CL851.md'
assert not target.exists()
target.write_text(out, encoding='utf-8')
print(hashlib.sha256(target.read_bytes()).hexdigest(), len(parts))
