"""Research 11, CL1329. PC preparation only: build the two coordinator documents that
custody139/auto139/custody.py clearance() expects for MT139-CL1311-08-a01, once the real
07 challenge and the real science07 decision exist. Nothing is sent, nothing is issued here.
  facts06 = {chain, run(08), common, prior_closed(from the challenge), science06}
  common  = {challenge(sha of the challenge bytes), run(08), common, science_sha, facts_sha}
The challenge is created on 139 with a random nonce after the real 07 review, so neither
document can be filled in advance.
Usage:
  python -B docs139.py selftest <T5 root>
  python -B docs139.py build <T5 root> <challenge file> <science07 file> <ACCEPTED|NOT_ACCEPTED> <new output folder>
"""
import hashlib, json, re, sys
from pathlib import Path

T5 = Path(sys.argv[2])
AUTO = T5 / 'cl829_mtr_formal_training_entry/exec/cl1324_mt/custody139/auto139'
PINS = {'custody.py': '51d1a944e4f4a2a670ca68e61d78f15f58fbb1915604f16fd147e3d47abf86c8',
        'parent.py': 'b4c376c5d1b5c4ed56a32078f307fdd111eca9d4290c5ac9c05918d15f3103fe'}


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


def build(challenge_raw, science_raw, science06):
    chain, run, nxt = constants()
    need(science06 in ('ACCEPTED', 'NOT_ACCEPTED'), 'science06 value')
    challenge = json.loads(challenge_raw)
    need(enc(challenge) == challenge_raw, 'challenge is not canonical')
    need(challenge['run'] == run and challenge['next_run'] == nxt, 'challenge runs')
    link = sha(challenge_raw)
    science = json.loads(science_raw)
    need(enc(science) == science_raw, 'science07 is not canonical')
    need(science == dict(challenge=link, run=run, review=challenge['review'], closed=challenge['closed'],
                         science07='PASS'), 'science07 does not bind this challenge with PASS')
    facts = enc(dict(chain=chain, run=nxt, common='COMMON_CLEAR', prior_closed=challenge['closed'],
                     science06=science06))
    common = enc(dict(challenge=link, run=nxt, common='COMMON_CLEAR', science_sha=sha(science_raw),
                      facts_sha=sha(facts)))
    return facts, common


def main():
    mode = sys.argv[1]
    if mode == 'selftest':
        chain, run, nxt = constants()
        ch = enc(dict(event='0' * 64, review='1' * 64, closed='2' * 64, run=run, next_run=nxt, nonce='ab' * 32))
        sc = enc(dict(challenge=sha(ch), run=run, review='1' * 64, closed='2' * 64, science07='PASS'))
        facts, common = build(ch, sc, 'NOT_ACCEPTED')
        data = dict(science07=json.loads(sc), facts06=json.loads(facts), common=json.loads(common))
        ok = (data['facts06'] == dict(chain=chain, run=nxt, common='COMMON_CLEAR', prior_closed='2' * 64,
                                      science06='NOT_ACCEPTED') and
              data['common'] == dict(challenge=sha(ch), run=nxt, common='COMMON_CLEAR',
                                     science_sha=sha(enc(data['science07'])), facts_sha=sha(enc(data['facts06']))))
        bad = 0
        for wrong in (sc.replace(b'PASS', b'HOLD'), enc(dict(json.loads(sc), closed='3' * 64))):
            try:
                build(ch, wrong, 'ACCEPTED')
            except SystemExit:
                bad += 1
        print('constants', chain[:8], run, nxt)
        print('selftest', 'PASS' if ok and bad == 2 else 'FAIL', 'refused', bad, 'of 2')
        return 0 if ok and bad == 2 else 1
    need(mode == 'build', 'mode')
    challenge_raw, science_raw = Path(sys.argv[3]).read_bytes(), Path(sys.argv[4]).read_bytes()
    facts, common = build(challenge_raw, science_raw, sys.argv[5])
    out = Path(sys.argv[6])
    out.mkdir()
    for name, raw in (('facts06.json', facts), ('common.json', common)):
        with (out / name).open('xb') as f:
            f.write(raw)
        print(name, sha(raw), len(raw))
    return 0


if __name__ == '__main__':
    sys.exit(main())
