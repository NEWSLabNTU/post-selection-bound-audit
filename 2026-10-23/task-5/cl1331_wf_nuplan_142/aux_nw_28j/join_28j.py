"""In-process joins for already isolated administrative evidence. No loaders.

The original pins and independent handoff receipts remain mandatory. These
functions cannot issue, fill, sign or promote a missing receipt.
"""
from dataclasses import replace

import nw_receipts as previous
from nw_receipts import need


def existing_summary(scope, expected, received, *, allowed, observed,
                     holder, purpose, authorized, pure, actual_exit, complete):
    """Call the original status5 exit once for the authorized subset.

    The original custodian checks field meaning, location, column, weights and
    pairing against allowed. Join only the code from that invocation. Neither
    Pin class is constructed from the other, and no caller-supplied status wins.
    """
    import status5

    need(scope.row == 'N12' and scope.cell == status5.DOMAIN, 'summary-scope')
    need(type(received) is tuple and type(allowed) is dict, 'summary-envelope')
    for event in received:
        p = event.pin
        need(event.summary_status == '', 'preset-status')
        need(p.slot in allowed and type(allowed[p.slot]) is status5.Pin, 'unbound-column')
        src = allowed[p.slot]
        need((src.field, src.owner, src.original_receipt, src.source_version,
              src.member_support, src.metric_weights) ==
             (p.slot, p.holder, p.receipt, scope.version, scope.support, p.coverage),
             'summary-link')
        # Field is the public semantic identifier, not a physical column name.
        need(p.subject == src.field, 'summary-field')
    states = status5.compare(allowed, observed, holder=holder, purpose=purpose,
                             authorized=authorized, pure=pure,
                             actual_exit=actual_exit, complete=complete)
    return previous.reconcile(scope, expected,
                              tuple(replace(r, summary_status=states[r.pin.slot])
                                    for r in received))


# Names and order from the two wcsv calls in features_v1.run, not data rows.
EVAL = 'eval_windows.csv'
INDEX = 'windows_index.csv'
COLUMNS = {
    EVAL: ('window_id', 'vehicle_day', 'recording_id', 'city_stratum', 'fold',
           'N_w', 'L_w', 'replaceable', 'widx', 'ego_speed_t0_mps'),
    INDEX: ('widx', 'window_id', 'vehicle_day', 'recording_id', 'N_w', 'L_w',
            'row_offset', 'n_rows', 'cand_offset'),
}
OWNER = {'eval_order': EVAL, 'eligible_order': INDEX,
         'anchor_including_missing': EVAL, 'recording_vehicle_day': EVAL}


def feature_columns(scope, expected, received, *, manifest, binding, headers):
    """Original write_manifest entries, feature_binding strings and CSV headers.

    A receipt's coverage identifies its exact member. The independently
    authenticated receipt must already establish the underlying property.
    A file binding on its own does not attest order, values or eligibility.
    """
    need(scope.row == 'A04' and type(received) is tuple, 'feature-scope')
    for event in received:
        p = event.pin
        need(p.slot in OWNER, 'not-a-header-property')
        name = OWNER[p.slot]
        need(type(headers) is dict and headers.get(name) == COLUMNS[name], 'columns')
        need(type(manifest) is dict and type(manifest.get(name)) is dict
             and type(binding) is dict, 'member')
        entry = manifest[name]
        digest = entry.get('sha256')
        need(type(entry.get('bytes')) is int and entry['bytes'] > 0
             and type(digest) is str and len(digest) == 64
             and all(c in '0123456789abcdef' for c in digest), 'manifest')
        need(digest == binding.get(name) == p.coverage, 'file-binding')
    return previous.reconcile(scope, expected, received)
