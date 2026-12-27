"""Only existing admin receipts, source and supervisor notes. No labelled or prediction data.
A match is a candidate line, never evidence of a producer runtime by itself.
"""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'work'))
from base import *
from datetime import datetime
keys={'app/identity':r'\bpid\b|start_ticks|boot_id|driver_pid|worker_pid|command|predict_ledger|\.log |launch_ssh',
      'version/library':r'torch\.__version__|torch[= :"\t]+[12]\.|torch_version|cudnn.version|cudart|libtorch|libcuda|libcudnn|cupy|cublas|proc/.*/maps|cuda_runtime|loaded_(libraries|modules)|numpy_version|nvcc',
      'precision':r'tf32|matmul[_\.]|deterministic|benchmark[ =:]|autocast|float32_precision|cublas_workspace|\.half\(|set_default_dtype|allow_fp16|amp_enabled',
      'device/build clues':r'GPU-[\da-f]|cuda_visible|cuda:0|numpy_target|"numpy"|\.so\b|venv/bin|cuda_version|python_version'}
seen=set()
search=[('model','scope','kind','path','sha256','line_count',*keys)]
def scan(model,which,role,p):
    if p in seen:return
    seen.add(p)
    assert p.resolve().is_relative_to(T) and not re.search('truth|sealed|confirmation|\\.npz|\\.sqlite|secret',str(p.relative_to(T)),re.I)
    raw=lines(p)
    hits=[','.join(str(j) for j,x in enumerate(raw,1) if re.search(rx,x,re.I)) or '-' for rx in keys.values()]
    search.append((model,which,role,str(p),sha(p),len(raw),*hits))
    if hits[1:3]!=['-','-']:print('inspect:',p.name,hits[1:3])
a=cr/'dense07_concurrency'
b=cr/'dense08_ledger'
c=cr/'cl1118_inputs/receipts'
d=old/'cl1118_inputs'
for p in sorted((a/'records').glob('server_[01][0-9]_*.txt')):
    scan('DenseTNT','06/07','concurrent observation or separate readback',p)
for p in [a/'scripts/launch07.sh',a/'scripts/readback133.sh',identify('J11'),identify('J12'),identify('J16'),c/'run_ledger_08_root.sh',c/'supervise_08.sh']:
    scan('DenseTNT','06/07' if p in (a/'scripts/launch07.sh',a/'scripts/readback133.sh',identify('J11')) else '08','adapter or wrapper',p)
for p in [c/'launch_08.json',*sorted((b/'records').glob('*.log')),*sorted((b/'server_tmux_20261213').glob('observe08*.log')),identify('J17')]:
    scan('DenseTNT','08','launch/observer or readback',p)
for p in [cr/'readback_cl1092/outputs'/f'CHECK_READBACK{i}_FINAL_01.txt' for i in ('06','07')]:
    scan('DenseTNT','06/07','post-completion readback',p)
for f in ['NDP06_243_FORMAL_LAUNCH_RECEIPT_20261209.json','RELEASE_NDP07_243_FORMAL_20261210_READBACK.md']:
    scan('NDPNet',f[3:5] if f.startswith('NDP') else '07','formal launch',old/f)
for n in (6618,6620,6732):
    scan('NDPNet','07' if n==6732 else '06','formal launch/initial observation',T/f'cl131_post_seed2_tools/phase_b/ssh_log/{n}_10.4.42.243/stdout.txt')
for p in [d/'records/terminal.txt',d/'records/locate06.txt',*sorted((d/'records').glob('progress_*.txt')),identify('N21')]:
    scan('NDPNet','06/07/08','job evidence and pinned runtime search',p)
prod=list(csv.DictReader(doc('G08'),delimiter='\t'))
ends=[('host','seed','production_receipt_checked','ledger_digest','adapter_digest','launch_and_process_locator','launch_identity_limit','runtime_build','actual_precision','disposition')]
for i,l in enumerate(csv.DictReader(doc('D20'),delimiter='\t')):
    s=l['seed']
    p=identify('J%02d'%(8+i))
    r=json.loads(p.read_bytes())
    assert sha(p)==l['receipt_sha256']==sha(c/('receipt_'+s+'.json'))
    assert str(r['seed'])==s and r['prediction_sha256']==l['ledger_sha256'] and r['adapter_sha256']==l['adapter_sha256']==sha(identify('J11' if i<2 else 'J12'))
    assert r['checkpoint_sha256']==l['checkpoint_sha256']
    scan('DenseTNT',s,'digest-linked producer receipt',p)
    scan('DenseTNT',s,'second copy, same bytes',c/('receipt_'+s+'.json'))
    ref=['J13 L7–8; concurrent server_02,05,06,08,10,12–15','J14 L7; J15 L7–8; server_10,12–15','launch_08.json L1–end; J16 L14; J17 L10–17'][i]
    if i:
        a1=json.loads(row('J14',7)) if i==1 else json.loads((c/'launch_08.json').read_bytes())
        assert str(a1['seed'])==s and a1['pid'] and a1['boot'] and a1['start_ticks']
        if i==2:
            assert a1['entry_sha256']['predict_ledger_133.py']==r['adapter_sha256'] and a1['checkpoint_sha256']==r['checkpoint_sha256']
        ref+=' PID '+str(a1['pid'])+' ticks '+str(a1['start_ticks'])
    ends.append((133,s,sha(p),l['ledger_sha256'],l['adapter_sha256'],ref,
        'device/target/observer evidence only. readback process is separate','unproven','unproven','close historical search'))
counts=list(csv.DictReader(doc('N17'),delimiter='\t'))
matrix=[('seed','paper dependency','minimum_model_rows','hours_old_rate_proxy','strict_sensitivity_lo','strict_sensitivity_hi','boundary')]
for i,l in enumerate(csv.DictReader(doc('N08'),delimiter='\t')):
    s=l['seed']
    p=d/l['pc_directory']/'receipt.json'
    q=p.with_name('facts.json')
    f=json.loads(q.read_bytes())
    r=json.loads(p.read_bytes())
    j=2+5*i
    assert sha(p)==l['receipt_sha256']==f['receipt_sha256'] and l['log_sha256']==f['log_sha256']
    assert r['prediction_sha256']==l['sha256'] and r['checkpoint_sha256']==l['checkpoint_sha256']
    assert r['adapter_sha256']==l['adapter_sha256'] and str(r['seed'])==s
    assert all(h in row('N21',j+k) for k,h in enumerate((l['log_sha256'],l['adapter_sha256'],sha(p))))
    assert row('N21',j+3).endswith('version records []') and row('N21',j+4).endswith('runtime keys []')
    for path,what in [(p,'producer receipt'),(q,'terminal provenance'),(identify('N'+str(18+i)),'formal wrapper')]:
        scan('NDPNet',s,what,path)
    ends.append((243,s,sha(p),l['sha256'],l['adapter_sha256'],f"N08 L{i+2} N21 L{j}–{j+4} N{18+i} N31 L{i+2}",
        'same log, adapter and receipt pinned; later replay excluded','unproven','unproven','close historical search'))
    hrs=(datetime.fromisoformat(l['exit_mtime'][:19])-datetime.fromisoformat(l['log_birth'][:19])).total_seconds()/3600
    assert abs(hrs-float(counts[i]['old_proxy_hours']))<0.00001
    low,high=map(float,row('N17',13).split('\t')[3:5])
    def est(name,n,note):
        h=hrs*n/int(l['rows'])
        matrix.append((s,name,n,*['%.5f'%q for q in (h,h*low,h*high)],note))
    est('history, CV only, group, fold',0,'CPU only. No inference. Actual CPU time unknown.')
    est('S0, both F0, gate, W4, evaluation E10, W3 evaluation side',5858,'includes 6 modes. Logical dependency only, same S0 pool, not partial T1.')
    est('W2/W1 incremental R after S0',2996460,'actual menu. Combining old R with new S0 cannot establish single environment.')
    est('S0+R: W2/W1 lower bound',5858+2996460,'inclusive, not an authorized ledger shape')
    est('add D+O',148468*2,'increment, do not add to full total')
    est('complete registered ledger, E9 and all non-noise readings',3299254,'inclusive, conditional replay only; retain old ledger now')
    matrix.append((s,'C-train and training E10',36854,'~0.354','unknown','unknown','63.7 min / 3 / 60 equal split only, other host 118; identity not repaired by a new table alone'))
assert 5858+2996460+148468*2==3299254 and '2996460' in row('N12',2)
table('womd/SEARCH.tsv',search)
table('womd/ENDS.tsv',ends)
table('womd/NEED.tsv',matrix)
print('records',len(seen),sum(r[0]=='DenseTNT' for r in search),sum(r[0]=='NDPNet' for r in search))
for l in matrix[1:]:
    if l[2] in (5858,3002318,3299254):print(*l[:6])
