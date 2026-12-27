"""Aggregate administrative receipts only. No model, cache, arrays or label access."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
from datetime import datetime
import platform
def check(k,a,b):
    print(k, 'observed',a,'expected',b)
    if a!=b: raise ValueError(k)
print(platform.python_version(), 'python -B autobot/coverage.py')
q=json.loads(identify('A22').read_bytes())
old=doc('A23')
new=doc('A21')
# Verify the embedded end-of-job administrative summary also agrees.
last=doc('A27')
start=next(i for i,s in enumerate(last) if 'all_checks_pass' in s)-1
check('summary vs terminal',json.JSONDecoder().raw_decode('\n'.join(last[start:]))[0]==q,True)
check('prior prelabel scope',(q['label_access'],q['all_checks_pass'],q['child_failures']),('none',True,0))
for k in ['A29','A30','A31','A32','A33','A40','Q02','A28']:
    p=identify(k)
    check(k,sha(p),next(x.split()[0] for x in doc('A26')[5:16] if x.split()[-1]==p.name))
def dt(s):return datetime.fromisoformat(s[:19])
sysrows=[['system','windows','replaceable','full_single_rows','S_acted','Q1_windows','Q1_full_rows','k2_multi','k3_multi','k5_multi','multi_occurrences','unique2','new3','new4or5','unique_multi','reused_prefixes','combo_batches','random_delete_rows','bad_wiring_rows_implied','all_prelabel_rows','single_wall_s','mixed_pool_wall_s','evidence']]
env=[['system','arm','time_source','reported device','actual checkpoint','epoch','torch','cuda_build','cuDNN_reported','precision','deterministic_field','batch_ceiling','anchors','not_measured','source']]
ks=[['system','k','no_action','single_reuse','len2','len3','len4','len5','distinct_additional','total_acted','diff_from_S','source']]
for j,(seed,z) in enumerate(sorted(q['systems'].items())):
    a=127+j*2; b=11+4*j; c=42+j
    for t in (0,1):
        check('ledger/header '+seed+' '+str(t),new[b-1+t].split()[-1] in old[a-1+t],True)
    n,w=map(int,re.search(r'rows (\d+); actions (\d+);',old[a-1]).groups())
    check('ledger window count',n,z['Q-2']['windows'])
    check('independent action count',json.loads(old[96+13*j])['actions'],w)
    s=json.loads(new[c-1].split(' ',2)[2])
    single=s['model']; child=q['child'][seed]
    check('reported identity fields '+seed,child,{k:single[k] for k in child})
    pair=(('single',single,'A23:10–15','six paths + scores, 60 frames per path','A21:'+str(c)+' A23:'+str(a)+' A24:69–74 A25:77–99'),
          ('combination',child,'A22:32–53','chosen Top-1 xy30, picks/gains and output, no full-score anchor','A22:'+str(4+9*j)+'–'+str(12+9*j)+' A29:88–95,107–134 A31:193–236'))
    for name,x,time,anchor,ref in pair:
        env.append([seed,name,time,x['device'],x['checkpoint_sha256'],x['epoch_completed'],x['torch'],x['cuda'],x.get('cudnn','unreported'),x['matmul_precision'],x['deterministic'],s['batch_size'] if name=='single' else '128 configured',anchor,'PID→UUID, actual shared objects, both TF32 flags',ref])
    ss=z['S_k']; r=z['replaceable_windows']; single_time=int((dt(old[10+2*j])-dt(old[9+2*j])).total_seconds())
    total=cnt=0; add=[]; off=236*j
    for k,orig in [(2,146),(3,189),(5,233)]:
        rec=ss[str(k)]; hist=[rec['swaps_used'].get(str(t),0) for t in range(1,6)]
        check('k'+str(k)+' acted',sum(hist),rec['acted_windows'])
        m=rec['two_or_more_swaps']['windows']
        check('multi',sum(hist[1:]),m)
        # Same greedy chain, strict improvement and last gain carried forward.
        # A shorter chain contributes a repeat iff an earlier requested k saw that length.
        x=sum(hist[{2:1,3:2,5:3}[k]:])
        add.append(x);total+=m;cnt+=x
        ks.append([seed,k,n-sum(hist),*hist,x,sum(hist),rec['windows_output_differs_from_S'],f'A22:{orig+off}–{orig+off+43} A30:99–115 A40:96–106,137–170'])
    check('reused prefix count',total-cnt,ss['3']['swaps_used']['2']+ss['5']['swaps_used']['2']+ss['5']['swaps_used']['3'])
    q1=z['Q-1'];check('same-menu windows',q1['windows_bitwise'],q1['windows'])
    bad=z['forward']['forwards']-q1['actions']-3*r-cnt
    sysrows.append([seed,n,r,w,z['Q-2']['acted'],q1['windows'],q1['actions'],*[ss[str(k)]['two_or_more_swaps']['windows'] for k in [2,3,5]],total,*add,cnt,total-cnt,m,3*r,bad,z['forward']['forwards'],single_time,z['forward']['seconds'],f'A23:{a}–{a+1} A22:{58+off}–{291+off} A31:147–200 Q02:184'])
def sumrow(rows):
    rows.append(['sum']+[round(sum(c),3) for c in list(zip(*rows[1:]))[1:-1]]+['system-window or system-action counts, not independent cases'])
sumrow(sysrows)
_,n,r,w,act,qw,qa,x2,x3,x5,total,a,b,c,u,dup,calls,rd,bad,mix,sw,mw,_=sysrows[-1]
print('sum',sysrows[-1])
write_table('autobot/SCALE.tsv',sysrows);write_table('autobot/ARMS.tsv',ks);write_table('autobot/ENVIRONMENT.tsv',env)
t=q['child_events'];span=(dt(t[-1]['time'])-dt(t[0]['time'])).total_seconds()
print('old single seconds',sw,'old child elapsed',span,'non-pool s',span-mw,'old sum h',(sw+span)/3600)
print('uniform calls',w+u,'never-observed additional combo upper',3*r,'single s per 1k',sw*1000/w,'mixed pool s per 1k',mw*1000/mix)
# The old mixed timer does not isolate combo cost. Scenarios are sensitivity to an unknown seconds/call.
cost=[['scenario','unified_B1_ms_per_call_assumed','old_layout_full_single_h_proxy','combo_old_layout_h_proxy','unified_old_keys_h','max_extra_U_h','sum_old_keys_h','sum_max_extra_h','scope']]
for ms in (1,5,10,20,40):
    o=sw/3600
    d=(w+u)*ms/3.6e6
    extra=3*r*ms/3.6e6
    # Split by actual original-layout combo batches. Choose independent time parameter, use below only for sensitivity.
    for cm in (10,40):
        co=calls*cm/3.6e6
        cost.append([f'original combo {cm} ms per window',ms,*[round(x,5) for x in (o,co,d,extra,o+co+d,o+co+d+extra)],'scenarios, not forecast. Add nonoverlapping setup, additional I/O, scoring-free policy and comparison wall while holding GPU'])
write_table('autobot/GPU_SCENARIOS.tsv',cost)
# Local receipt search is limited to administrative text. Exclude sealed products, H5, arrays, case IDs and job arguments.
files=[identify('A21').parent/f for f in ['H1_READONLY.txt','H2_BINDINGS.txt','H3_PATHS.txt','P1_START.txt','P1_WAIT1.txt','P1_WAIT2.txt','P1_END.txt','SUMMARY_a1.json','SUMMARY_READ.txt']]
files+=[identify('A23').parent/f for f in ['s4_241_main_console.txt']+[f'st_main_{i:02d}.txt' for i in range(1,12)]]
out=[['receipt','sha256','line count','GPU_uuid_lines','device_name_lines','device_ordinals_or_capacity_lines','lib_path_or_maps_lines','cuda_torch_cudnn_lines','tf32_lines']]
for p in files:
    ll=lines(p)
    def hit(regex):
        rows=[i for i,l in enumerate(ll,1) if re.search(regex,l,re.I)]
        return ','.join(map(str,rows)) or '-'
    out.append([p.relative_to(T),sha(p),len(ll),*[hit(pat) for pat in (r'GPU-[0-9a-f]{8}-',r'GeForce|NVIDIA (?:A|H)\d+|RTX\s?\d+',r'gpu0|cuda:0|MiB|CUDA_VISIBLE_DEVICES',r'/proc/\S+/maps|lib(?:cuda|cudnn|torch|cublas|nccl)[^ ]*\.so',r'cuda|torch|cudnn',r'tf32')]])
write_table('autobot/RECEIPT_SEARCH.tsv',out)
print('scope',len(files),'receipt matches (files)',[sum(x!='-' for x in c) for c in list(zip(*out[1:]))[3:]])
