"""Raw PC administrative source evidence only. No source execution."""
from pathlib import Path
import ast
import difflib
import hashlib
import sys
base=Path(__file__).resolve().parent
paths={
 "7932": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/routes_q3.py",
  "de3662025f60d53da2c5fb579886b10e5972e873b047a5e166188cb6ba325bec"
 ],
 "8727": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/native_dev_q.py",
  "98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1"
 ],
 "8813": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/program/native_dev_p.py",
  "04383d93aa2924f201d492951fe4c1d8b8b3abe8a3350a919044f05f04558d45"
 ],
 "8816": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/parent30h.py",
  "8ac6ab434c74f0a8c22394a4baa033d6367736a33a19cbab2fc7e67f237b16fc"
 ],
 "8821": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/cl812_limits30h.py",
  "cdb9efccbbfa5bee809f76470e4b25767daafc88ce53d0581b7e4d2edeaef5df"
 ],
 "8822": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/host30h_l.py",
  "f4c221b80bc5eddd017c673183dcfea226b0bffd60ef27caa5cee843e93f2e28"
 ],
 "8823": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/parent30h_l.py",
  "7698bfdb5cddfc3e5250dd3994c5b8d5da27c4f6e6305254e49a1e23ebc2d1b4"
 ],
 "8824": [
  "cl_mainline_coord_resume_20261226/p09_reader_29h/edge_29h/29i/29n/next_n/cg_ready_o/joint_o/origin2/landing_o/junction_o/step_p/group_source_p/step_q/step_q2/step_q3/step_q4/step_q5/sw02_pc/step_q7/step_30b/step_30d/g/h/limits/PORT_LIMITS.txt",
  "d4dde5fee5d92cca1061354358e5d3d86ce923a5a76f3889f64660c5f8355868"
 ]
}
def raw(n):
    return (Path.cwd()/paths[str(n)][0]).read_text(encoding='utf8')
def source(n,f):
    body=raw(n)
    for node in ast.parse(body).body:
        if isinstance(node,(ast.ClassDef,ast.FunctionDef)) and node.name==f:
            print(n,node.lineno,f)
            print(ast.get_source_segment(body,node) if f!='Development' else body.splitlines()[node.lineno-1:node.lineno+4])
here=Path(__file__)
print('raw script pin',hashlib.sha256(here.read_bytes()).hexdigest(), 'pre',sys.argv[1])
for line in (base/'records/check.txt').read_text(encoding='utf-8-sig').splitlines():
    if '1 parameters boot06' in line:
        print(line)
for n,f in [(8816,'child_entry'),(7932,'child_fields'),(8727,'Development'),(8813,'Development')]:
    source(n,f)
for a,b in [(0,8822),(8816,8823)]:
    old=(base/'host30h.py').read_text('utf8') if not a else raw(a)
    print(''.join(difflib.unified_diff(old.splitlines(True),raw(b).splitlines(True),str(a),str(b),n=1)))
print('raw script after',hashlib.sha256(here.read_bytes()).hexdigest())
