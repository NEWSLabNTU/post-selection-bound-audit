"""Local artifact generation only; no remote execution or authorization."""
import difflib
import hashlib
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
EXCLUDE={'FILES.json','FINAL.diff','HANDOFF.txt','DELIVERY_SHA256.json'}
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
    files={p.name:digest(p) for p in sorted(ROOT.iterdir()) if p.is_file() and p.name not in EXCLUDE}
    (ROOT/'FILES.json').write_text(json.dumps({'schema':'h5-candidate-files-v1','files':files},sort_keys=True,indent=2)+'\n',encoding='ascii')
    old=ROOT.with_name('autobot_native_baseline_h5_candidate_v0_1');parts=[]
    for name in files:
        target=ROOT/name;source=old/name
        before=source.read_text(encoding='utf-8').splitlines(keepends=True) if source.exists() else []
        parts.extend(difflib.unified_diff(before,target.read_text(encoding='utf-8').splitlines(keepends=True),
                     fromfile='v0_1/'+name if source.exists() else '/dev/null',tofile='v0_2/'+name))
    (ROOT/'FINAL.diff').write_text(''.join(parts),encoding='utf-8')
    print(json.dumps({'manifest_sha256':digest(ROOT/'FILES.json'),'plan_sha256':digest(ROOT/'PLAN_CANDIDATE.json'),
                      'diff_sha256':digest(ROOT/'FINAL.diff'),'file_count':len(files)}))
if __name__=='__main__':main()
