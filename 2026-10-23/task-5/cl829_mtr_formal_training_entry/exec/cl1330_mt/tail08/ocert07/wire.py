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
cd /home/thsxw
for path in MT_CL1330_ORDER_CERT_07 MT_CL1330_ORDER_CERT_07_code MT_CL1330_ORDER_HIGH_R3_08 MT_CL1330_ORDER_HIGH_R3_08_code;do
 test ! -e "$path" && test ! -L "$path" || exit 47
done
command -v tmux
command -v ionice
/usr/bin/python3 -IBS -c 'import sys;print(sys.version_info);assert sys.version_info>=(3,10)'
A=/var/tmp/thsxw_mtr_womd07_139_20261210
B=/var/tmp/thsxw_mtr_womd08_139_20261212
test "$(readlink -f "$B/s07")" = "$A"
test "$(readlink -f "$A/runtime/bin/python")" = "$A/runtime/bin/python3.10"
cd "$A/shared/code/cl858_handoff_wayformer_review_4/nuplan_142_short/posttraining_consult/label_free_entry/work"
sha256sum -c - <<'HASH'
3ac8dca533cb1f5c0b17ca900ca479c870d4d0a81e86f6aceab4a7369a4352fe  entry.py
048ba2c38c652fc1e8ce23ba72e2594c576ed708fa1e25d197759cdd0df8b259  editor.py
34b715e81106429b8c3f8a6889498f34c764d974a24ee30910a39f416ea461b5  mtr_adapter.py
HASH
sha256sum entry.py editor.py mtr_adapter.py
cd /home/thsxw
sha256sum -c - <<'HASH'
a44abd390e3965f453facd0911e899dd7fcecebb55a1b556569c94d809266034  MT139-CL1311-08-a01/code/env.sha256
181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8  /var/tmp/thsxw_mtr_womd07_139_20261210/runtime/bin/python3.10
75411eec6de669b5282a5db2f2a150a8b995459bb00e21e640c40c774c010e21  /var/tmp/thsxw_mtr_womd08_139_20261212/s08_parts.py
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
cd /home/thsxw/MT_CL1330_ORDER_CERT_07_code
test "$(pwd -P)" = /home/thsxw/MT_CL1330_ORDER_CERT_07_code
test "$(sha256sum FILES|cut -c1-64)" = {package}
test "$(sha256sum grant.json|cut -c1-64)" = {pin}
test ! -e EXIT && test ! -e PEER_JUDGED && test ! -L PEER_JUDGED
/usr/bin/python3 -IBS - {v['end']} <<'CHECK'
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
        send('collect'+seed+'_'+tag,f"set -eu\ndate -Is\n/usr/bin/python3 -IBS - {seed} {package} {pin} <<'END'\n".encode()+src+b"\nEND\ndate -Is\n")
    else:raise ValueError('unknown action')
