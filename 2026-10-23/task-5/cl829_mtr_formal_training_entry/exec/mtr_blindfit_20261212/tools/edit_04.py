"""Write build_blindfit_mtr_r3.py from r2: the 31-slot fold counts (records/count_folds31_out.txt, two independent counts equal)."""
from pathlib import Path
d = Path(__file__).resolve().parent
t = (d / 'build_blindfit_mtr_r2.py').read_text(encoding='utf-8')
def sub(a, b):
    global t
    assert t.count(a) == 1, a
    t = t.replace(a, b)
sub('[[10, 47, 940, 685], [9, 34, 680, 592], [9, 27, 540, 475], [7, 23, 455, 441], [5, 15, 300, 262]]', '[[10, 47, 940, 466], [9, 34, 680, 454], [9, 27, 540, 378], [7, 23, 455, 385], [5, 15, 300, 232]]')
sub("""        ("        fd = '/home/thsxw/cl131/policy_pipeline_v1_0/features'\\n", "        fd = '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features'\\n"),\n""",
    """        ("        fd = '/home/thsxw/cl131/policy_pipeline_v1_0/features'\\n", "        fd = '/home/thsxw/cl788/wayformer_nuplan_policy31_bind_20261211/features'\\n"),\n"""
    """        ("        self.assertEqual([x[3] for x in c], [685, 592, 475, 441, 262])\\n", "        self.assertEqual([x[3] for x in c], [466, 454, 378, 385, 232])\\n"),\n""")
sub('"""Supersedes build_blindfit_mtr.py (records/NOTE_build_r1.txt).', '"""Supersedes build_blindfit_mtr_r2.py (31-slot fold counts) and build_blindfit_mtr.py (records/NOTE_build_r1.txt).')
out = d / 'build_blindfit_mtr_r3.py'
assert not out.exists()
out.write_bytes(t.encode('utf-8'))
