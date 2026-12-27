"""PC proposal after original scoring_entries.run F3.json commit, in that same branch.
The caller retains the gate, identities, authorized access and failure handling.
An extra scalar needs explicit approval. Never call run_gate or get here.
"""
from mtr_binding import SEED, CHECKPOINT, FORMAL
from scoring_entries import persist_json
from f3_inputs import require
from wfledger.storage import canonical, digest


def append_native(result, gate_receipt, primary, backup):
    g = result['minimum_usability_gate']
    require(SEED == 20261006 and FORMAL is not None and
            gate_receipt['purpose'] == 'minimum_usability_gate' and
            gate_receipt['formal_sha256'] == FORMAL and result['units'] == 'mm' and
            gate_receipt['passed'] == g['passed'] and
            gate_receipt['comparisons'] == g['comparisons'], 'F3 binding')
    a = result['aggregate']['model_top1_ade_all_scored']
    subset = result['paired_subset']
    n = 0 if a is None else a['n_windows']
    require(n == subset['windows'] + subset['excluded'] == gate_receipt['read_windows'],
            'F3 matched support')
    record = dict(seed=SEED, checkpoint_sha256=CHECKPOINT, formal_sha256=FORMAL,
                  identities_sha256=gate_receipt['identities_sha256'],
                  split=gate_receipt['split'], purpose=gate_receipt['purpose'],
                  f3_sha256=digest(canonical(gate_receipt) + b'\n'), passed=g['passed'],
                  support='matched_all_scored', paired_windows=subset['windows'],
                  excluded_from_pair=subset['excluded'], n_windows=n,
                  n_recordings=a['n_recordings'] if a else 0, n_days=a['n_days'] if a else 0,
                  mean_top1_ade_mm=a['total'] if a else None)
    return persist_json(primary, backup, 'F3_NATIVE_MATCHED.json', record)
