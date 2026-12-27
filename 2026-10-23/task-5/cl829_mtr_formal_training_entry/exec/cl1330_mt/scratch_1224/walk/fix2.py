import sys
from pathlib import Path
p = Path('evi_body.md')
t = p.read_text('utf-8')
for a, b in [
 ("decision42.py | def record(out,z,scored):}}", "decision42.py | def record(out, z, box):}}"),
 ("staged_r11.py | tables=compare(f,c,draws,None) ## 1}}", "staged_r11.py | tables[s]=compare(f,c,draws,None)}}"),
 ("staged_r11.py | def row(self,m,a,y,o,cv ## 1}}", "staged_r11.py | def row(self,m,a,y,order,cv_mm,selected=None,locked=None):}}"),
 ("staged_r11.py | give back the ## 1}}", "staged_r11.py | back the whole future of a window}}"),
 ("我建议多存一列：登记页是签过的，这一列读完就没有了，而改动只有几行；代价是重跑本机的测试和 241 的 60 窗", "我建议多存一列：登记页是签过的，这一列读完就没有了，而改动是两行（存的一行，验收认名字的一行）；代价是重跑本机的测试和 241 的 60 窗，草稿换两个程序摘要"),
]:
    n = t.count(a); print('observed', n, 'expected 1 |', a[:50])
    if n != 1: sys.exit(1)
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
