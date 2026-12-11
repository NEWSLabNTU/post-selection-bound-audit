"""Apply only the reviewed mask-interface patch and record exact changed lines."""
import ast,difflib,hashlib,json
from pathlib import Path
P=Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
assert sha((P/'PROMPT_CL197_SUPPLEMENT_04.md').read_bytes())=='c313a5cf5940c89b93891632692f0a86ab90b9b2f44e1e520847460db96af390'
assert sha((P/'PROPOSED_SCORE_MASK_FIX_STOP03.patch').read_bytes())=='381a3f3fc4d00c1f789cbd95e8a3e8726bdbf6621df41ed2f89a3f8863a03a6a'
old=(P/'score_and_analyze.py').read_bytes()
assert sha(old)=='74f52184a17ec50ddc1a2c118cf0538223238c63a97dbd50271452fbe305d05c'
with (P/'score_and_analyze_STOP03.py').open('xb') as f:f.write(old)
with (P/'SHA256SUMS_CL197_STOP03.txt').open('xb') as f:f.write((P/'SHA256SUMS_CL197.txt').read_bytes())
text=old.decode('utf-8');nl='\r\n' if '\r\n' in text else '\n'
new=text.replace("        gt,mask=truth_native(meta['source_file'],seed,k)"+nl,
                 "        gt,mask=truth_native(meta['source_file'],seed,k)"+nl+"        m30=np.asarray(mask)[:30]"+nl)
new=new.replace("ES.ade(ref['cv'],np.asarray(gt,dtype=float),mask)","ES.ade(ref['cv'],np.asarray(gt,dtype=float),m30)")
new=new.replace("ES.multimodal_metrics(tr,pr,gt,mask)['top1_ade']","ES.multimodal_metrics(tr,pr,gt,m30)['top1_ade']")
diff=''.join(difflib.unified_diff(text.splitlines(keepends=True),new.splitlines(keepends=True),fromfile='a/score_and_analyze.py',tofile='b/score_and_analyze.py'))
assert diff.replace('\r\n','\n')==(P/'PROPOSED_SCORE_MASK_FIX_STOP03.patch').read_text(encoding='utf-8')
ast.parse(new)
(P/'score_and_analyze.py').write_bytes(new.encode('utf-8'))
before=text.splitlines();after=new.splitlines()
changes=[]
for name,old_index,new_index in [('m30',None,53),('cv',59,60),('order_ade',60,61)]:
    changes.append(dict(name=name,before_line=old_index,before=None if old_index is None else before[old_index-1],
                        after_line=new_index,after=after[new_index-1]))
calls=[]
for node in ast.walk(ast.parse(new)):
    if isinstance(node,ast.Call) and ast.unparse(node.func).startswith('ES.'):
        calls.append(dict(line=node.lineno,call=ast.unparse(node.func),source=after[node.lineno-1]))
assert sorted(c['call'] for c in calls)==['ES.RP.references','ES.ade','ES.multimodal_metrics']
record=dict(before_sha256=sha(old),after_sha256=sha(new.encode('utf-8')),changes=changes,direct_ES_calls=sorted(calls,key=lambda x:x['line']))
with (P/'SUPP04_INTERFACE_AUDIT.json').open('x',encoding='utf-8') as f:json.dump(record,f,indent=2,ensure_ascii=False)
print(json.dumps(record,indent=2,ensure_ascii=True))
