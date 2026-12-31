"""One local timing of the actual F0-29 menu step. No data or server inputs."""
import ast, hashlib, os, platform, sys, time
from pathlib import Path
from types import SimpleNamespace as NS
for k in ("OPENBLAS_NUM_THREADS","MKL_NUM_THREADS","OMP_NUM_THREADS"):
    os.environ[k]="1"
import numpy as np
T=Path(__file__).resolve().parents[2]
receipt=T/"cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/v12/SOFTWARE.tsv"
rows=[s.split("\t") for s in receipt.read_text(encoding="utf8").splitlines() if s.startswith("software\t")]
def exact(code, names, **deps):
    row,=[r for r in rows if r[2].endswith("/"+code+".py")]
    path=T/row[2]
    src=path.read_bytes()
    h=hashlib.sha256(src).hexdigest()
    print(code,"observed",h,"expected",row[3],flush=True)
    assert h==row[3]
    nodes=[]
    for n in ast.parse(src).body:
        k=n.name if isinstance(n,ast.FunctionDef) else n.targets[0].id if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) else None
        if k in names.split(): nodes.append(n)
    assert len(nodes)==len(names.split())
    g=dict(np=np,NS=NS,**deps)
    exec(compile(ast.Module(body=nodes,type_ignores=[]),str(path),"exec"),g)
    return NS(**{k:g[k] for k in names.split()})
C=exact("cl240_core","SCORE_FRAMES ade_mm gains")
P=exact("cl243_core","dhat best_first",C=C)
B=exact("cl253_core","ALPHAS_B LAM_GATED_B")
K=exact("cl259_core","ALPHAS LAM8 prior_stack pick_dhat window_realized",K5=B,P=P,C=C)
original=exact("fit_n_r3","menu",K=K)
print("PC single thread, no data",platform.system(),sys.version,np.__version__,"rng 3129")
rng=np.random.default_rng(3129)
for m,n in ((31,24),(930,24),(1860,12)):
    rows0=[NS(native=rng.normal(size=(30,2))*1200,delta=rng.normal(size=(m,30,2))*60) for i in range(n)]
    state=NS(rows=rows0,live=np.arange(n),donor=np.roll(np.arange(n),1))
    base={a:rng.normal(size=(n,30,2))*.02 for a in K.ALPHAS}
    r=rng.normal(size=(n,30,2))*.3
    t=time.perf_counter()
    u=time.process_time()
    got=original.menu(state,base,r)
    secs=time.perf_counter()-t
    cpu=time.process_time()-u
    shape=[c.j.shape for c in got]
    print("actions per side",m,"windows",n,"indices",shape,"expected",[(40,n)]*2,"wall",secs,"cpu",cpu,
          "s/window",secs/n,"illustration only: 15 folds x 3247 same-size windows, hours",secs*15*3247/(3600*n),flush=True)
    assert shape==[(40,n)]*2
