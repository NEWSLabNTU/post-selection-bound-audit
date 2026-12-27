import sys, json
sys.path.insert(0, 'D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields')
import check_records38 as K
W = 'C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ff7_rev2/'
print(len(K.MARKS))
for g in ('g_top1', 'g_flat'):
    s = json.load(open(W + g + '/F_projection'))['document']['suppressed']
    print(g, len(s), [x for x in s if x not in K.MARKS][:20], 'values', sorted(set(s.values())))
print([x for x in sorted(K.MARKS) if 'companion' in x][:12])
