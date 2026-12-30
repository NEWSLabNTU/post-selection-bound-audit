"""NM source code locator. Static, named local engineering Python files only. No imports from them."""
import sys,ast,re,contextlib,hashlib,traceback
from pathlib import Path
W=Path(__file__).resolve().parent
T=W.parents[1]
files=[
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/build_dev_inputs.py",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/check_all.py",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/make_package.py",
 "cl829_mtr_formal_training_entry/exec/mtr_dev_input_20261212/tools/extract_files.py",
 "cl829_mtr_formal_training_entry/exec/mtr_policy31_20261212/tools/build_policy31_mtr.py",
 "cl829_mtr_formal_training_entry/exec/mtr_policy31_20261212/new/mtr_checks.py",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/formal_model_118.py",
 "cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/tools/make_118_inputs.py",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/ledger_4090_r2.py",
 "cl829_mtr_formal_training_entry/exec/eval_4090_production_20261212/tools/make_configs.py",
 "cl1332_mtr_nuplan_118/exec/score_gates/prep_local.py",
 "cl1332_mtr_nuplan_118/exec/score_gates/gate_evidence_mtr.py",
 "cl1332_mtr_nuplan_118/exec/score_gates/writeback_mtr_r2.py",
 "cl1332_mtr_nuplan_118/exec/score_gates/order_cases.py",
 "cl1332_mtr_nuplan_118/exec/score_gates/t124_mtr.py",
 "cl1332_mtr_nuplan_118/exec/score_gates/make_t3_list.py",
 "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py",
 "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/extract_schema.py",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/entry_i01.py",
 "cl1332_mtr_nuplan_118/run_dev08_118_pc01/entry_follow.py"
]
def sha(b):return hashlib.sha256(b).hexdigest()
def eq(n,a,b):
    print(n,'observed',a,'expected',b)
    if a!=b:raise ValueError(n)
def main():
    eq('prior',sha(Path(__file__).read_bytes()),sys.argv[1])
    for i,name in enumerate(files):
        p=T/name
        if p.is_symlink() or not p.is_file() or p.suffix!='.py':
            print('Unresolved public source',i);continue
        b=p.read_bytes()
        print('FILE',i,name,sha(b))
        lines=b.decode('utf-8-sig').splitlines()
        print('def',' '.join('%d:%s'%(j,r[1]) for j,l in enumerate(lines,1) if (r:=re.match(r'^\s*(?:def|class) ([a-zA-Z0-9_]+)',l))))
        for group,pattern in [
            ('history',r'\bhist\w*|valid\w*|yaw|veloc|ego|heading|speed|dist_|nearest|anchor|past|state\['),
            ('identity',r'order\w*|dev_keys|win\w*key|manifest|split|anchor|capture|record_|log_name|vehicle_day|car_day|vehday|date_|scene|history_only|window_list'),
            ('pool',r'candidate|n_action|act_keys|eligib\w*|retai[n]|swap|pool|replaceable|legal|keep_|repla[cy]|base_\w*|rank|slots?|list_A|top_k|exclud'),
            ('separate',r'future|label|sealed|join_truth|truth|heldout')]:
            idx=[j for j,l in enumerate(lines,1) if re.search(pattern,l,re.I)]
            print(group,len(idx),','.join(map(str,idx[:23])))
    eq('post',sha(Path(__file__).read_bytes()),sys.argv[1])
if __name__=='__main__':
    with (W/'records/source_names28d.txt').open('x',encoding='utf8') as f,contextlib.redirect_stdout(f),contextlib.redirect_stderr(f):
        try:main()
        except Exception:traceback.print_exc();sys.exit(1)
