REQUEST={'project': '/mnt/disk1/thsxw/unitraj_av2_v1', 'files': [{'path': '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001/dataset_summary.pkl', 'sha256': 'c0a6723d36ab5bdfc1013df482a9d45037351adf05e4c29174a0fbec49d59fd3'}, {'path': '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/train-s02-batch-0001/dataset_mapping.pkl', 'sha256': 'ddd3190c8f4d74f481e69cc07fd2ebbc8397edb70cf0384b26448f4a48cac30d'}, {'path': '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/dataset_summary.pkl', 'sha256': 'b8ade8236e6eedce147637ab1aafb3437bf483c8e02cfffb88fee4c816d7fac2'}, {'path': '/mnt/disk1/thsxw/unitraj_av2_v1/data/scenarionet/task_D_dev_anchors_2026-10-23_v1/dataset_mapping.pkl', 'sha256': '6cb6175cb24f4915912c255d8145cd7099cceaf1d0428f419c8856dd696a1048'}]}
"""Exactly four approved files. Standard library; no pickle parsing here."""
import base64
import hashlib
import json
import os
from pathlib import Path
import signal
import stat
import sys
import time

def emit(row):
    sys.stdout.write(json.dumps(row,separators=(',',':'),ensure_ascii=True)+'\n');sys.stdout.flush()

def snap(st):
    return {k:getattr(st,k) for k in ('st_dev','st_ino','st_mode','st_size','st_mtime_ns','st_ctime_ns')}

def expire(signum,frame):raise TimeoutError('read deadline 60s')

def main():
    signal.signal(signal.SIGALRM,expire);signal.alarm(60)
    start=time.time_ns();total=0;done=[];stage=None;error=None
    try:
        assert len(REQUEST['files'])==4 and len({r['path'] for r in REQUEST['files']})==4
        for row in REQUEST['files']:
            stage=row['path'];p=Path(stage)
            if not p.is_absolute() or '..' in p.parts or str(p)!=stage or not stage.startswith(REQUEST['project']+'/'):
                raise RuntimeError('path outside fixed list root')
            for part in reversed((p,)+tuple(p.parents)):
                st=part.lstat()
                if stat.S_ISLNK(st.st_mode) or (part!=p and not stat.S_ISDIR(st.st_mode)):
                    raise RuntimeError('link/non-directory path component')
            before=p.lstat()
            if not stat.S_ISREG(before.st_mode):raise RuntimeError('not regular file')
            if before.st_size>128*1024*1024 or total+before.st_size>256*1024*1024:raise RuntimeError('size cap')
            fd=os.open(str(p),os.O_RDONLY|os.O_NOFOLLOW|os.O_CLOEXEC)
            try:
                if snap(os.fstat(fd))!=snap(before):raise RuntimeError('open identity changed')
                chunks=[];n=0
                while True:
                    chunk=os.read(fd,min(1024*1024,128*1024*1024+1-n))
                    if not chunk:break
                    chunks.append(chunk);n+=len(chunk)
                    if n>128*1024*1024 or total+n>256*1024*1024:raise RuntimeError('actual read cap')
                after_fd=os.fstat(fd)
            finally:os.close(fd)
            after=p.lstat();raw=b''.join(chunks);digest=hashlib.sha256(raw).hexdigest()
            if snap(before)!=snap(after_fd) or snap(before)!=snap(after) or len(raw)!=before.st_size:
                raise RuntimeError('unstable file')
            if digest!=row['sha256']:raise RuntimeError('registered SHA mismatch: '+digest)
            total+=len(raw)
            emit({'kind':'file','path':stage,'bytes':len(raw),'sha256':digest,'before':snap(before),
                  'after_fd':snap(after_fd),'after':snap(after),'server_read_ns':time.time_ns(),
                  'data_b64':base64.b64encode(raw).decode('ascii')})
            done.append(stage)
        status='READ_ONLY_COMPLETE'
    except BaseException as exc:
        status='STOPPED';error={'type':type(exc).__name__,'message':str(exc),'errno':getattr(exc,'errno',None),'stage':stage}
    finally:signal.alarm(0)
    emit({'kind':'final','status':status,'server_started_ns':start,'server_finished_ns':time.time_ns(),
          'completed':done,'bytes':total,'error':error,'scene_reads':0,'sdk_imports':0,'server_files_written':0})
    return 0 if status=='READ_ONLY_COMPLETE' else 1

raise SystemExit(main())
