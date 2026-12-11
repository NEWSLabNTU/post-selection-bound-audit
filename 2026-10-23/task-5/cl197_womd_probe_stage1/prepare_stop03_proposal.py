"""Prepare an unapplied interface-only patch; never execute WOMD scoring."""
import difflib,hashlib
from pathlib import Path
p=Path(__file__).resolve().parent
source=p/'score_and_analyze.py';old=source.read_text(encoding='utf-8')
assert hashlib.sha256(source.read_bytes()).hexdigest()=='74f52184a17ec50ddc1a2c118cf0538223238c63a97dbd50271452fbe305d05c'
new=old.replace("        gt,mask=truth_native(meta['source_file'],seed,k)\n",
                "        gt,mask=truth_native(meta['source_file'],seed,k)\n        m30=np.asarray(mask)[:30]\n")
new=new.replace("ES.ade(ref['cv'],np.asarray(gt,dtype=float),mask)","ES.ade(ref['cv'],np.asarray(gt,dtype=float),m30)")
new=new.replace("ES.multimodal_metrics(tr,pr,gt,mask)['top1_ade']","ES.multimodal_metrics(tr,pr,gt,m30)['top1_ade']")
assert new!=old
patch=''.join(difflib.unified_diff(old.splitlines(keepends=True),new.splitlines(keepends=True),
    fromfile='a/score_and_analyze.py',tofile='b/score_and_analyze.py'))
with (p/'PROPOSED_SCORE_MASK_FIX_STOP03.patch').open('x',encoding='utf-8',newline='\n') as f:f.write(patch)
print('Unapplied patch prepared; active source is unchanged.')
