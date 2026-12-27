"""Original delivery route, exclusive PC records. No PC timing or background issue."""
import sys,hashlib,json,types,re
from pathlib import Path
D=Path(__file__).resolve().parent
L=D.parent/'link08prod'
def sha(b):return hashlib.sha256(b).hexdigest()
def need(b):
    if not b:raise ValueError('order139 handoff')
def verified(p,d):
    b=p.read_bytes();need(sha(b)==d);return b
def send(tag,raw):
    mod=types.ModuleType('contact08')
    mod.__file__=str(L/'contact08.py')
    exec(compile(verified(L/'contact08.py','7a9307045cef25467733b7dd8b07f3741735ff408766d916fde02290aa2c5b33'),
                 mod.__file__,'exec'),mod.__dict__)
    need(b'\r' not in raw)
    return mod.deliver('ordercert07_'+tag,'bash --noprofile --norc -s',raw)
def preflight():
    return b"""set -eu
date -Is
test "$(id -u)" = 1000090
test "$(hostname)" = newslab-server139
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/h
for path in MT_CL1330_ORDER_CERT_07 MT_CL1330_ORDER_CERT_07_code MT_CL1330_ORDER_HIGH_R3_08 MT_CL1330_ORDER_HIGH_R3_08_code;do
 test ! -e "$path" && test ! -L "$path" || exit 47
done
command -v tmux
command -v ionice
/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/bin/python3 -IBS -c 'import sys;print(sys.version_info);assert sys.version_info>=(3,10)'
A=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/vt/thsxw_mtr_womd07_139_20261210
B=/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/vt/thsxw_mtr_womd08_139_20261212
test "$(readlink -f "$B/s07")" = "$A"
test "$(readlink -f "$A/runtime/bin/python")" = "$A/runtime/bin/python3.10"
cd "$A/shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work"
sha256sum -c - <<'HASH'
ea860af24fe3bb9b9c85e60f7150eedd0f465df231a1d8e72a5468cfcd4fd3af  entry.py
829b8266d209b23f8b5fb316e0c52b68a4bf2574fcd5ace1a0fd4ec2aa7c7a7a  editor.py
5cb2d80133a998281b4b42eca85e40c7ab7e247787e8168a64af09001405a74e  mtr_adapter.py
HASH
sha256sum entry.py editor.py mtr_adapter.py
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/h
sha256sum -c - <<'HASH'
528745acddd9c0cb8156d2acbad6f33675037c347c5a39820b673a2513e90ad4  MT139-CL1311-08-a01/code/env.sha256
0aca6c0471ccef59e27eaa64bfcd763778ae7bede21e8678be53c2896e1476f8  /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/vt/thsxw_mtr_womd07_139_20261210/runtime/bin/python3.10
e09ecbf686aad45ea07ea1fa3bd75243674cdec7241e72b37599646f4548002a  /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/vt/thsxw_mtr_womd08_139_20261212/s08_parts.py
HASH
date -Is
"""
def packet(package,grant,pin,ruling):
    sys.path.insert(0,str(D))
    import install
    g=json.loads(grant)
    need(len(g)==15 and g['attempt']=='ORDERCERT139_07' and g['k6_active'] is False and g['from_ns']==1797784341835774059 and g['until_ns']==1798473540000000000)
    need(g['other_ram_bytes']>=0 and g['other_gpu_mib']>=0)
    return preflight()+install.make('07',package,grant,pin,ruling)
def judged(package,pin,note):
    """One small file that lets a waiting 07 go on after the mainline has judged the end of 08 to be its own. Nothing else is changed."""
    v=json.loads(note)
    need(set(v)=={'attempt','decision','end','ruling'} and v['attempt']=='ORDERCERT139_08' and v['decision']=='OWN_FAILURE_08_ONLY')
    need(all(re.fullmatch('[0-9a-f]{64}',v[k]) for k in ('end','ruling')) and (json.dumps(v,sort_keys=True,separators=(',',':'))+'\n').encode()==note and note.count(b'\n')==1)
    return f"""set -eCu
umask 077
date -Is
test "$(id -u)" = 1000090
test "$(hostname)" = newslab-server139
cd /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/h/MT_CL1330_ORDER_CERT_07_code
test "$(pwd -P)" = /c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/h/MT_CL1330_ORDER_CERT_07_code
test "$(sha256sum FILES|cut -c1-64)" = {package}
test "$(sha256sum grant.json|cut -c1-64)" = {pin}
test ! -e EXIT && test ! -e PEER_JUDGED && test ! -L PEER_JUDGED
/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/bin/python3 -IBS - {v['end']} <<'CHECK'
import sys
sys.path.insert(0,'.')
import peer08
peer08.need(peer08.end()==sys.argv[1] and (peer08.CODE/'EXIT').read_bytes()!=b'0\\n')
CHECK
printf '%s' '{note.decode()}' > .pending_PEER
test "$(sha256sum .pending_PEER|cut -c1-64)" = {sha(note)}
chmod 400 .pending_PEER
ln .pending_PEER PEER_JUDGED
sha256sum PEER_JUDGED
date -Is
""".encode()
if __name__=='__main__':
    action,package,path,pin,*extra=sys.argv[1:]
    hashes={line.split('  ')[1]:line.split('  ')[0] for line in verified(D/'FILES',package).decode().splitlines()}
    verified(D/'wire.py',hashes['wire.py']);verified(D/'install.py',hashes['install.py'])
    grant=verified(Path(path),pin)
    if action=='issue':
        ruling_path,=map(Path,extra)
        raw=packet(package,grant,pin,verified(ruling_path,json.loads(grant)['ruling']))
        with (D/'dispatch_cert07.sh').open('xb') as f:f.write(raw)
        print('dispatch',sha(raw),flush=True)
        send('issue',raw)
    elif action=='judge':
        note_path,note_pin,ruling_path=extra
        note=verified(Path(note_path),note_pin)
        verified(Path(ruling_path),json.loads(note)['ruling'])
        send('judge',judged(package,pin,note))
    elif action=='collect':
        seed,tag=extra
        need(seed=='07' and re.fullmatch('[a-z0-9_]+',tag))
        src=verified(D/'collect.py',hashes['collect.py'])
        send('collect'+seed+'_'+tag,f"set -eu\ndate -Is\n/c/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/c8/bin/python3 -IBS - {seed} {package} {pin} <<'END'\n".encode()+src+b"\nEND\ndate -Is\n")
    else:raise ValueError('unknown action')
