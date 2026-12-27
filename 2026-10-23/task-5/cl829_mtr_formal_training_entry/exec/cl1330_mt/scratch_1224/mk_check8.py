from pathlib import Path
N=Path(__file__).resolve().parent; s=(N/'final_check_draft/check_a.py').read_text('utf-8')
a="    d['science_lock'] = dict("; assert s.count(a)==1
s=s.replace(a,"    d['science']['tolerance'] = [1e-7, 1e-10]             # the two fields left open by the unit of the N6 threshold: the dispatched values as a try\n"+a)
s=s.replace('with its six open fields filled','with its eight open fields filled')
(N.parent/'first_read_final/rehearsal/draft_check42.py').write_text('"""Made by the session that checked the delivery (final_check_draft/check_a.py), with the two tolerance fields added."""\n'+s,'utf-8',newline='\n')
