from pathlib import Path
C=Path(__file__).resolve().parent
OLD=C.parent/'amendment04_revision05_checks'
adapter=(OLD/'PrioritySsh.cs').read_text(encoding='utf-8')
adapter=adapter.replace('// The only remote-command change is inheritable nice 19 and idle I/O priority.',
'''// Disposable rehearsal only: genuine strace follows all remote file syscalls.
// -DDD keeps the tracee PID/session unchanged and puts the tracer in its own session.''')
adapter=adapter.replace('"exec ionice -c 3 nice -n 19 " + forwarded[forwarded.Length - 1]',
'''"exec ionice -c 3 nice -n 19 env TMPDIR=/home/thsxw/cl131/cl286_rehearsal241_02/tmp XDG_CACHE_HOME=/home/thsxw/cl131/cl286_rehearsal241_02/cache TORCH_HOME=/home/thsxw/cl131/cl286_rehearsal241_02/cache/torch MPLCONFIGDIR=/home/thsxw/cl131/cl286_rehearsal241_02/cache/matplotlib strace -DDD -ff -yy -s 4096 -e trace=%file -o /home/thsxw/cl131/cl286_rehearsal241_02/audit/ssh_" + Guid.NewGuid().ToString("N") + " " + forwarded[forwarded.Length - 1]''')
(C/'PrioritySsh.cs').write_text(adapter,encoding='utf-8')
prep=(OLD/'prepare_rehearsal.py').read_text(encoding='utf-8')
prep=prep.replace("ROOT=T/'amendment04_work/rehearsal241_01'", "ROOT=Path('D:/Codex/r241')")
prep=prep.replace("LOCAL=ROOT/'site/cl286_noise_controls_execution'", "LOCAL=ROOT/'cl286_noise_controls_execution'")
prep=prep.replace('cl286_rehearsal241_01','cl286_rehearsal241_02').replace("ROOT/'site'",'ROOT')
prep=prep.replace("put(pkg/'config.json',cfg)",'''authority_dir=LOCAL/'amendment04_authority';authority_dir.mkdir()
for authority in cfg['access_authorities'][-2:]:
    filename=Path(authority['path']).name
    source=T/'amendment04_authority'/filename
    assert sha(source)==authority['sha256']
    shutil.copyfile(source,authority_dir/filename)
    authority['path']=REMOTE+'/amendment04_authority/'+filename
put(pkg/'config.json',cfg)''')
prep=prep.replace("'desktop.ssh':dict(before=old_cfg['desktop']['ssh'],after=cfg['desktop']['ssh'])", "'desktop.ssh':dict(before=old_cfg['desktop']['ssh'],after=cfg['desktop']['ssh']),\n                 'access_authorities_last_two':dict(before=old_cfg['access_authorities'][-2:],after=cfg['access_authorities'][-2:])")
(C/'prepare_rehearsal.py').write_text(prep,encoding='utf-8')
upload=(OLD/'upload_rehearsal.py').read_text(encoding='utf-8').replace('revision05','revision06')
upload=upload.replace("print(str(p))", "[(p/n).mkdir() for n in ('audit','tmp','cache')];print(str(p))")
upload=upload.replace("paths=[str(local/'amendment04')]", "paths=[str(local/'amendment04'),str(local/'amendment04_authority')]")
# Local synthetic log is outside LOCAL and deliberately not uploaded.
(C/'upload_rehearsal.py').write_text(upload,encoding='utf-8')
for name in ('observe_remote.py','start_controller.py'):
    s=(OLD/name).read_text(encoding='utf-8').replace('cl286_rehearsal241_01','cl286_rehearsal241_02')
    if name=='start_controller.py':
        s += "\nrc=process.wait()\n(job/'exit.json').write_text(json.dumps(dict(rc=rc,ended_utc=datetime.now(timezone.utc).isoformat()))+'\\n',encoding='utf-8')\nprint(json.dumps(dict(label=label,rc=rc)),flush=True)\n"
        s=s.replace('print(json.dumps(record))','print(json.dumps(record),flush=True)')
    (C/name).write_text(s,encoding='utf-8')
