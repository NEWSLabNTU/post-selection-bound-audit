"""Build CL851 appendix A r2: whole source files verbatim with line numbers, plus the config lines and the
dispatch property text, never retyped.

Why r2 (2026-12-01 15:40): the r1 appendix held only the callers on the failure paths; the pre-send review
found 16 called helpers undefined (write_json, Access, persist_raw_gains, cross_transaction, the journal and
desktop hand-off). Whole files remove the selection step that failed. Files not included are named with the
reason in the appendix header.
"""
import hashlib, re, sys
from pathlib import Path

T5 = Path(sys.argv[1])
PKG = T5 / 'cl286_noise_controls_execution/amendment04_revision11_candidate/amendment04'
FILES = [  # (relative name, expected sha256 from CANDIDATE_SHA256SUMS_RELEASE.txt)
    ('cl286_truth.py', 'eacdf27403bff7cb0b0f93ddb5e535b8c004d78b68ef01e7b92c4a6b15c22eed'),
    ('cl286_runtime.py', 'd1d5b71e9aebbbfdc7ca96468037a4a8d146549be2f681ddcf298e05c8d2396f'),
    ('cl286_controller.py', 'c8317837ad017df42ad2447b65a0910e89626ea6540982311881202cec0734af'),
    ('cl286_roles.py', '84085bbd13eadcb9ff911062c9f6d4e8566a3af6fe1e720d6bf5935fd0557aed'),
    ('vendor/wrap_cl168.py', '2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301'),
]
CONFIG_LINES = [(1, 14), (88, 135), (263, 270)]
CONFIG_SHA = '09ad3222f6368b73b1a391fbfbdb3ebfa2aca7752719d6adc2522d26448f5f03'

parts = ['# CL851 附录 A（r2，脚本生成，逐字抄录，不是审查方的叙述）', '',
         '收录：修订 11 候选的 cl286_truth.py、cl286_runtime.py、cl286_controller.py、cl286_roles.py、vendor/wrap_cl168.py 全文（逐行带原文件行号），config.json 的相关行，以及审查方为修订 12 提出的性质原文。',
         '未收录：cl286_analysis.py（统计汇总，不写盘、不记账）；cl286_preflight.py（正式访问路径只用到 assert_clean_environment，见 cl286_truth.py 第 1123-1124 行；预检本身不读标签）；vendor/cl168_cross.py（跨种子计算，由 wrap_cl168.py 调用，写入 DATA 下的 staging）；cl286_constructed.py（构造算例，正式访问不调用）。', '']
for name, want in FILES:
    path = PKG / name
    raw = path.read_bytes()
    assert hashlib.sha256(raw).hexdigest() == want, name
    lines = raw.decode('utf-8').split('\n')
    parts += [f'## {name}（{len(lines)} 行，SHA-256 {want}）', '', '```python']
    parts += [f'{n:5d}  {l}' for n, l in enumerate(lines, 1)]
    parts += ['```', '']
cfg = PKG / 'config.json'
assert hashlib.sha256(cfg.read_bytes()).hexdigest() == CONFIG_SHA
cl = cfg.read_text(encoding='utf-8').split('\n')
parts += [f'## config.json 相关行（SHA-256 {CONFIG_SHA}）', '', '```json']
for a, b in CONFIG_LINES:
    parts += [f'{n:5d}  {cl[n - 1]}' for n in range(a, b + 1)] + ['  ...']
parts += ['```', '']
disp = (T5 / 'cl849_cl286_revision12_capacity_resume/DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md').read_text(encoding='utf-8').split('\n')
start = next(i for i, l in enumerate(disp) if l.startswith('**要的性质'))
end = next(i for i, l in enumerate(disp) if l.startswith('## 3 '))
cases = [l for l in disp if l.startswith('- **F4')]
props = '\n'.join(disp[start:end]).rstrip() + '\n\n演练情形（241，合成真值，真实次序）：\n\n' + '\n'.join(cases)
props = re.sub(r'\s*\[(?:C|N)\d+\](?:\[(?:C|N)\d+\])*', '', props).replace('依据终审第 3 节与 CL848 第 2 节。', '')
parts += ['## 审查方为修订 12 提出的性质与演练情形（派发原文）', '', '```text', props, '```', '']
out = '\n'.join(parts)
target = T5 / 'cl851_cl286_fable_rev12/APPENDIX_A_CL851_r2.md'
assert not target.exists()
target.write_text(out, encoding='utf-8')
print(hashlib.sha256(target.read_bytes()).hexdigest(), len(parts))
