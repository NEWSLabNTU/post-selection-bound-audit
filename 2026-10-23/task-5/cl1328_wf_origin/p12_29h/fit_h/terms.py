"""Read only the already pinned 81-member software package. Print referenced source
definitions and their static call graph. Never import, compile or execute those files."""
from pathlib import Path
import ast,base64,hashlib,io,json,re,zipfile
D=Path(__file__).resolve().parent
T=D.parents[2]
def compare(key,want,got):
    print(key,'expected',want,'observed',got,'MATCH' if want==got else 'HOLD',file=o,flush=True)
    if want!=got:raise SystemExit(2)
def allowed(s):
    return len(s)<340 and not re.search('/home/|/mnt/|credential|password|secret|private key|[a-z0-9+/]{90}|[0-9a-f]{27}',s,re.I)
def run():
    cold=(T/'cl1328_keyan10/wf/cpu28/inactive28.sh').read_bytes()
    compare('original software','7d25b56ae3a0da6c6955bec523323cea5781c0bbf08525e46ffd360930d82af2',hashlib.sha256(cold).hexdigest())
    with zipfile.ZipFile(io.BytesIO(base64.b64decode(cold.split(b"<<'STAGE24'")[1].splitlines()[1],validate=True))) as z:
        code=json.loads(z.read('wf24/WF21.json'))['code']
        tree=z.read('wf24/WF21_tree.zip')
    compare('members in software mapping',81,len(code))
    with zipfile.ZipFile(io.BytesIO(tree)) as z:
        chosen={'cl240_core':('speed_tier',),'cl243_core':('dhat','best_first','decile_cuts','stratum_p10','stratum_p3'),
          'cl244_core':('Ridge','corr_gain','select_lam_alpha','stratum_median'),
          'cl245_core':('lookup','grid_candidates','model_key','resid_key','all_keys'),
          'cl248_core':('gate_score','gated'),'cl253_core':('select_joint3','c_outer','cg_outer'),
          'cl259_core':('n6_fit','n6_lookup','n6_inner','n6_corr','gate_nan','prior_stack','pick_dhat',
                         'window_realized','first_donor','select_step','_kept','select_s'),
          'cl298_core':('score_menu','realize_menu'),'analysis_core':('correction_tables',),'native':('Grid','average')}
        for mod,names in chosen.items():
            path='wf16/readers39/'+mod+'.py'
            b=z.read(path)
            compare(mod,code[path],hashlib.sha256(b).hexdigest())
            rows=b.decode().splitlines()
            for item in ast.parse(b).body:
                if isinstance(item,(ast.FunctionDef,ast.ClassDef)) and item.name in names:
                    for i in range(item.lineno,item.end_lineno+1):
                        if allowed(rows[i-1]):print(mod,i,rows[i-1],file=o)
                if isinstance(item,ast.Assign) and any(getattr(t,'id','') in
                        ('DECILES','TIER_THRESHOLDS','ALPHAS_B','LAM_C_B','LAM_GATED_B','KAPPAS','LAM8') for t in item.targets):
                    print(mod,item.lineno,rows[item.lineno-1],file=o)
    print('RESULT: PASS',file=o)
if __name__=='__main__':
    with (D/'records/terms.txt').open('x',encoding='utf8',newline='\n') as o:run()
