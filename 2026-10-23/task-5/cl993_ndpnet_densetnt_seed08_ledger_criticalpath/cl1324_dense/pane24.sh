set -eu
date -Is
/usr/bin/python3 -I -B - <<'PY'
import socket,os,pwd,subprocess,stat,hashlib,json,shlex,re
from pathlib import Path
J=Path('/mnt/renegade/thsxw/DenseTNT_CL1312_AB')
assert socket.gethostname()=='newslab-118-server' and os.getuid()==1000090 and pwd.getpwuid(os.getuid()).pw_name=='thsxw'
assert J.resolve(strict=True)==J and J.stat().st_uid==os.getuid() and stat.S_IMODE(J.stat().st_mode)==0o700
def sha(b):return hashlib.sha256(b).hexdigest()
def file(n):
    p=J/n
    st=p.lstat()
    assert stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==os.getuid() and st.st_size<8192 and p.resolve(strict=True)==p
    return p.read_bytes()
sock=J/'tmux24'
raw='{"pair_file":"22f48ed28015ea93ed30b10921751f3ce81b81bf4aa65a2232a57ee097b4a274","pair_pins":{"B3-source":"a59295af704e99fd7f3d0b16ad7b0cf27c182ce315e209fc84c667aebd14f200","B3-intake":"a59295af704e99fd7f3d0b16ad7b0cf27c182ce315e209fc84c667aebd14f200"}}'
args=['/usr/bin/python3','-I','-B',str(J/'entry24.py'),'seat','B3-source',raw]
target=b''.join(os.fsencode(a)+b'\0' for a in args)
line='umask 077; ulimit -c 0; export CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1; exec '+shlex.join(args)+' </dev/null >'+str(J/'private24.log')+' 2>&1'
print('expected_argv',sha(target),'expected_shell',sha(line.encode()))
assert sha(file('hold24-prepared'))=='056e3841f7eb91839550bdf7ab7664124c9d2753cd2e4a9a15c78c6e4807e709'
pid=None; pane=None; match=False
if os.path.lexists(sock):
    st=sock.lstat()
    assert stat.S_ISSOCK(st.st_mode) and st.st_uid==os.getuid()
    z=subprocess.run(['/usr/bin/tmux','-S',str(sock),'list-panes','-t','dense24','-F','#{session_name}|#{pane_id}|#{pane_pid}|#{pane_dead}|#{pane_dead_status}|#{pane_start_command}'],capture_output=True,timeout=6)
    print('tmux_rc',z.returncode)
    if z.returncode:
        print('tmux_class',next((s for s in ('no server running','Connection refused','No such file','can\'t find','no current','permission denied') if s.encode() in z.stderr),'unknown'))
    else:
        assert len(z.stdout.splitlines())==1
        name,pane,num,dead,status,cmd=z.stdout.decode().rstrip('\n').split('|',5)
        assert name=='dense24' and re.fullmatch(r'%\d+',pane) and num.isdigit() and dead in ('0','1') and (not status or status.isdecimal())
        pid=int(num)
        print('pane',pane,'pid',pid,'dead',dead,'status',status,'start_match',cmd==line,'start_sha',sha(cmd.encode()))
        if dead=='0':
            p=Path('/proc')/num
            assert p.stat().st_uid==os.getuid()
            argv=(p/'cmdline').read_bytes()
            match=argv==target
            print('argv_match',match,'actual_sha',sha(argv))
            if match:
                wc=(p/'wchan').read_text().strip()
                print('wait',wc if re.fullmatch('[a-zA-Z0-9_]+',wc) else 'unknown')
else:print('socket absent')
names=['draft24','summary24','prepared24','go24','authorized24','halt24','hold24-seat','hold24-issue','DenseTNT-CL1312-B3-source']+['DenseTNT-LAB-B3-source-'+t for t in ('dossier','parent','start','ready','published','exit','outer20')]
found=[n for n in names if os.path.lexists(J/n)]
print('present',found)
if 'summary24' in found:
    b=file('summary24')
    a=json.loads(b)
    assert json.dumps(a,sort_keys=True,allow_nan=False,ensure_ascii=False).encode()==b
    fixed=dict(command='ce8ea6804d402254bead8912edc5eb558c8809c8e2bc748b3c5178fca9214eba',parent='bbaa077218f3442ce92b6775069df966fc073e1125792a6c37748733877a3676',plan='e4dcd630aef411a75e281348a69df8b8d2837352456608de39eb1ab2ad671347',pair='a59295af704e99fd7f3d0b16ad7b0cf27c182ce315e209fc84c667aebd14f200',role='B3-source')
    assert set(a)==set(fixed)|{'pane','pid','dossier','release'} and all(a[k]==v for k,v in fixed.items())
    assert all(re.fullmatch('[0-9a-f]{64}',a[k]) for k in ('dossier','release'))
    assert match and pid==a['pid'] and pane==a['pane'] and found==names[:3]
    print('late_summary',sha(b),a)
PY
date -Is
