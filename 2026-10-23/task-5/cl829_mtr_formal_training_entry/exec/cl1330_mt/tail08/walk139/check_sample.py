"""PC, offline. The stack that the interpreter of 139 wrote (contact/r2.out) against what the 08B classifier expects for the real run.
The lines of source come from PC copies whose digests are those of the package deployed for 08 C, not from the synthetic host."""
import types,re,sys
from pathlib import Path
from common import sha
W=Path(__file__).resolve().parent;T=W.parent;E=T.parents[1]
c=types.ModuleType('classify08');c.__file__=str(T/'b08_r3/classify08.py');exec(compile(Path(c.__file__).read_bytes(),c.__file__,'exec'),c.__dict__)
out=(W/'contact/r2.out').read_text(encoding='utf-8');sample=out.split('exactly as this interpreter wrote it\n',1)[1].split('END SAMPLE',1)[0]
folders=[E/'cl1311_mtr139_r2',E/'cl1311_mtr139_r2/code',T.parent/'link08prod/overlay',T.parent/'link08prod']
pack=[p/'PACKAGE.sha256' for p in folders if (p/'PACKAGE.sha256').exists() and sha((p/'PACKAGE.sha256').read_bytes())==c.PACKAGE]
print('package list of 08 C on the PC',[str(p.relative_to(E)) for p in pack])
if not pack:print('no package list with the deployed digest in the named folders');sys.exit(2)
pins={n:h for h,n in (l.split('  ') for l in pack[0].read_text().splitlines())};source={}
for n in sorted({f[0] for f in c.FRAMES}):
    at=[p/n for p in folders if (p/n).exists() and sha((p/n).read_bytes())==pins[n]];print(n,pins[n][:8],[str(p.relative_to(E)) for p in at])
    source[n]=at[0].read_text(encoding='utf-8').splitlines()
real=sample.replace('/home/thsxw/MT_CL1330_08B_WALK_r2/w/one/h/','/home/thsxw/')
assert real!=sample
# Path objects print with the separators of this PC; the program itself runs on the server.
want={m:c.expected(source,m).replace('\\','/') for m in (c.CODE/'caller.py','code/caller.py')}
body=real[real.index(c.TITLE):]
for m,t in want.items():print('sample equals the expected text with caller shown as',str(m).replace('\\','/'),body==t)
print('frames and type',c.stack(real)==([list(f) for f in c.FRAMES],'ValueError'))
def refused(name,t):print('refused when',name,t[t.index(c.TITLE):] not in want.values())
refused('one line number differs',real.replace('line 117','line 118'));refused('another function',real.replace('in assess30','in assess31'));refused('text after the error',real+'more\n')
