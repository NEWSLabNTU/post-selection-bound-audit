import sys,json,hashlib,tarfile,datetime,difflib,ast
from pathlib import Path
sys.dont_write_bytecode=True
r=Path(r'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\outputs\matching_subset_v1\server')
p=r/'protocol/registration_v9_subset.md'; t=p.read_text(encoding='utf8')
t=t.replace('   - 顺序：分组规则、列表与列取值规则已定（第四节第 2 条）。预计数运行先核对全部目标窗口的排序与截断边界，再按冻结的规则算定尺度与阈值并记录 SHA256，然后才对欧氏卡尺 ℓ、拆分比例 s 与使用上限 u 的预登记阶梯做匹配预计数，检查覆盖与平衡（只用决策时可见的特征与计数）；','   - 已完成次序（历史，不重做）：分组与列取值规则确定后，matching_precount_v1 已核对排序、时间与几何约定，计算并哈希尺度阈值，然后完成全部阶梯的输入计数和平衡；')
t=t.replace('主口径（recording 等权，草案）','主口径（recording 等权，已定）')
if '本节第2–5条为后续前向协议' not in t:
    t=t.replace('## 七、核验、正式运行与计数\n\n','## 七、核验、正式运行与计数\n\n本节第2–5条为后续前向协议的保留框架，本次CPU不执行。实际主/互换计数须以本次G填入；旧全覆盖上限与耗时不作为当前预算，未经分析代码及完整前向协议冻结不得开始前向。\n\n')
p.write_text(t,encoding='utf8',newline='\n')
old=(r/'protocol/registration_v8_original.md').read_text(encoding='utf-8-sig')
(r/'protocol/registration_v8_to_v9.diff').write_text(''.join(difflib.unified_diff(old.splitlines(True),t.splitlines(True),fromfile='registration_v8_original.md',tofile='registration_v9_subset.md')),encoding='utf8',newline='\n')
for p in r.glob('code/*.py'): ast.parse(p.read_text(encoding='utf8'),filename=str(p))
assert 'R1/R2 不采用' in t and '配对数 ≥ 30' in t and '≤0.1' in t
assert '0.1' in (r/'reference/sF_precount.py').read_text()
assert not (r/'PROTOCOL_FREEZE.json').exists()
files=sorted(p for p in r.rglob('*') if p.is_file())
H={p.relative_to(r).as_posix():hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
(r/'PROTOCOL_FREEZE.json').write_text(json.dumps(dict(utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),setting=dict(l=3,s='1/2',u=3),scope='CPU-only, complete scalar rejudgment and G; no forward/no outcomes',self_review='syntax, preserved original calipers/gates, guarded inputs, all-candidate scalar loop, independent assignment, rowwise input/table assertions',files=H),ensure_ascii=False,indent=2),encoding='utf8')
archive=Path(r'C:\Users\12254\Documents\Codex\2026-10-14\zhe-g\work\matching_subset_v1_upload.tar.gz')
assert not archive.exists()
with tarfile.open(archive,'w:gz') as tar:
    for p in sorted(r.rglob('*')): tar.add(p,arcname=p.relative_to(r).as_posix(),recursive=False)
print('PACKAGE',archive,archive.stat().st_size)
print('REG',H['protocol/registration_v9_subset.md'])
print('PROMPT',H['protocol/matching_subset_v1_cpu_prompt.txt'])
print('CODE',H['code/subset.py'])
