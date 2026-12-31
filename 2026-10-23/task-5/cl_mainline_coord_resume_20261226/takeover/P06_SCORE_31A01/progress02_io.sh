nvidia-smi --help >/dev/null 2>&1 || exit $?; exec /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python3.10 -IBS -c 'from pathlib import Path
import os,subprocess,stat,json
ctl=Path('"'"'/home/thsxw/cl829_mtr_scoring/site_20261225/dev0607_control/02_s06_score'"'"')
out=Path('"'"'/home/thsxw/cl829_mtr_scoring/dev0607_26/02_s06_score'"'"')
def present(p):
    try:s=p.lstat()
    except FileNotFoundError:return False
    assert stat.S_ISREG(s.st_mode) and s.st_uid==os.getuid()
    return s.st_size>0
r=dict(start=present(ctl/'"'"'attempt/START.json'"'"'),end=present(ctl/'"'"'attempt/EXIT'"'"'),access=present(out/'"'"'ACCESS.json'"'"'),counts=present(out/'"'"'READ_COUNTS.json'"'"'),formal=present(out/'"'"'formal/ACTIONS.jsonl'"'"'),certificate=present(out/'"'"'certificate/ACTIONS.jsonl'"'"'))
if r['"'"'start'"'"'] and not r['"'"'end'"'"']:
    w=subprocess.run(['"'"'tmux'"'"','"'"'list-panes'"'"','"'"'-t'"'"','"'"'=mtr_dev_02_s06_score:'"'"','"'"'-F'"'"','"'"'#{pane_pid}'"'"'],stdout=subprocess.PIPE,stderr=subprocess.DEVNULL)
    if w.returncode==0 and w.stdout.strip().isdigit():
        pp=w.stdout.strip().decode()
        f=Path('"'"'/proc'"'"')/pp
        if f.stat().st_uid==os.getuid() and (f/'"'"'cwd'"'"').resolve()==ctl:
            c=(f/'"'"'task'"'"'/pp/'"'"'children'"'"').read_text().strip()
            if c.isdigit():
                p=Path('"'"'/proc'"'"')/c
                if p.stat().st_uid==os.getuid() and (p/'"'"'exe'"'"').resolve().name=='"'"'python3.10'"'"':
                    a=(p/'"'"'stat'"'"').read_text().rsplit('"'"')'"'"',1)[1].split()
                    if a[1]==pp and int(c)==2215802:
                        r.update(child=int(c),cpu_ticks=int(a[11])+int(a[12]),hz=os.sysconf('"'"'SC_CLK_TCK'"'"'))
                    if '"'"'child'"'"' in r and not r['"'"'access'"'"']:
                        z=dict(line.split('"'"': '"'"',1) for line in (p/'"'"'io'"'"').read_text().splitlines())
                        b=(p/'"'"'stat'"'"').read_text().rsplit('"'"')'"'"',1)[1].split()
                        if b[1]==pp and a[19]==b[19]:
                            r.update(born=int(a[19]),rchar=int(z['"'"'rchar'"'"']),read_bytes=int(z['"'"'read_bytes'"'"']))
print(json.dumps(r))'
