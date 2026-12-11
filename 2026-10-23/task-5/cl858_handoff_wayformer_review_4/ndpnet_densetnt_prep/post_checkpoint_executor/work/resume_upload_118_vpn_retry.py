"""Proposed A6 continuation: upload the complete PC archive, then read all windows on 118."""
import base64,hashlib,json,shlex,subprocess,sys
from pathlib import Path
w=Path(__file__).parent;sys.path.insert(0,str(w.parents[3]/'cl820_labdrive_loader/exec'))
from transport import ssh
archive=w/'native_history_stream_v1.tar'
expected='83db559aaeb17960ea9e345d8c14c1fd52449a1a7119bb7d71e3578bd71aa794'
h=hashlib.sha256()
with archive.open('rb') as f:
    for b in iter(lambda:f.read(8*1024*1024),b''):h.update(b)
assert h.hexdigest()==expected
r='/home/thsxw/ndpnet_densetnt_evalprep_20261203'
b='/mnt/renegade/thsxw/ndpnet_densetnt_evalprep_20261203/recovery_v1'
reader=base64.b64encode((w/'readback_118_r2.py').read_bytes()).decode()
setup="from pathlib import Path;import base64;p=Path("+repr(r+'/readback_118_recovery.py')+");f=p.open('xb');f.write(base64.b64decode("+repr(reader)+"));f.close()"
command='\n'.join(['set -euC',f'mkdir {b}',f'python3 -B -c {shlex.quote(setup)}',f'cd {b}','cat > native_v1.tar',f"printf '%s  %s\\n' {expected} native_v1.tar | sha256sum -c -",'ionice -c2 -n7 nice -n 19 tar -xf native_v1.tar',f'cd {r}',f'ionice -c2 -n7 nice -n 19 /home/thsxw/cl820/cl823/venv/bin/python -B readback_118_recovery.py {b}/native_v1 {r}/indexes {r}/scenario_descriptor_set.pb'])
cmd=ssh('118',['bash','-c',command])
with (w/'records/resume_upload_118_vpn_retry.txt').open('x',buffering=1) as log:
    print('COMMAND',json.dumps(cmd),file=log)
    with archive.open('rb') as f:p=subprocess.run(cmd,stdin=f,stdout=log,stderr=log)
    print('EXIT',p.returncode,file=log)
    sys.exit(p.returncode)
