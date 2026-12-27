"""Builds the K7 cause run of another seed from the seed-07 package r3 (1064e2af), by replacing what is bound to the seed.  Starts nothing.
usage: python -B make_cause.py PINS.json OUT.sh(new)
PINS.json: tag, seed, run_id, checkpoint_sha256, weights_spec_sha256, formal_config_sha256, a1_eval_config_sha256, job_sha256, job_set,
           ledger_program, ledger_program_sha256, header_sha256, ledger_sha256, above, severe  (above and severe: windows over 0.1 mm and 1 mm in the K7 line)
With the values of seed 07 the output is the r3 script byte for byte."""
import hashlib
import json
import re
import sys
from pathlib import Path

T5 = Path(__file__).resolve().parents[3]
R3 = T5 / 'cl829_mtr_formal_training_entry/exec/k7_s07_cause_release_20261222/records/draft4/launch_k7cause07_r3.sh'
sha = lambda b: hashlib.sha256(b).hexdigest()
DENY = re.compile(r"\b(sudo|su|kill|pkill|killall|reboot|shutdown|systemctl|nvidia-smi\s+-(r|pm|c|lgc|pl)|nvidia-cuda-mps|rm|mv|docker)\b")
S07 = {'run_id': '15404687ffde446a8234d0bc8a30dbfa', 'checkpoint_sha256': '298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b',
       'weights_spec_sha256': '8814d9ceda863e6bce8ae9757c29e671e9d9df0dd879a4382967982e95c82fe7', 'formal_config_sha256': '48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2',
       'a1_eval_config_sha256': 'b45874cd1a51206ffdc769c25e7d46f7427597ebc25401da403c6c41581edffb', 'job_sha256': '99c75e7e382741b6718cd7fd47abf2de53be105ea0b0dcb2030b1d6a68dcaeda',
       'ledger_program_sha256': '9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79', 'header_sha256': '684f7a48b6f7d9c6c82f12ce1a9e7dc5b82c07c2fd3253f8d5f77dc57f9fe10e',
       'ledger_sha256': 'a11dae0534312760ef0865e6c1039c93419697653b3307621d289b119591463d'}


def swap(text, a, b):
    if a not in text:
        sys.exit('REFUSED: not found ' + a[:60])
    return text.replace(a, b)


def main(pins, out):
    c = json.loads(Path(pins).read_text(encoding='utf-8'))
    raw = R3.read_bytes()
    if not sha(raw).startswith('1064e2af'):
        sys.exit('REFUSED: r3 script')
    t, nn, seed = raw.decode('utf-8'), c['tag'][1:], str(c['seed'])
    for k in S07:
        if not re.fullmatch('[0-9a-f]{32}' if k == 'run_id' else '[0-9a-f]{64}', c[k]):
            sys.exit('REFUSED: ' + k)
        t = swap(t, S07[k], c[k])
    for a, b in (('need((total,above,severe)==(2915,11,1),', 'need((total,above,severe)==(2915,%d,%d),' % (c['above'], c['severe'])), ('checks_gpu1_s07', c['job_set']), ('ledger_4090_s07_pc', Path(c['ledger_program']).stem),
                 ('WEIGHTS_07_', 'WEIGHTS_%s_' % nn), ('EVAL_07_', 'EVAL_%s_' % nn), ('SEED07', 'SEED' + nn), ('20261007', seed), ('_s07', '_' + c['tag']), ('eed 07', 'eed ' + nn), ('"""07 K7', '"""%s K7' % nn), ('approved 07', 'approved ' + nn)):
        t = swap(t, a, b)
    # r2: the summary step also held the count of seed 07 (11 listed, 60 fixed windows); r1 left it, and the summary of seed 08 stopped there after both passes
    t = swap(t, "need(60<=count<=71 and sum(w['listed'] for w in picked)==11, 'union')", "need(60<=count<=%d and sum(w['listed'] for w in picked)==%d, 'union')" % (60 + c['above'], c['above']))
    t = swap(t, 'listed=11,overlap=71-count', 'listed=%d,overlap=%d-count' % (c['above'], 60 + c['above']))
    t = swap(t, 'diag_64k7_%s_a01' % c['tag'], 'diag_64k7_%s_%s' % (c['tag'], c.get('attempt', 'a01')))
    # the digests of the two programs inside the script follow their new text
    body = lambda text, name: re.search(r"cat > %s <<'(EOF_\w+)'\n(.*?)\1\n" % re.escape(name), text, re.S).group(2)
    for name in ('cause07.py', 'run_cause07.py', 'run.sh'):
        before, after = sha(body(raw.decode('utf-8'), name).encode()), sha(body(t, name).encode())
        t = swap(t, before, after)
    for name in ('cause07.py', 'run_cause07.py', 'run.sh'):
        if '%s  %s\n' % (sha(body(t, name).encode()), name) not in t:
            sys.exit('REFUSED: digest line of ' + name)
        if name.endswith('.py'):
            compile(body(t, name), name, 'exec')
    if c['tag'] != 's07':
        left = [x for x in list(S07.values()) + ['20261007', '_s07', '_07_', 'SEED07'] if x in t]
        if left:
            sys.exit('REFUSED: seed 07 values left %s' % left)
    if not t.startswith('nvidia-smi') or DENY.search(t):
        sys.exit('REFUSED: command check')
    with open(out, 'xb') as f:
        f.write(t.encode('utf-8'))
    print('BUILT', Path(out).name, len(t), sha(t.encode('utf-8')))


if __name__ == '__main__':
    main(*sys.argv[1:])
