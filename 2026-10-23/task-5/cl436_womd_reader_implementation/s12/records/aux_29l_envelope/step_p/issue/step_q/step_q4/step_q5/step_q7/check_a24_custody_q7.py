"""Exercise only the Q7 join of already verified authority and custody sources."""
from dataclasses import replace
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[9]
for p in (
    'cl1329_keyan11/aux_29m_a24', 'cl1329_keyan11/aux_28i', 'cl1329_keyan11/aux_28i_key',
    'cl1329_keyan11/aux_nd_28j', 'cl1329_keyan11/aux_nd_28k', 'cl1329_keyan11/aux_nd_28k_pass',
    'cl1329_keyan11/aux_29l', 'cl1329_keyan11/aux_29l_site', 'cl1329_keyan11/b2_1226',
):
    sys.path.insert(0, str(T5 / p))
sys.path[:0] = [str(HERE)] + [str(HERE.parents[i]) for i in range(5)]

from a24_custody_q7 import (Member, PURPOSE, ScoreCustody, VerifiedGrant, VerifiedScoreDecision,
                            WHOLE_ERROR, WHOLE_FORWARD, bind_custody)


def check(label, actual, expected):
    print(f'{label}: observed={actual!r} expected={expected!r}', flush=True)
    if actual != expected:
        raise AssertionError(label)


def main():
    score = Member('mixed-error-store', '/fabricated/archive06.npz', 'e'*64, '20261006')
    forward = Member('label-free-forward', '/fabricated/ledger06/w/one.npz', 'f'*64, '20261006', 'fake-window')
    score_auth = VerifiedGrant(PURPOSE, WHOLE_ERROR, score)
    forward_auth = VerifiedGrant(PURPOSE, WHOLE_FORWARD, forward)
    fields = ('window_ids_json', 'offsets', 'top1_ade', 'pw_ade', 'min_ade', 'top1_mode')
    witness = ScoreCustody(score, 'fabricated independent custody reference', fields, True, False)
    hits = []

    def tagged(label, value):
        def receive(request):
            hits.append(label)
            return value
        return receive

    auth = tagged('control-or-score-grant', score_auth)
    forward_only = tagged('prediction-grant', forward_auth)
    bind = bind_custody(auth, tagged('independent-score-custody', witness), forward_only)
    result = bind(score)
    check('two distinct provenances joined for score', tuple(hits),
          ('control-or-score-grant', 'independent-score-custody'))
    check('score evidence carried intact', result, VerifiedScoreDecision(score_auth, fields, True, False))
    hits.clear()
    check('missing score evidence cannot ride permission',
          bind_custody(auth, tagged('independent-score-custody', None), forward_only)(score), None)
    drift = replace(witness, member=replace(score, pin='a'*64))
    check('old custody pin cannot bind requested status-derived member',
          bind_custody(auth, tagged('independent-score-custody', drift), forward_only)(score), None)
    hits.clear()
    check('prediction uses its own verified authority', bind(forward), forward_auth)
    check('forecast never consults score custody', tuple(hits), ('prediction-grant',))
    unrelated = replace(forward_auth, purpose='fabricated-earlier-purpose')
    check('earlier-purpose prediction approval does not bind A24',
          bind_custody(auth, tagged('independent-score-custody', witness),
                       tagged('prediction-grant', unrelated))(forward), None)


if __name__ == '__main__':
    main()
