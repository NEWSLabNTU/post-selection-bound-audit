"""A scratch copy of staged_r9.py whose digest also covers the six IDs and, for F, the past track. Only to try the proposed change."""
from pathlib import Path
src = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields/staged_r9.py').read_text('utf-8')
def sub(a, b):
    global src
    assert src.count(a) == 1, (src.count(a), a); src = src.replace(a, b)
sub("class Journal:\n", '''def mark(m,a,l,past):
    d=sha256(l.tobytes()+np.asarray(a.k,dtype='<i8').tobytes())
    if past:d.update(np.array(m.history['s0_obj_trajs'][0,:,:2],dtype=float).tobytes()+np.array(m.history['s0_obj_trajs_mask'][0],dtype=bool).tobytes())
    return d.digest()

class Journal:
''')
sub("self.sealed=False\n", "self.sealed=False\n        self.past=formal is None\n")
sub("self.seen.append(sha256(l.tobytes()).digest())", "self.seen.append(mark(m,a,l,self.past))")
sub("def repeat(h,stream,first,row):", "def repeat(h,stream,first,row,past=True):")
sub("need(sha256(np.column_stack((b.J,b.weighted,b.minimum)).tobytes()).digest()==first[i])", "need(mark(m,a,np.column_stack((b.J,b.weighted,b.minimum)),past)==first[i])")
sub("repeat(h,certificate,h.seen['C'],lambda i,m,a,y:c.add(a,y,i))", "repeat(h,certificate,h.seen['C'],lambda i,m,a,y:c.add(a,y,i),False)")
Path('fix/staged_r9.py').write_text(src, 'utf-8', newline='\n')
