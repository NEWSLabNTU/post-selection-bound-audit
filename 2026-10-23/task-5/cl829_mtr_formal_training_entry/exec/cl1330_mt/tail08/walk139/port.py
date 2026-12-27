"""Turns the PC copies in this folder into the version for the real interpreter on 139. Each edit must match once."""
from pathlib import Path
W=Path(__file__).resolve().parent
def edit(n,*pairs):
    p=W/n;s=p.read_text(encoding='utf-8')
    for a,b in pairs:
        assert s.count(a)==1,(n,s.count(a),a[:90]);s=s.replace(a,b)
    p.write_bytes(s.encode());compile(s,n,'exec')
edit('common.py',
("PY=os.environ.get('WALK_PY') or 'C:/Users/12254/.cache/codex-runtimes/codex-primary-runtime/dependencies/python/python.exe'\nBASH='C:/Program Files/Git/bin/bash.exe'\n",
 "REAL_RUNTIME='/var/tmp/thsxw_mtr_womd07_139_20261210/runtime'\nPY=REAL_RUNTIME+'/bin/python'\nBASH='/bin/bash'\n"),
("    p=str(p).replace('\\\\','/');return '/'+p[0].lower()+p[2:]\n","    return str(p)\n"),
("        self.log.append((name,did))\n","""        # The card is never asked: the synthetic host answers from its own host.json.
        t,k=re.subn(r"'(?:/usr/bin/)?nvidia-smi'",repr(self.root+'/bin/nvidia-smi'),t)
        if k:did['nvidia-smi']=k
        self.log.append((name,did))
"""),
("def listing(files):","""def foreign(root):
    \"\"\"Every absolute path in the synthetic host's files that does not lie inside it. Must be empty before anything there starts.\"\"\"
    top=str(root)+'/';hits=[]
    for p in root.rglob('*'):
        if p.is_symlink() or not p.is_file() or p.suffix=='.npz' or p.name=='python3.10' or 'runtime/lib' in str(p):continue
        t=p.read_bytes().decode('utf-8','replace')
        for m in re.finditer(r'/(?:home/thsxw|mnt/wd/thsxw|var/tmp)(?![A-Za-z0-9_])',t):
            if not (t.startswith(top,m.start()) or t.startswith(str(root)+"'",m.start()) or t.startswith(str(root)+'"',m.start())):
                hits.append((str(p.relative_to(root)),t[max(0,m.start()-30):m.start()+70]))
    return hits
def listing(files):"""))
edit('fixture.py',
("write(A/'runtime/bin/python',runner);write(A/'runtime/bin/python3.10',runner)\nimport _winapi\nB.mkdir(parents=True);_winapi.CreateJunction(str(A),str(B/'s07'))\n",
 """# The same interpreter: a copy of the binary, its library folder reached through a link and never written.
write(A/'runtime/bin/python3.10',Path(REAL_RUNTIME+'/bin/python3.10').read_bytes());os.chmod(A/'runtime/bin/python3.10',0o700)
os.symlink('python3.10',A/'runtime/bin/python');os.symlink(REAL_RUNTIME+'/lib',A/'runtime/lib')
B.mkdir(parents=True);os.symlink(str(A),str(B/'s07'))
write(root/'bin/nvidia-smi',('#!/usr/bin/python3 -IB\\n'+(W/'linux/smi.py').read_text()).encode());os.chmod(root/'bin/nvidia-smi',0o700)
"""),
("    '181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8':sha(runner)}\n","    }\n"),
("runner=f\"\"\"","unused=f\"\"\""),
("WALK_ROOT='{R}' WALK_PY='{PY}'","WALK_ROOT='{R}'"),
("    elif n=='worker.py':files[n]=(W/'worker08c.py').read_bytes()\n","    elif n=='worker.py':files[n]=b'import sys;sys.path.append('+repr(str(W)).encode()+b')\\n'+(W/'worker08c.py').read_bytes()\n"),
("began=time.time()\n","outside=foreign(root)\nassert not outside,outside[:4]\nbegan=time.time()\n"))
edit('pack08b.py',
("(('/usr/bin/python3',sh+'/bin/python3',2),('/usr/bin/ionice',sh+'/bin/ionice',1),\n              ","("),
("""tools=dict(python3=f'exec "{posix(root)}/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python" "$@"',ionice='shift 2; exec "$@"',hostname='echo newslab-server139',
  id='case "$1" in -u) echo 1000090;; -un) echo thsxw;; *) exit 9;; esac',
  readlink='[ "$1" = -f ] || exit 9; case "$2" in */runtime/bin/python) echo "$2"3.10;; */s07) cd "$2" && dir=$(pwd -W) && first=${dir:0:1} && echo "/${first,,}${dir:2}";; *) exec /usr/bin/readlink "$@";; esac',
  tmux=""","tools=dict(\n  tmux="),
("exec \"$@\" ;; esac',\n  awk='exec /usr/bin/awk \"$@\"')\n","exec \"$@\" ;; esac')\n"),
("(root/'subst2.json').write_text(json.dumps(z))\n","(root/'subst2.json').write_text(json.dumps(z))\nos.chmod(root/'bin/tmux',0o700);outside=foreign(root);assert not outside,outside[:4]\n"))
edit('run08b.py',("e['PATH']=str(root/'bin')+';C:\\\\Program Files\\\\Git\\\\usr\\\\bin'","e['PATH']=str(root/'bin')+':/usr/bin:/bin'"))
edit('cases08b.py',
("envv=dict(os.environ,WALK_ROOT=str(root).replace('\\\\','/'),WALK_PY=PY,CUDA_VISIBLE_DEVICES='')","envv=dict(os.environ,CUDA_VISIBLE_DEVICES='');RUNPY=str(root/'vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python')"),
("subprocess.run([PY,'-IB',str(W/'run_isolated.py'),*args]","subprocess.run([RUNPY,'-IB',*args]"),
("    for i,(name,how,want) in enumerate(CASES):\n        if i not in only if only else i%parts!=part:continue\n",
 "    # On Linux every write moves the change time for good, so cases that alter the original come last, one per host.\n    names=[n for n in sys.stdin.read().split('\\n') if n];assert len(names)==len(set(names))\n    table={c[0]:(i,c) for i,c in enumerate(CASES)}\n    for i,(name,how,want) in [table[n] for n in names]:\n"))
(W/'linux/posix_on_pc.py').write_bytes(b'"""139 is the real thing: no stand-in, only the names the fixture uses."""\nimport subprocess,sys\nreal=dict(Popen=subprocess.Popen)\n')
(W/'linux/smi.py').write_bytes(b'''"""Test only. Answers for the synthetic host; the card of 139 is not asked."""
import sys,json
from pathlib import Path
h=json.loads((Path(__file__).resolve().parents[1]/'host.json').read_bytes())
q=next(a for a in sys.argv if a.startswith('--query'))
if q.startswith('--query-compute-apps'):print('\\n'.join(map(str,h['apps'])))
else:
    v={'index':'0','uuid':h['uuid'],'driver_version':h['driver'],'memory.free':h['free'],'utilization.gpu':h['util']}
    print(', '.join(str(v[f]) for f in q.split('=',1)[1].split(',')))
''')
print('ported')
