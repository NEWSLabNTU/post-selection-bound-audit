"""Local independent review of the delivered bytes; no remote execution."""
import ast,base64,hashlib,json,re
from pathlib import Path
T5=Path(__file__).resolve().parents[2]
P=T5/'cl829_mtr_formal_training_entry/exec/formal_training_241_20261202/evo_preparation'
E=T5/'cl829_mtr_formal_training_entry/exec'
def sha(b): return hashlib.sha256(b).hexdigest()
manifest=json.loads((P/'FINAL_BYTE_MANIFEST.json').read_bytes())
checked=[]
for name,row in manifest.items():
    raw=(P/name).read_bytes()
    assert len(raw)==row['bytes'] and sha(raw)==row['sha256'],name
    checked.append(name)
packet=json.loads((P/'CANDIDATE_INSTALL_PACKET.json').read_bytes())
for row in packet['files']:
    raw=base64.b64decode(row['base64'],validate=True)
    assert raw==(P/'candidates'/row['local']).read_bytes()
    assert sha(raw)==row['sha256'] and len(raw)==row['bytes']
stage=(P/'stage_evo_candidates.sh').read_text()
line=next(l for l in stage.splitlines() if l.startswith('rows='))
expression=ast.parse(line.split('=',1)[1],mode='eval').body
embedded=json.loads(base64.b64decode(ast.literal_eval(expression.args[0].args[0]),validate=True))
for row in embedded:
    raw=base64.b64decode(row['base64'],validate=True)
    assert raw==(P/row['name']).read_bytes() and sha(raw)==row['sha256']
diffs=json.loads((P/'CONFIG_STORAGE_DIFF.json').read_bytes())
summaries=[]
for item in diffs:
    seed=item['seed']
    old=json.loads((E/f'formal_preparation_241_20261202/observed/final/MTR_WOMD_S{seed}_FINAL.json').read_bytes())
    new=json.loads((P/f'candidates/MTR_WOMD_S{seed}_EVO_CANDIDATE.json').read_bytes())
    # Apply the supplied full leaf changes to the original, then compare the whole document.
    for change in item['changes']:
        keys=change['path'].strip('/').split('/')
        node=old
        for k in keys[:-1]: node=node[int(k)] if isinstance(node,list) else node[k]
        k=int(keys[-1]) if isinstance(node,list) else keys[-1]
        assert node[k]==change['before']
        node[k]=change['after']
        path=change['path']
        if path.startswith('/fields/train_roots/value/'):
            assert path.endswith(('/h5_dir','/train_data_path'))
            assert change['after']==change['before'].replace('/home/thsxw/cl722_supp06_20261129/products','/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products',1)
    assert old==new
    summaries.append({'seed':seed,'changes':len(item['changes']),'non_root_paths':[c['path'] for c in item['changes'] if not c['path'].startswith('/fields/train_roots/')]})
entry_changes=[]
for p in (P/'candidates/entry_evo').iterdir():
    if p.read_bytes()!=(E/'entry_womd_241_archive_r2'/p.name).read_bytes(): entry_changes.append(p.name)
assert entry_changes==['mtr_ordered_data.py'],entry_changes
raw=(E/'entry_womd_241_archive_r2/mtr_ordered_data.py').read_bytes()
assert raw.replace(b"/home/thsxw/cl722_supp06_20261129/products",b"/mnt/evo/thsxw/mtr_formal_241_evo_20261202/products")== (P/'candidates/entry_evo/mtr_ordered_data.py').read_bytes()
copy=json.loads((P/'MTR_INPUT_COPY_MANIFEST.json').read_bytes())
assert len(copy['files'])==200 and sum(r['bytes'] for r in copy['files'])==copy['total_bytes']
result={'manifest_files_verified':len(checked),'install_files_verified':len(packet['files']),'stage_files_verified':len(embedded),'entry_changes':entry_changes,'config_diffs':summaries,'copy_files':len(copy['files']),'copy_bytes':copy['total_bytes'],'proposal_sha256':sha((P/'PROPOSAL_CL829_EVO_MIGRATION_AND_CONTINUATION.md').read_bytes())}
out=Path(__file__).with_name('EVO_REVIEW_VERIFICATION.json')
out.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(out.read_text())
