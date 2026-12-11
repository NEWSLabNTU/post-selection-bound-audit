from pathlib import Path
import hashlib,json
p=Path('/root/autodl-tmp/time_source_audit_v1')
names=['审计报告.md','时间与来源对照表.md','目录全量复算.md','训练来源与划分.md','候选影响面计数.md','AutoBot导入依赖.md']
d={n:hashlib.sha256((p/n).read_bytes()).hexdigest() for n in names}
(p/'REPORT_HASHES.json').write_text(json.dumps(d,ensure_ascii=False,indent=2))
print('REPORTS_HASHED',len(d))
