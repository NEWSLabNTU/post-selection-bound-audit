"""PC side of 08B: build offline, then send once over the original logged route. Nothing here decides or approves.
classify TAG                                     read only, tells which row of the table holds
build    LISTING TICKET PIN RULING REVIEW REQUEST CLASSIFIED   offline, prints the digest of the exact bytes to send;
         CLASSIFIED is the saved output of classify
issue    (same arguments)                        only after the ruling, the independent difference review and the ticket exist
collect  LISTING PIN TAG                         read only
"""
import sys,json,hashlib,re,types
from pathlib import Path
D=Path(__file__).resolve().parent
M=D.parents[1]
L=M/'link08prod'
E=M.parent
CONTACT='7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'
NAME='MT_CL1330_08B'
RUN='MT139-CL1311-08-a01'
KEYS={'attempt','run','scope','verdict','request','ruling','implementation','independent_review','classified','original'}
A='/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python'
OWN=('classify08.py','recover08.py','entry08.py')
# Byte-identical originals. Digests are those of the deployed 08 package and of the approved original receiver.
ORIGINAL={'reconcile.py':(D.parent/'original','7f2e4243424b1fa212228166d267d43270a8ae0c16c7cc5da7cd99c3ecdf546d'),
 'metrics.py':(D.parent/'original','c923345a3c6ab211bca4dba33e05765594bb2e862333f6ae78d6a018f732f173'),
 'evidence.py':(D.parent/'original','0e971d84c978c716a2a6125e9df1a16a538a96abe7cc5c9238139aa48c2e06da'),
 'placement.py':(D.parent/'original','68c383e9d7630c3feb85ee862b0f892259da4212e45eb61ea5c75593f1cf4131'),
 'downstream.py':(D.parent/'original','a169a705b0640b3ceb74bf2ced0113b58fccdfcbe0630da9db16ec736747deca'),
 'construct.py':(D.parent/'original','edc08b1bd9e5b8dc8da6ff1ad137e7c281c33569251cbf3033f99ca72439d533'),
 'receipt.py':(D.parent/'original','d812a872be1099c9eedeb39d670e3a65d50dfa429fcdc5ecf98afda9f21d0ca8'),
 'pair139.py':(D.parent/'original','977e95a6453836416f0b6061edda2701d5a7d9e1f0489e106595fa5db5b46ddc'),
 'terminal07.py':(D.parent/'original','7ce39ba3b332d27f45c0bcf16e5f26c70837488eb14ad89e508b943c3b466050'),
 'capture08.py':(D.parent/'original','a2bd6c953f190cfcb6fdbe4057291b9ce64882cb7eea1080ba4d7d1da758f325')}
def need(ok):
    if not ok:raise ValueError('08B handoff')
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def verified(p,h):
    b=Path(p).read_bytes();need(sha(b)==h);return b
def sources():
    files={n:(D/n).read_bytes() for n in OWN}
    files.update({n:verified(folder/n,h) for n,(folder,h) in ORIGINAL.items()})
    need(all(b'\r' not in b for b in files.values()))
    return files
def sums(files):return ''.join(sha(files[n])+'  '+n+'\n' for n in sorted(files)).encode()
def listing():return sums(sources())
def original():
    """The three pinned originals, taken from the classifier that will run."""
    text=(D/'classify08.py').read_text(encoding='utf-8')
    start,=re.findall(r"^START='([0-9a-f]{64})'$",text,re.M);parent,=re.findall(r'^PARENT,PARENT_TICK=(\d+),',text,re.M)
    return dict(START=start,HOLD=sha(enc(dict(category='ValueError',parent=int(parent)))),EXIT=sha(b'1\n'))
def classified(raw):
    """The one line of a saved classification, as the ticket must name it."""
    line,=[l for l in raw.splitlines(True) if l.startswith(b'{')]
    z=json.loads(line);need(enc(z)==line and z['row']=='RESOURCE_MARGIN' and z['run']==RUN)
    return sha(line)
def packet(approved,ticket,pin,ruling,review,request,seen):
    """The whole program sent to bash -s. Refuses unless every document named by the ticket is the one given."""
    files=sources();names=sums(files)
    need(sha(names)==approved and sha(ticket)==pin)
    a=json.loads(ticket)
    need(enc(a)==ticket and a['implementation']==approved and a['attempt']=='08B' and a['verdict']=='PASS')
    # Everything the program on the host would refuse is refused here, where it costs nothing.
    need(set(a)==KEYS and a['run']==RUN and a['scope']=='08B_SUPPLEMENT_ONLY' and a['original']==original() and a['classified']==classified(seen))
    need(len({a[k] for k in ('request','ruling','implementation','independent_review')})==4)
    need(a['ruling']==sha(ruling) and a['independent_review']==sha(review) and a['request']==sha(request))
    files.update({'FILES':names,'authority.json':ticket})
    files['job.sh']=f"""set -uC
umask 077
ulimit -c 0
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h/{NAME} || exit 5
# Standard input stays on the terminal: tmux ends a session whose program has left the terminal completely.
exec >receipt 2>errors
trap 'rc=$?; trap - EXIT; printf "%s\\n" "$rc" >EXIT; exit "$rc"' EXIT
date -Is
sha256sum --quiet -c checksums || exit 4
env -i HOME=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h PATH=/usr/bin:/bin LC_ALL=C.UTF-8 PYTHONNOUSERSITE=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1 CUDA_VISIBLE_DEVICES= /usr/bin/nice -n 19 /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/bin/ionice -c 3 {A} -IB "$PWD/entry08.py" {approved} {pin} </dev/null
""".encode()
    files['checksums']=sums(files)
    return f"""set -eCu
umask 077
date -Is
test "$(hostname)" = newslab-server139
test "$(id -u)" = 1000090
test "$(id -un)" = thsxw
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h
test "$(pwd -P)" = /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h
for p in {NAME} MT139-CL1311-08-a01.CL1330_08B;do
 test ! -e "$p" && test ! -L "$p" || exit 47
done
if tmux has-session -t '={NAME}' 2>/dev/null;then exit 46;fi
test "$(cat MT139-CL1311-08-a01/EXIT)" = 1
test ! -e MT139-CL1311-08-a01/CLOSED.json
test "$(readlink -f {A})" = {A}3.10
test "$(sha256sum {A}3.10|cut -c1-64)" = 72fe634d0069b955318faa839b642ae9fbdf7c0c13b9fc3498ec46610177de41
test "$(awk '/^MemAvailable:/{{print $2}}' /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/proc/meminfo)" -gt 4194304
mkdir -m 700 {NAME}
cd {NAME}
/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/bin/python3 -IBS - <<'INSTALL'
import os
from pathlib import Path
for n,b in {files!r}.items():
 with Path(n).open('xb') as f:
  f.write(b);f.flush();os.fchmod(f.fileno(),0o400);os.fsync(f.fileno())
fd=os.open('.',os.O_DIRECTORY|os.O_RDONLY);os.fsync(fd);os.close(fd)
INSTALL
test "$(sha256sum checksums|cut -c1-64)" = {sha(files['checksums'])}
sha256sum --quiet -c checksums
sha256sum FILES authority.json job.sh
tmux new-session -d -s {NAME} -c "$PWD" /bin/bash --noprofile --norc "$PWD/job.sh"
echo SUBMITTED
date -Is
""".encode()
def transport():
    mod=types.ModuleType('contact08');mod.__file__=str(L/'contact08.py')
    exec(compile(verified(L/'contact08.py',CONTACT),mod.__file__,'exec'),mod.__dict__)
    return mod.deliver
def ask(source,*args):
    need(all(re.fullmatch('[0-9a-f]{64}',a) for a in args) and b'\r' not in source)
    return b"set -eu\ndate -Is\n/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/bin/python3 -IBS - "+' '.join(args).encode()+b" <<'END'\n"+source+b"END\ndate -Is\n"
def main(action,*args):
    if action=='classify':
        tag,=args;need(re.fullmatch('[a-z0-9_]+',tag))
        transport()('tail08b_classify_'+tag,'bash --noprofile --norc -s',ask((D/'classify08.py').read_bytes()))
    elif action=='collect':
        approved,pin,tag=args;need(re.fullmatch('[a-z0-9_]+',tag))
        transport()('tail08b_collect_'+tag,'bash --noprofile --norc -s',ask((D/'receive08b.py').read_bytes(),approved,pin))
    elif action in ('build','issue'):
        approved,ticket,pin,ruling,review,request,seen=args
        raw=packet(approved,verified(ticket,pin),pin,*(Path(p).read_bytes() for p in (ruling,review,request,seen)))
        print('dispatch',sha(raw),len(raw),flush=True)
        if action=='issue':
            with (D/'dispatch08b.sh').open('xb') as f:f.write(raw)
            transport()('tail08b_issue','bash --noprofile --norc -s',raw)
    elif action=='listing':print(sha(listing()))
    else:raise ValueError('unknown action')
if __name__=='__main__':main(*sys.argv[1:])
