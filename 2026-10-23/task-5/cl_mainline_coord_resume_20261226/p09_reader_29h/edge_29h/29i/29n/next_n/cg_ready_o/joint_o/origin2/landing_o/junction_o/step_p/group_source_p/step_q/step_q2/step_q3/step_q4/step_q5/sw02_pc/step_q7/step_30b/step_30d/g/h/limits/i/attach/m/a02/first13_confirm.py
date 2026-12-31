"""Private WF7B_FIRST_20261222_r4 confirmation for FitArchive241, item 13 only."""

import json
from hashlib import sha256

_ITEM13 = 'f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
# C13-C15 are outer digests of the complete original files, including line endings.
_PINS = {
    20261006: '6a25eabe5c3aa8f3b86c46c9086ec5ba87dff8af4b85b2ab227337549ab2aae5',
    20261007: '4a56fb10f026da9618ec6e83031129d18aff9a7ea972127670972e1e2c032cb4',
    20261008: '955fa44e229b778698e25a1e9670119a3eac8312aedf7f3427a576ec948b3f1e',
}


class First13:
    """The independent channel supplies the original bytes keyed by integer seed."""

    def __init__(self, originals):
        if set(originals) != set(_PINS):
            raise ValueError('WF7B first coverage')
        self._originals = {seed: originals[seed] for seed in _PINS}
        self.fit = None

    def authenticated_evidence(self, **query):
        # FitArchive241 calls here after consume, before reading the public receipt.
        # Its transition owns member order and stops the session on any failure.
        fit = self.fit
        if not (fit is not None and fit.confirmer is self and fit.grant
                and fit.grant[2] == _ITEM13 and fit.archive.valid(fit.receipt)
                and fit.receipt == fit.authority.spent == query['grant_receipt']
                and not fit.staging and 0 <= fit.public < len(fit.archive.SEEDS)):
            raise PermissionError('WF7B apply receipt')
        seed = fit.archive.SEEDS[fit.public]
        raw = self._originals.pop(seed)
        if type(raw) is not bytes:
            raise TypeError('WF7B first bytes')
        pin = sha256(raw).hexdigest()
        if pin != _PINS[seed] or pin != query['confirmation']:
            raise ValueError('WF7B first identity')
        original = json.loads(raw)
        fields = ('system', 'launch_id', 'receipt', 'handoff', 'binding', 'manifest')
        if not (type(query['system']) is int and original['system'] == seed
                and original['item13'] == _ITEM13
                and all(original[k] == query[k] for k in fields)):
            raise ValueError('WF7B first binding')
        # The receiving fit_archive241.verified_first_success immediately checks
        # this projection against the original desk via archive22.matches.
        evidence = {k: original[k] for k in
                    ('desk', 'closed', 'first', 'terminal', 'item13', 'scope', 'kind')}
        evidence['attestation'] = pin
        return evidence
