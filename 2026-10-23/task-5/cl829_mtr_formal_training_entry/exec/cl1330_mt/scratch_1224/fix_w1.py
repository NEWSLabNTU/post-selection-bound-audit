from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_final/WATCH_MTR_WOMD_FIRST_READ_20261224.md'); t=p.read_text('utf-8')
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
put('包括 07、08。\n\n第一次','包括 07、08 [C11]。\n\n另外先建好备用目录 `/mnt/evo/thsxw/mtr_womd_first_read_1_spare`，权限 0700。\n\n第一次')
put('同一处回过两次还缺，就先报负责人，不再接着回|','同一处回过两次还缺，就先报负责人，不再接着回（后半句是我加的，每回一次都要再读一遍账本）|')
p.write_text(t,'utf-8',newline='\n')
