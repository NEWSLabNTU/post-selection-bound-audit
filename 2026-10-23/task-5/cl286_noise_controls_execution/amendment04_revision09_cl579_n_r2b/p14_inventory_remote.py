"""Future short read-only inventory of this exact bundle, never a training scan."""
from pathlib import Path
import hashlib,json,os,sys,importlib.util
def main():
    root=Path(os.environ['CL286_P14_BUNDLE']);expected=os.environ['CL286_P14_APPROVAL_SHA']
    if not root.exists():print('P14_INVENTORY '+json.dumps(dict(uploaded=False,prepare='absent',compare='absent',generation=0)));return
    if not (root/'APPROVAL.json').is_file():raise RuntimeError('partial upload; preserve and stop')
    if hashlib.sha256((root/'APPROVAL.json').read_bytes()).hexdigest()!=expected:raise RuntimeError('different approval')
    manifest=json.loads((root/'PAYLOAD_MANIFEST.json').read_bytes())
    approval=json.loads((root/'APPROVAL.json').read_bytes())
    if hashlib.sha256((root/'PAYLOAD_MANIFEST.json').read_bytes()).hexdigest()!=approval['payload_manifest_sha256']:raise RuntimeError('manifest identity differs')
    for name,h in manifest.items():
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=h:raise RuntimeError('partial or changed payload '+name)
    def status(folder):
        if not (folder/'prepare_N').exists():return 'absent'
        spec=importlib.util.spec_from_file_location('cl578_control_'+folder.name,folder/'p14_prepare_control.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
        return m.poll('N')['state']
    run=root/'cases/N/truth_run_01';launches=[]
    for i,p in enumerate(sorted((run/'launches').glob('*.json')),1):
        row=json.loads(p.read_bytes())
        if row['generation']!=i or p.name!='%04d.json'%i:raise RuntimeError('noncontiguous launch history')
        launches.append(row)
    terminal=json.loads((run/'terminal.json').read_bytes()) if (run/'terminal.json').exists() else None
    if terminal and (not launches or terminal['generation']!=launches[-1]['generation']):terminal=None
    print('P14_INVENTORY '+json.dumps(dict(uploaded=True,prepare=status(root),compare=status(root/'comparison'),generation=len(launches),launches=launches,terminal=terminal['status'] if terminal else None)),flush=True)
if __name__=='__main__':main()
