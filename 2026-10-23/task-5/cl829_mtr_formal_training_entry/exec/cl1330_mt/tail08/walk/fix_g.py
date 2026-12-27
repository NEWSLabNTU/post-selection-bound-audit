from pathlib import Path
W=Path(__file__).resolve().parent
p=W/'site/posix_on_pc.py';s=p.read_text(encoding='utf-8')
a="time.sleep=lambda s:real['sleep'](min(s,s/240))\n";assert s.count(a)==1
p.write_bytes(s.replace(a,a+"""# host.json may move the clock of programs that start later ('ahead', in ns); used for the end of the permitted window only.
_ahead=host().get('ahead',0) if os.path.exists(os.path.join(R,'host.json')) else 0
if _ahead:
    _now=time.time_ns;time.time_ns=lambda:_now()+_ahead
""").encode())
p=W/'pack08b.py';s=p.read_text(encoding='utf-8')
a='''case "$1" in has-session) exit 1;; new-session) while''';assert s.count(a)==1
p.write_bytes(s.replace(a,'''case "$1" in has-session) exit 1;; new-session) [ -e "${0%/bin/tmux}/no_job" ] && exit 0; while''').encode())
import sys
S=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
for n in sys.argv[1:]:
    q=S/n/'bin/tmux';t=q.read_text();assert t.count(a)==1
    q.write_bytes(t.replace(a,'''case "$1" in has-session) exit 1;; new-session) [ -e "${0%/bin/tmux}/no_job" ] && exit 0; while''').encode())
print('ok')
