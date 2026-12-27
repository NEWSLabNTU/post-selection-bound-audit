from pathlib import Path
p = Path('total_1225/DRAFT_REPORT.md'); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
s = s.replace('[C08]。今天把', '[C08]。这次把'); print([x[:160] for x in s.split('\n') if '今天' in x])
p.write_bytes(s.encode('utf-8'))
p = Path('total_1225/DRAFT_WALK_r2.md'); s = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
assert s.count('今天都在 241 上') == 1; s = s.replace('今天都在 241 上', '现在都在 241 上'); print([x[:160] for x in s.split('\n') if '今天' in x])
p.write_bytes(s.encode('utf-8'))
