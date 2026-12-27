R='D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_s_donor/'
t=[l.rstrip('\n').split('\t') for l in open(R+'records/stops47/STOPS_FINAL.tsv',encoding='utf-8')]
h=t[0]; t=t[1:]
import collections
print('rows',len(t),'unique file+line',len({(r[0],r[1]) for r in t}),'files',len({r[0] for r in t}))
print(collections.Counter(r[h.index('entry')][0] for r in t), collections.Counter(len(r) for r in t))
print(collections.Counter(r[h.index('kind')] for r in t))
for x in ('C-05','C-10','C-18','B-22','D-04','D-10','E-17','E-18','E-20','E-33','E-44','E-47'):
    r=[r for r in t if r[h.index('entry')]==x][0]; print(x,r[0],r[1],r[4][:100],r[8],r[9],r[10:12])
