"""Label-only fixes after GATE_RUN_01 (two flags). Every replacement must hit the stated number of times."""
import shutil
f = 'REPORT_CL1121_GPU_OCCUPANCY_241.md'
shutil.copyfile(f, 'DRAFT_r1_refused.md')
t = open(f, encoding='utf-8', newline='').read()
H = '77d297ad3311e13f7a9fa2f9f455c55e4f416407a1df1e2421b3816c19589a72'
for old, new, n in (
    ('[C04][N02]', '[C04]', 2),
    ('N02 | nonvalue | 4.4 | 已交付记录里的实测显存，见 C04\n', '', 1),
    ('params_02_positive.json ' + H + '\n```', 'params_02_positive.json 77d297ad3311（参数文件摘要，此处只写前 12 位）\n```', 1),
    ('上面最后一串是那个任务自己的参数文件摘要，照命令行抄录，我没有核对 [N01]。',
     '最后一串是那个任务自己的参数文件摘要，64 位全文在 `READ_02.txt`，我没有核对它 [C20]。', 1)):
    assert t.count(old) == n, (old, t.count(old))
    t = t.replace(old, new)
open(f, 'w', encoding='utf-8', newline='').write(t)
print('labels fixed')
