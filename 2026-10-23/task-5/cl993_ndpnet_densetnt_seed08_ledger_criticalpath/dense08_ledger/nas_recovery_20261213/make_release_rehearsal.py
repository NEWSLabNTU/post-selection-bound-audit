"""Stand-in copies of the two release scripts: same text, only paths, session names and the embedded config replaced.
Usage: <python> -B make_release_rehearsal.py   Prints every changed line outside the embedded config."""
import base64, difflib, hashlib, json, re
from pathlib import Path
H = Path(__file__).resolve().parent
rec, chain = (json.loads((H / 'real' / n).read_text()) for n in ('recover118_real.json', 'chain133_recover.json'))
t = json.loads((H / 'rehearsal/reh_template.json').read_text())
B = '/home/thsxw/ndpnet_densetnt_dense_linux_20261202/dense08_handoff_20261212'; N = '/var/tmp/thsxw_dense08_root_20261211'
NAS = t['nas_rehearsal_root']; C = B + '/reh_recover_01/cases'; X = N + '/dryrun/recover_rehearsal_01/release_form'
reh = json.loads((H.parent / 'server_waiter/gen/chain133_reh_C1.json').read_text())


def embed(text, name, cfg):
    raw = (json.dumps(cfg, indent=2) + '\n').encode()
    block = re.compile(r"(base64 -d > '\.%s\.new' <<'B64'\n).*?(\nB64\necho ')[0-9a-f]{64}" % re.escape(name), re.S)
    assert len(block.findall(text)) == 1
    return block.sub(lambda m: m.group(1) + '\n'.join(re.findall('.{1,100}', base64.b64encode(raw).decode())) + m.group(2) + hashlib.sha256(raw).hexdigest(), text)


def make(src, out, name, cfg, swaps, head=''):
    old = (H / 'real' / src).read_text(); new = embed(old, name, cfg)
    for a, b in swaps:
        assert a in new, a
        new = new.replace(a, b)
    first, rest = new.split('\n', 1); new = first + '\n' + head + rest
    with (H / 'rehearsal' / out).open('xb') as f:
        f.write(new.encode('ascii'))
    print('==', out, hashlib.sha256(new.encode()).hexdigest())
    for line in difflib.unified_diff(old.split('\n'), new.split('\n'), lineterm='', n=0):
        if line[:1] in '+-' and line[:3] not in ('+++', '---') and not re.fullmatch(r'[+-][A-Za-z0-9+/=]{1,100}', line):
            print('  ' + line[:230])


for out, case, folder in (('release118_form_pos.sh', 'P2', 'release_form'), ('release118_form_neg.sh', 'N2', 'release_form_neg')):
    d = B + '/reh_recover_01/' + folder
    cfg = dict(rec, log=d + '/recover118_real.log', original_log='%s/%s/orig.log' % (C, case), original_handoff_dir='%s/%s/orig' % (NAS, case),
               source_weight='%s/%s/last.pt' % (C, case), source_receipt='%s/%s/formal_20261008.complete.json' % (C, case),
               final_dir='%s/%s/final_release_form' % (NAS, case), retry_s=1)
    make('release118_recover.sh', out, 'recover118_real.json', cfg,
         [(rec['original_log'], cfg['original_log']), (B + '/recover_20261213', d), ('dense08_recover118', 'dense08_reh_recover118')])
c = dict(reh, name='release form', log=X + '/chain133_recover.log', handoff_dir=NAS + '/P2/final_release_form', checkpoint_dir=X + '/checkpoints', lock_dir=X + '/launch08.lock',
         runtime_dir=X + '/runtime_standin', interval_s=1, cap_after_s=60, launch_args=[X + '/runtime_standin', X + '/LAUNCH_COUNT.txt'], read_args=[X + '/read_state.txt'],
         rate_target_dir=N + '/dryrun/rate1h_rehearsal_R2')
S = N + '/server_waiter'
make('release133_recover.sh', 'release133_form_pos.sh', 'chain133_recover.json', c,
     [(S + '/chain133_recover', X + '/chain133_recover'), ('mkdir -p "%s"' % S, 'mkdir -p "%s"' % X), ('cd "%s"' % S, 'cd "%s"' % X), ('dense08_chain133_r2', 'dense08_reh_chain133_r2')],
     head='mkdir "%s/dryrun/rate1h_rehearsal_R2"\n' % N)
