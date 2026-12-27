"""CL1294. PC administrative receipts only. No arrays or study directories. No project imports."""
import ast, csv, hashlib, json, re
from pathlib import Path
from datetime import datetime

D=Path(__file__).resolve().parent
T=D.parent
H=T/'cl1005_multi_object_autobot_dev/heldout_port'
O=T/'cl999_heldout_protected_build_prep/exec_build/cl999d'
def read(p):
    return p.read_text(encoding='utf-8-sig').splitlines()
def host(lines):
    return re.search(r'host=([\d.]+)',lines[-1]).group(1)
def write(name, rows):
    with (D/(name+'_CL1294.tsv')).open('x',encoding='utf-8',newline='') as f:
        w=csv.writer(f,delimiter='\t',lineterminator='\n')
        w.writerows(rows)
def capture(regex, lines):
    return re.search(regex,'\n'.join(lines)).group(1)
def dt(t):
    return datetime.strptime(t,'%Y-%m-%dT%H:%M:%S%z') if 'T' in t else datetime.fromisoformat(t)
h=read(H/'records/H1_READONLY.txt')
s=read(H/'records/P1_START.txt')
e=read(H/'records/P1_END.txt')
u=read(O/'records/st_main_11.txt')
q=json.loads((H/'records/SUMMARY_a1.json').read_text(encoding='utf-8-sig'))
m=read(O/'scripts/s4_241_main.sh')
cfg=read(H/'code/v1/make_config.py')
conf=read(H/'code/v1/ho_sandbox.sh')
assert host(s)==host(h)
pins={r.split()[1]:r.split()[0] for r in s[5:16]}
for file in ('make_config.py','ho_core.py','ho_common.py','ho_child.py','ho_prelabel.py','ho_sandbox.sh','cl1005_core.py'):
    assert hashlib.sha256((H/'code/v1'/file).read_bytes()).hexdigest()==pins[file],file
root=capture(r'^U=(.*)',[m[26]])
assert root in cfg[29] and root in conf[12]
env=capture(r'^ENVD=(.*)',[conf[11]])
assert env+'/bin/python' in m[25]
card=capture(r'CUDA_VISIBLE_DEVICES=(\d+)',[m[70]])
card2=capture(r"'gpu:(\d+)'",read(H/'code/v1/ho_common.py'))
b=int(capture(r"'batch_size': (\d+)",[cfg[29]]))
py=capture(r"'python': '([^']+)'",[cfg[24]])
np=capture(r"'numpy': '([^']+)'",[cfg[24]])
ks=ast.literal_eval(capture(r'(?m)^KS = (\([^\n#]+\))',read(H/'code/v1/cl1005_core.py')))
A=[['seed','arm','source','host','gpu_ordinal','reported_device','env_path','build','torch','cuda','cudnn','matmul','deterministic','batch_cap','placement','checkpoint_sha256','header_sha256_or_child_source_pin','PY_NP_config_only','evidence_ID_lines']]
R=[['seed','paper_quantity','treatment','comparator','role','environment_evidence','remedy','refs']]
Q=[['seed','Q1_windows','Q1_actions','bitwise_windows','max_abs_traj_m','max_abs_prob','top_changes','Q2_windows','Q2_acted_diff','Q2_actions_diff','Q2_outputs_diff','old_single_wall_seconds','labels_or_paired_A_W','refs']]
for i,(seed,ch) in enumerate(sorted(q['child'].items())):
    prefix,id0,payload=h[41+i].split(' ',2)
    assert prefix=='header' and id0==seed
    header=json.loads(payload)
    single=header['model']
    headerpin=h[10+4*i].split()[-1]
    assert headerpin in u[126+2*i] and h[11+4*i].split()[-1] in u[127+2*i]
    assert all(single[k]==v for k,v in ch.items())
    assert b==header['batch_size']
    old=f'C21:{11+i*4}-{13+i*4},{42+i},127 C23:{127+2*i}-{128+2*i} C24:26-27,71-74 C25:77-94 C30:40-55'
    new=f'C22:{4+9*i}-{12+9*i},32-55 C26:6-24 C27:5-6 C28:25-32 C29:82-93,111-132 C30:102-115 C31:163-175,206-219 C32:206-216 C33:12-13,39'
    ids=f'C22:{58+i*236}-{85+i*236} C23:{10+i*2}-{11+i*2}'
    z=q['systems'][seed];x=z['Q-1'];y=z['Q-2']
    Q.append([seed,*[x[k] for k in ('windows','actions','windows_bitwise','max_abs_traj_m','max_abs_prob','top1_changes')],
              *[y[k] for k in ('windows','acted_windows_differ','action_differs','output_differs')],
              int((dt(u[10+i*2][:19])-dt(u[9+i*2][:19])).total_seconds()),'not calculated',ids])
    for arm in ['S0','C-med','S','N6','H_1','Hp_1']+[f'{n}_{k}' for k in ks for n in ('S','DEL_random','H','Hp','DEL_true','DEL_donor')]:
        ispre=arm.startswith(('S_','DEL_random'))
        future=(not ispre and arm not in ('S0','C-med','S','N6','H_1','Hp_1'))
        if future:
            A.append([seed,arm,'future post-seal + old first action','241 target','0 target','unobserved',env+' intended',root+' intended',
                      'pending','pending','pending','highest required','pending',b,'per-window requested keys. CPU fallback separate',ch['checkpoint_sha256']+' intended',
                      'missing','pending','C03:160-212,329-339 C34:206-216 C35:90-103 C36:74-132'])
            continue
        a=ch if ispre else single
        packing='window, full menu, contiguous, tail unpadded'
        if ispre: packing=('no action C-med, one uses original, multi sorted distinct combo keys' if arm.startswith('S_') else 'random combination keys per window')
        A.append([seed,arm,'combo + old' if ispre else 'single ledger then CPU transforms if required',
             host(s) if ispre else host(h),card2 if ispre else card,a['device'],env,root,a['torch'],a['cuda'],a.get('cudnn','not in child receipt'),
             a['matmul_precision'],a['deterministic'],b,packing,a['checkpoint_sha256'],pins['ho_child.py'] if ispre else headerpin,
             py+'/'+np+' config' if ispre else 'not in HEADER',new if ispre else old])
    for treatment,comp,role in [('S','N6','registered reproduction + E (signed grouping only)'),('N6','C-med','registered reproduction')]:
        R.append([seed,treatment+' - '+comp,treatment,comp,role,'same ledger, action slots differ','M1','C03:129-156 C37:212-251 '+old])
    for k in ks:
        for base,role in [('N6','primary supplementary'),('S','increment, descriptive only'),('C-med','secondary')]:
            R.append([seed,f'S_{k} - {base}',f'S_{k}',base,role,'RED different placements, host + shared runtime fields agree, full identity not proven',
                      'M2','C03:129-156 C37:212-251 '+old+' '+new])
        R.append([seed,f'DEL_random_{k}',f'DEL_random_{k}','S0','descriptive','RED random vs single placement','M2','C03:160-212 '+old+' '+new])
        for n in ('H','Hp','DEL_true','DEL_donor'):
            R.append([seed,f'{n}_{k}',f'{n}_{k}','S0','descriptive','future child, cannot certify','M3','C03:160-212,329-339 C34:206-216 C35:90-103'])
        for n,t,z0 in [('donor ratio',f'Hp_{k}',f'H_{k}'),('ratio to single',f'H_{k}','H_1'),('donor gap',f'H_{k}',f'Hp_{k}')]:
            R.append([seed,n+' '+str(k),t,z0,'descriptive / conditional support','future child, cannot certify','M3','C03:194-212'])
    R.extend([[seed,n,t,base,'descriptive','same ledger' if rem=='M1' else 'future / pending',rem,'C03:160-212,329-339']
              for n,t,base,rem in [('H_1','H_1','S0','M1'),('Hp_1','Hp_1','S0','M1'),('donor ratio and gap 1','Hp_1','H_1','M1'),
               ('additive error per arm','real combination','sum single changes','M3'),('new forward rate / eligible window','child count','eligible windows','M3')]])
t=q['child_events']
assert t[0]['pid']==t[-1]['pid'] and t[-1]['returncode']==0
print('Observed three-system job wall s',sum(a[11] for a in Q[1:]),'child span s',int((dt(t[-1]['time'])-dt(t[0]['time'])).total_seconds()))
print('Sources C23:10-15 C22:32-52. No usage meter. Per-seed average derived via common days, no fourth pass.')
write('ARM',A);write('PAIRS',R);write('HISTORICAL',Q)
