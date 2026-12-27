"""Every row of area C in the machine list is a member of exactly one entry of C.json."""
import json, sys, collections
F="native.py main.py three_r3.py three.py independent.py cl298_core.py cl240_core.py cl253_core.py items18_k31.py statistics_core.py analysis_core.py features.py features_v1.py common.py controls.py k6_cells.py k6_second.py".split()
rows=[l.split('\t') for l in open(sys.argv[1],encoding='utf-8').read().split('\n')[1:] if l]
mine=[(r[0]+':'+r[1],r[5]) for r in rows if r[0].startswith('fit29/') and r[0][6:] in F]
E=json.load(open(sys.argv[2],encoding='utf-8')); at=collections.defaultdict(list)
for e in E:
    for x in e['members']: at[x].append(e['id'])
print('rows',len(mine),'exactly one',sum(len(at[k])==1 for k,_ in mine),'foreign',[k for k in at if k not in dict(mine)])
for k,ran in mine:
    e=[x for x in E if x['id'] in at[k]][0]
    if (e['reached']=='after_open')!=('S' in ran): print('differs from the trace',k,ran,e['id'],e['reached'])
for e in E: print(e['id'],len(e['members']),e['reached'],e['kind'],e['main_state'],e['main_depends'][:3],e['label_free'][:2],e['ties'],e['members'][0])
