from pathlib import Path
p=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/c_drive/template_delete.py'); t=p.read_text('utf-8')
def ch(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
ch("  7  Something in use is tried again for some seconds; if it is still in use it stays, is named, and the rest goes.\n",
   "  7  Something in use is tried again for some seconds; if it is still in use it stays, is named, and the rest goes. If it is a folder that cannot even be listed when its entry is counted\n     once more, that whole entry stays and is named, and the next one follows.\n")
p.write_text(t,'utf-8',newline='\n')
