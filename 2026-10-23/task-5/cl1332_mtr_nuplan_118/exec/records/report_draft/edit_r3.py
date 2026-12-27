"""REPORT_DRAFT_r2.md -> REPORT_DRAFT_r3.md: named replacements, each must hit exactly once."""
from pathlib import Path
H = Path(__file__).resolve().parent
t = (H / 'REPORT_DRAFT_r2.md').read_text(encoding='utf-8')
R = [
 ('Action: run run118.py [C01]', 'Action: none'),
 ('写于 {{NOW}}。执行会话：Claude Code。', '写于 {{NOW}}。执行会话：Claude Code。服务器命令都经 `run118.py` 发出 [C01]。'),
 ('4. 08 的整套文件已备好', '4. @FULL_CONCLUSION@\n5. 08 的整套文件已备好'),
 ('- 正式账一小时读数约每秒 247 个动作，证书账约 @CERT_RATE@ 个 [N06]。', '- 全程平均：正式账每秒 @FORMAL_RATE@ 个动作，证书账每秒 @CERT_RATE@ 个 [C40][C41]。'),
 ('- 我在对话里报过两次偏早的完成时间', '- 12-23 本机每 90 分钟一次的读数循环在 13:46 那次之后中断，18:14 发现，换新记录名重挂；服务器上的账没有受影响 [C48][N07]。\n- 我在对话里报过两次偏早的完成时间'),
 ('M4 查的是我们自己的作业、脚本和传回的记录', 'M4 查的是这次发出的作业、启动脚本和传回的记录'),
]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
with open(H / 'REPORT_DRAFT_r3.md', 'x', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('OK', len(R))
