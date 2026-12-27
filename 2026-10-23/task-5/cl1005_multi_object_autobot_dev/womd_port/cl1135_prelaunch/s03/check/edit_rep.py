p = 'check/make_report.py'
t = open(p, encoding='utf-8').read()
for a, b in [('**两棵树现在的整树摘要：**', '**两棵树现在的整树摘要**（前 8 位，全文在原始输出的所引行）：'), ('MetaDrive：`762449122ed7b5d10cd0fd6c3036ceb7ca9379a0c3a6c5369a4e1b6b66a31fc6`', 'MetaDrive：`76244912…`'), ('ScenarioNet：`eb566b417665829d9ebd7d5cd91a0cf79d4c6bfe3730243ba824f943bb8c1c06`', 'ScenarioNet：`eb566b41…`')]:
    assert t.count(a) == 1, a
    t = t.replace(a, b)
open(p, 'w', encoding='utf-8', newline='\n').write(t)
