
from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
import ast, csv
d=Path('cl1314_wf_preO_dot')
selected=list(csv.DictReader((d/'SELECTED.tsv').read_text(encoding='utf-8').splitlines(),delimiter='\t'))
def update(out,changes,src=None):
    f=d/out
    contents=((Path(src) if src else f)).read_text(encoding='utf-8')
    for a,b in changes:
        assert contents.count(a)==1,(out,a)
        contents=contents.replace(a,b,1)
    ast.parse(contents,feature_version=(3,9))
    f.write_bytes(contents.encode())
    if src:
        selected.append(dict(source=src,source_sha256=sha256(Path(src).read_bytes()).hexdigest(),candidate=out))
update('use.py',[
 ("r.eligibility==(r.ids,9)","r.eligibility is None"),
 ("# validated upstream by r2.wf_roster with the pinned native exception matcher.",
  "# validated structurally upstream with the pinned native exception matcher. Actual\n    # future eligibility is established inside the separately reserved iterator.")],
 'cl1314_keyan10/r2/use.py')
update('native_provider.py',[
 ("        census.finish(lambda rec:self.a.keep_private_eligibility_once(seed,self.obj,rec))",
  "        self.eligibility=census.finish(lambda rec:self.a.keep_private_eligibility_once(seed,self.obj,rec))")])
update('adapter.py',[
 ("        need(count==5867 and len(ys)==5858)","        need(count==5867 and len(ys)==5858 and provider.eligibility['passed'] is True)\n        self.eligibility=provider.eligibility")])
update('parent.py',[
 ("        self.state='closed'\n        # Keep", 
  "        original=self.sources[1]\n        need(original.state=='exhausted' and original.eligibility['passed'] is True)\n        need(self.issuer.check_seed_eligibility_receipt(s,original,self.sources[0]) is True)\n        self.state='closed'\n        # Keep"),
 ("    parts=[];workers={};frozen={};gates={};arms={}",
  "    need(issuer.check_all_seed_eligibility_receipts(SEEDS,roster) is True)\n    parts=[];workers={};frozen={};gates={};arms={}")])
with (d/'SELECTED.tsv').open('w',encoding='utf-8',newline='\n') as f:
    f.write('source\tsource_sha256\tcandidate\tcandidate_sha256\n')
    for row in selected:
        p=d/row['candidate']
        f.write(f"{row['source']}\t{row['source_sha256']}\t{row['candidate']}\t{sha256(p.read_bytes()).hexdigest()}\n")
with (d/'CHAIN.diff').open('w',encoding='utf-8',newline='\n') as f:
    for row in selected:
        if row['source']=='-': continue
        p=Path(row['source'])
        f.writelines(unified_diff(p.read_text(encoding='utf-8').splitlines(keepends=True),
            (d/row['candidate']).read_text(encoding='utf-8').splitlines(keepends=True),
            fromfile=row['source'],tofile=row['candidate']))
