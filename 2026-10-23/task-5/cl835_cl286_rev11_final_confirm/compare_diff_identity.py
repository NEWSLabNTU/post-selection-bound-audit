from verify_inputs import HERE, REC, ROOT, tree, sha, read
from pathlib import Path
import difflib
import json

folder=tree(11).parent
name='tests/test_exit_evidence_revision11.py'
source=read(tree(11)/name)
expected=''.join(difflib.unified_diff(read(tree(10)/'cl286_truth.py').splitlines(True),read(tree(11)/'cl286_truth.py').splitlines(True),'revision10/cl286_truth.py','revision11/cl286_truth.py'))
expected+=''.join(difflib.unified_diff([],source.splitlines(True),'revision10/'+name,'revision11/'+name))
for item in ['CANDIDATE.diff','CANDIDATE_F3.diff']:
    path=folder/item
    data=read(path)
    print(item,'sha256',sha(path),'matches independent final full diff:',data==expected)
    for i,s in enumerate(data.splitlines(),1):
        if '002_A1' in s or 'sequence = first.sequence' in s or 'envelope=first.directory' in s or 'stem+' in s or '@@ -0,0' in s:
            print(i,s)
print('Final candidate test SHA-256:',sha(tree(11)/name))
print('production diff identical between artifacts:',read(folder/'CANDIDATE.diff').split('--- revision10/tests/')[0]==read(folder/'CANDIDATE_F3.diff').split('--- revision10/tests/')[0])
print('F3 report binding:',read(folder/'REPORT_CL827_F3_REVISION11_r2.md').splitlines()[29])
(REC/'full_tree.diff').write_text(expected,encoding='utf-8')
