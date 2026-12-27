"""Research 11, CL1329 r2. Supersedes docs139.py, which wrote common='COMMON_CLEAR' by itself:
the program only showed that the files fit each other, not that the common risk was judged.

PC preparation only: build the two coordinator documents that custody139/auto139/custody.py
clearance() expects for MT139-CL1311-08-a01, once the real 07 challenge, the real science07
decision AND a recorded common-risk judgement for this very challenge exist.
Nothing is sent, nothing is issued here.
  facts06 = {chain, run(08), common, prior_closed(from the challenge), science06}
  common  = {challenge(sha of the challenge bytes), run(08), common, science_sha, facts_sha}
The challenge is created on 139 with a random nonce after the real 07 review, so neither
document can be filled in advance, and a judgement made for an earlier challenge is refused.

The judgement file is canonical JSON written by the person who made the judgement:
  {"basis":[{"path":"<T5-relative file>","sha256":"<64 hex>"},...],  evidence actually read
   "challenge":"<sha256 of the challenge bytes>",
   "common":"COMMON_CLEAR" or "COMMON_STOP",
   "judge":"<who judged>",
   "science06":"ACCEPTED" or "NOT_ACCEPTED",                        the 06 fact the judge saw
   "statement":"<why 06, 07 and 08 share no stop cause, or what the common stop is>"}
With COMMON_STOP, a missing or stale judgement, or evidence that differs from its digest,
nothing is written. 06 not accepted does not by itself refuse 08 and does not by itself clear it.
Usage:
  python -B docs139_r2.py selftest <T5 root>
  python -B docs139_r2.py build <T5 root> <challenge file> <science07 file> <judgement file> <new output folder>
"""
import hashlib, json, re, sys
from pathlib import Path

T5 = Path(sys.argv[2])
AUTO = T5 / 'cl829_mtr_formal_training_entry/exec/cl1324_mt/custody139/auto139'
PINS = {'custody.py': '51d1a944e4f4a2a670ca68e61d78f15f58fbb1915604f16fd147e3d47abf86c8',
        'parent.py': 'b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe'}
HEX = re.compile(r'[0-9a-f]{64}\Z')


def sha(b):
    return hashlib.sha256(b).hexdigest()


def enc(obj):
    return (json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False) + '\n').encode()


def need(ok, what):
    if not ok:
        raise SystemExit('stop: ' + what)


def constants():
    for name, pin in PINS.items():
        need(sha((AUTO / name).read_bytes()) == pin, name + ' differs from the reviewed bytes')
    gate = (AUTO / 'gate_pc.py').read_text(encoding='utf-8')
    builder = (AUTO / 'builder.py').read_text(encoding='utf-8')
    chain, = re.findall(r"^CHAIN='([0-9a-f]{64})'$", gate, re.M)
    run, = re.findall(r"^RUN='(MT139-CL1311-07-a01)'$", gate, re.M)
    nxt, = re.findall(r"^run='(MT139-CL1311-08-a01)'$", builder, re.M)
    need("canonical as enc" in (AUTO / 'custody.py').read_text(encoding='utf-8'), 'encoding name')
    need("json.dumps(obj,sort_keys=True,separators=(',',':'),allow_nan=False)+'\\n'" in gate, 'canonical form')
    return chain, run, nxt


def judged(judgement_raw, link, root):
    """Returns the 06 fact of a COMMON_CLEAR judgement bound to this challenge; stops otherwise."""
    need(judgement_raw is not None, 'no common-risk judgement was given')
    j = json.loads(judgement_raw)
    need(enc(j) == judgement_raw, 'judgement is not canonical')
    need(set(j) == {'basis', 'challenge', 'common', 'judge', 'science06', 'statement'}, 'judgement fields')
    need(j['challenge'] == link, 'judgement was made for another challenge')
    need(j['common'] in ('COMMON_CLEAR', 'COMMON_STOP'), 'judgement value')
    need(j['science06'] in ('ACCEPTED', 'NOT_ACCEPTED'), 'science06 value')
    need(type(j['judge']) is str and len(j['judge'].strip()) >= 2, 'judge is not named')
    need(type(j['statement']) is str and len(j['statement'].strip()) >= 20, 'judgement has no reasons')
    need(type(j['basis']) is list and len(j['basis']) >= 1, 'judgement names no evidence')
    for item in j['basis']:
        need(type(item) is dict and set(item) == {'path', 'sha256'} and HEX.match(item['sha256'] or ''), 'basis entry')
        p = (root / item['path']).resolve()
        need(root.resolve() in p.parents and p.is_file(), 'basis file missing: ' + item['path'])
        need(sha(p.read_bytes()) == item['sha256'], 'basis file differs from its digest: ' + item['path'])
    need(j['common'] == 'COMMON_CLEAR', 'the recorded judgement is COMMON_STOP; nothing is written, 08 keeps waiting')
    return j['science06']


def build(challenge_raw, science_raw, judgement_raw, root):
    chain, run, nxt = constants()
    challenge = json.loads(challenge_raw)
    need(enc(challenge) == challenge_raw, 'challenge is not canonical')
    need(challenge['run'] == run and challenge['next_run'] == nxt, 'challenge runs')
    link = sha(challenge_raw)
    science = json.loads(science_raw)
    need(enc(science) == science_raw, 'science07 is not canonical')
    need(science == dict(challenge=link, run=run, review=challenge['review'], closed=challenge['closed'],
                         science07='PASS'), 'science07 does not bind this challenge with PASS')
    science06 = judged(judgement_raw, link, root)
    facts = enc(dict(chain=chain, run=nxt, common='COMMON_CLEAR', prior_closed=challenge['closed'],
                     science06=science06))
    common = enc(dict(challenge=link, run=nxt, common='COMMON_CLEAR', science_sha=sha(science_raw),
                      facts_sha=sha(facts)))
    return facts, common


def selftest():
    chain, run, nxt = constants()
    ch = enc(dict(event='0' * 64, review='1' * 64, closed='2' * 64, run=run, next_run=nxt, nonce='ab' * 32))
    old = enc(dict(event='0' * 64, review='1' * 64, closed='2' * 64, run=run, next_run=nxt, nonce='cd' * 32))
    sc = enc(dict(challenge=sha(ch), run=run, review='1' * 64, closed='2' * 64, science07='PASS'))
    me = 'cl1329_keyan11/mt139/docs139_r2.py'
    ok_basis = [dict(path=me, sha256=sha((T5 / me).read_bytes()))]

    def jd(**change):
        base = dict(basis=ok_basis, challenge=sha(ch), common='COMMON_CLEAR', judge='selftest fixture',
                    science06='NOT_ACCEPTED', statement='fixture text for the self test only, no meaning')
        base.update(change)
        return enc(base)
    passed = 0
    for six in ('ACCEPTED', 'NOT_ACCEPTED'):
        facts, common = build(ch, sc, jd(science06=six), T5)
        f, c = json.loads(facts), json.loads(common)
        passed += (f == dict(chain=chain, run=nxt, common='COMMON_CLEAR', prior_closed='2' * 64, science06=six) and
                   c == dict(challenge=sha(ch), run=nxt, common='COMMON_CLEAR', science_sha=sha(sc),
                             facts_sha=sha(facts)))
    refusals = [('no judgement', ch, sc, None),
                ('judgement for an earlier challenge', ch, sc, jd(challenge=sha(old))),
                ('COMMON_STOP', ch, sc, jd(common='COMMON_STOP')),
                ('unnamed judge', ch, sc, jd(judge='')),
                ('no reasons', ch, sc, jd(statement='ok')),
                ('no evidence', ch, sc, jd(basis=[])),
                ('evidence differs', ch, sc, jd(basis=[dict(path=me, sha256='0' * 64)])),
                ('science07 not PASS', ch, sc.replace(b'PASS', b'HOLD'), jd()),
                ('science07 other closed', ch, enc(dict(json.loads(sc), closed='3' * 64)), jd())]
    refused = 0
    for label, a, b, c in refusals:
        try:
            build(a, b, c, T5)
            print('NOT REFUSED', label)
        except SystemExit as e:
            refused += 1
            print('refused', label, '|', str(e)[:90])
    print('constants', chain[:8], run, nxt)
    good = passed == 2 and refused == len(refusals)
    print('selftest', 'PASS' if good else 'FAIL', 'accepted', passed, 'of 2, refused', refused, 'of', len(refusals))
    return 0 if good else 1


def main():
    mode = sys.argv[1]
    if mode == 'selftest':
        return selftest()
    need(mode == 'build', 'mode')
    challenge_raw, science_raw, judgement_raw = (Path(sys.argv[i]).read_bytes() for i in (3, 4, 5))
    facts, common = build(challenge_raw, science_raw, judgement_raw, T5)
    out = Path(sys.argv[6])
    out.mkdir()
    for name, raw in (('facts06.json', facts), ('common.json', common), ('common_judgement.json', judgement_raw)):
        with (out / name).open('xb') as f:
            f.write(raw)
        print(name, sha(raw), len(raw))
    return 0


if __name__ == '__main__':
    sys.exit(main())
