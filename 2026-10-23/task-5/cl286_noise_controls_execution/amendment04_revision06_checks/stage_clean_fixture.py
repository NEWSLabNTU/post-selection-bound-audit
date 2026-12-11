from pathlib import Path
import hashlib,json
C=Path(__file__).resolve().parent
DEST=C.parent/'amendment04_revision06_clean_checks'
assert not Path('D:/Codex/r242').exists(),'short clean root already exists'
DEST.mkdir(exist_ok=False)
names=('PrioritySsh.cs','prepare_rehearsal.py','upload_rehearsal.py','audit_exec.py','remote.py',
       'persistence_probe.py','observe_remote.py','light_observe.py','audit_scan.py','stop_h_for_continue.py',
       'collect_completed.py','watch_once.py','monitor_window.py','start_controller.py','cut_local.ps1')
changes=[]
for name in names:
    source=C/name;before=source.read_bytes()
    after=before.replace(b'cl286_rehearsal241_02',b'cl286_rehearsal241_03').replace(b'Codex/r241',b'Codex/r242').replace(b'Codex\\r241',b'Codex\\r242')
    (DEST/name).write_bytes(after)
    changes.append(dict(file=name,source=str(source),source_sha256=hashlib.sha256(before).hexdigest(),staged_sha256=hashlib.sha256(after).hexdigest(),
                        reason='Isolate final candidate from the immutable, still-running preliminary copy; retain all old roots.'))
(DEST/'STAGING_PROVENANCE.json').write_text(json.dumps(changes,indent=2)+'\n',encoding='utf-8')
(C/'CLEAN_FIXTURE_DIRECTORY.json').write_text(json.dumps(dict(checks=str(DEST),local_root='D:/Codex/r242/cl286_noise_controls_execution',
    remote_root='/home/thsxw/cl131/cl286_rehearsal241_03',purpose='All three required acceptance rehearsals on final candidate b741787d; no preliminary worker restart'),indent=2)+'\n',encoding='utf-8')
print(str(DEST))
