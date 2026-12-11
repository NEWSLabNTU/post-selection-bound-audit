from pathlib import Path
import subprocess,json,sys,hashlib,zipfile
ROOT=Path(__file__).absolute().parent
def verify(p):
    with zipfile.ZipFile(p) as z:
        manifest=json.loads(z.read('DEVELOPMENT_INPUT_MANIFEST.json'))
        for n,h in manifest.items():
            assert not Path(n).is_absolute() and '..' not in Path(n).parts
            b=z.read(n);assert hashlib.sha256(b).hexdigest()==h;q=ROOT/n;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(b)
    return manifest
def main():
    manifest=verify(ROOT/'development_inputs.zip');runtime=json.loads((ROOT/'DEVELOPMENT_RUNTIME_MANIFEST.json').read_text());assert all(hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h for n,h in runtime.items())
    subprocess.run(['/root/autodl-tmp/selector_listwise_v1/env/bin/python','-u',str(ROOT/'dev_frontend.py')],check=True)
    for model in ['SF','WF']:subprocess.run(['/root/autodl-tmp/envs/confirmation/bin/python','-u',str(ROOT/'dev_gpu.py'),model],check=True)
    for n in ['SF','WF']:assert json.loads((ROOT/'development'/(n+'_screening.json')).read_text())['complete']
    (ROOT/'development/complete.json').write_text(json.dumps(dict(passed=True,source_files_verified=len(manifest),GPU_labels=True,CPU_frozen_motion=True,new_risk_training=False,new_confirmation_used=False)),encoding='utf-8');print('DEVELOPMENT_SCREENING_COMPLETE',flush=True)
if __name__=='__main__':main()
