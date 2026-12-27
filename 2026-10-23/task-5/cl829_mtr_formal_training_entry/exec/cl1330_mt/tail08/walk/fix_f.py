from pathlib import Path
import sys
W=Path(__file__).resolve().parent
p=W/'pack08b.py';s=p.read_text(encoding='utf-8')
a='''cd "$2" && dir=$(/usr/bin/cygpath -u "$(/usr/bin/cygpath -w "$(pwd -P)")") && echo "$dir";;'''
b='''cd "$2" && dir=$(pwd -W) && first=${dir:0:1} && echo "/${first,,}${dir:2}";;'''
assert s.count(a)==1
p.write_bytes(s.replace(a,b).encode())
S=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w')
for n in sys.argv[1:]:
    q=S/n/'bin/readlink';t=q.read_text();assert t.count(a)==1;q.write_bytes(t.replace(a,b).encode())
print('ok')
