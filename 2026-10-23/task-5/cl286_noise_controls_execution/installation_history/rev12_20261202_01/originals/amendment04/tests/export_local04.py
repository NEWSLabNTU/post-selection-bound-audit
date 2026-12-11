"""Export completed local synthetic evidence; never connect to an external host."""
from datetime import datetime
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tarfile

TEST=Path(__file__).resolve().parent;PKG=TEST.parent;TASK=PKG.parent
def sha(path):
    h=hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda:stream.read(8*1024*1024),b''):h.update(chunk)
    return h.hexdigest()
def put(path,value):path.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def production(root):
    rows={p.name:dict(current=sha(PKG/p.name),fixture=sha(p)) for p in root.glob('cl286_*.py')}
    assert all(x['current']==x['fixture'] for x in rows.values());return rows

if sys.argv[1]=='extras':
    root=Path('/tmp/cl286_amendment04_tests/extras_01');out=TASK/'amendment04_work/verified/extras';out.mkdir(exist_ok=False)
    result=json.loads((root/'results.json').read_text());assert result['passed']
    shutil.copyfile(root/'results.json',out/'results.json')
    cutoff=max(p.stat().st_mtime for p in root.glob('results.before-reuse.*.json'))
    trace=out/'trace';trace.mkdir()
    for p in (root/'trace').glob('*.json'):
        if p.stat().st_mtime>=cutoff:shutil.copy2(p,trace/p.name)
    sources={b.name:production(b/'remote/amendment04') for b in root.iterdir() if (b/'remote/amendment04').is_dir()}
    archive=out/'EXTRAS_LOCAL_EVIDENCE.tar.gz'
    with tarfile.open(archive,'w:gz',compresslevel=1) as bundle:bundle.add(root,arcname=root.name)
    put(out/'completion.json',dict(at=datetime.now().astimezone().isoformat(),source_sha256=sources,archive_sha256=sha(archive),passed=True))
    print('extras exported',len(result['checks']),sha(archive))
elif sys.argv[1]=='fullscale':
    out=TASK/'amendment04_work/final/fullscale_ext4_verified'
    result=json.loads((out/'results.json').read_text());assert result['passed']
    root=Path(json.loads((out/'completion.json').read_text())['scratch'])/'fullscale_disconnect'
    runs=list((root/'remote/preflight_runs').iterdir());assert len(runs)==1;run=runs[0]
    report=json.loads((run/'PREFLIGHT.json').read_text());assert report['passed']
    shutil.copyfile(run/'PREFLIGHT_REPORT_CL286.md',out/'PREFLIGHT_REPORT_CL286.md')
    cutoff=datetime.fromisoformat(json.loads((out/'launch.json').read_text())['at']).timestamp()
    trace_selection=[p.name for p in (out/'trace').glob('*.json') if p.stat().st_mtime>=cutoff]
    put(out/'SELECTED_TRACE_FILES.json',trace_selection)
    sources=production(root/'remote/amendment04')
    cfg=json.loads((root/'remote/amendment04/config.json').read_text())
    summary=dict(at=datetime.now().astimezone().isoformat(),production_sha256=sources,source_run=str(run),windows=cfg['windows'],replaceable=cfg['replaceable'],
        launch=json.loads((run/'launch.json').read_text()),terminal=json.loads((run/'terminal.json').read_text()),report=report,
        controller_kills=[json.loads(p.read_text()) for p in (root/'control').glob('killed_*.json')],
        controller_sessions=[json.loads(p.read_text()) for p in (root/'desktop/task/preflight_runs').glob('**/controller_session.json')],
        launch_requests=len(list((run/'launch_requests').iterdir())),
        files={p.name:sha(p) for p in run.iterdir() if p.is_file()})
    put(out/'FULLSCALE_SUMMARY.json',summary)
    print('fullscale exported',len(result['checks']),sha(out/'FULLSCALE_SUMMARY.json'))
elif sys.argv[1]=='corruption':
    data=json.loads((TASK/'amendment04_work/verified/EXECUTIONS.json').read_text())
    root=Path(data['scratch'])/'preflight_inputs_v2/input_a/data';suffix=b'controlled fixture corruption'
    found=[]
    for p in root.rglob('*.npz'):
        body=p.read_bytes()
        if body.endswith(suffix):found.append(dict(target=p.relative_to(root).as_posix(),corrupted_sha256=hashlib.sha256(body).hexdigest(),original_sha256=hashlib.sha256(body[:-len(suffix)]).hexdigest()))
    assert len(found)==1
    put(TASK/'amendment04_checks/CORRUPTION_TARGET04.json',found[0]);print('one synthetic corruption target exported')
else:raise ValueError('unknown local export')
