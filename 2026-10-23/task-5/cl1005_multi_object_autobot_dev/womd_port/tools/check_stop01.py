import hashlib, json, re
d=json.load(open('results/DIAG_v3_r2.json')); f=json.load(open('results/FREE_v3.json'))
for s,v in d['seeds'].items():
    print(s, v['layout_scenes'], json.dumps(v['layout']), 'top1 path', [round(x,4) for x in v['scene_max_top1_path_mean_shift_mm']], 'over', v['scenes_over_1mm'])
    print('   free', f['seeds'][s]['max_abs_xy_m'], f['seeds'][s]['scenes_over_tol'], f['seeds'][s]['single_actions'], f['seeds'][s]['max_abs_prob'])
t=open('STOP_CL1020_29_01.md',encoding='utf-8').read()
print('FFFD' , '\ufffd' in t, f['forwards'], f['wall_seconds'], f['forwards_per_second'])
for p,n in (('deploy_womd_v3.tar','f8dea32c'),('results/FREE_v3.json','d08d85cb'),('results/chain_v3.log','29d45544'),('results/DIAG_v3_r2.json','a9eb2b0b'),('diag/diag_layout_r2.py','8ebd2728')):
    h=hashlib.sha256(open(p,'rb').read()).hexdigest(); print(p, h[:8]==n, h in t)
print('STOP sha', hashlib.sha256(t.encode('utf-8')).hexdigest(), hashlib.sha256(open('STOP_CL1020_29_01.md','rb').read()).hexdigest())
