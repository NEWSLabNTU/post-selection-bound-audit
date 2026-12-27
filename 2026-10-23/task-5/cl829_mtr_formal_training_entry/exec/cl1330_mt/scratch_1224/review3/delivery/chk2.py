from pathlib import Path
R=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt')
t=(R/'first_read_final/records/reviews_1224/wf_8e935fb0-6a8.jsonl').read_text('utf-8')
for w in ('same truth to the bit','DRAFT_DELIVERY'):
    i=-1
    while (i:=t.find(w,i+1))>=0: print('##',w,'line',t.count('\n',0,i)+1,'|',t[max(0,i-260):i+160].replace('\n',' '))
d=(R/'first_read_final/DRAFT_DELIVERY_20261224.md').read_text('utf-8').splitlines()
for n in (10,14,28,38,44,45,47,53,61,73,80,87,88,101,102,103,104,105,106,107,108,109,110,111,112,116,127,130,143,148,152,153,154,155,170,187): print(n,d[n-1][:420])
