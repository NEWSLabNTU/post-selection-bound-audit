"""CL v0.81 P1(g) tests: the dev-v1 binding comes from stop.close_held.residual.tree_state_sha256; treating the null
batches[] field as "no binding needed" must fail."""
import copy
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'tools'))
import handoff_binding as HB  # noqa: E402

HANDOFF = Path(r'D:\Codex\2026-10-23\task-5\cl75_driver_v4\HANDOFF.json')


def naive_binding(handoff):
    """The wrong reading this test guards against: take batches[].tree_state_sha256, null -> nothing to bind."""
    b = next(b for b in handoff['batches'] if b['batch_id'] == 'dev-v1')
    return b['tree_state_sha256']


def main():
    out, ok = {}, True
    h = HB.load_handoff(HANDOFF)
    b = HB.dev_residual_binding(h)
    out['real_binding'] = b
    good = (b['tree_state_sha256'] == 'c9257f7bb1e18aa94db40ef39e877f4788fd0f9e526b1d3541a2f38cf5159e46'
            and b['batches_entry_tree_state_sha256'] is None and b['token'] == '9e73a61cde494566b926dd8424c1418b'
            and b['committed_residual_bytes'] == 22548795392 and b['file_count'] == 14)
    out['real_binding_ok'] = good
    ok &= good

    # the naive reading yields None; a consumer that accepts None as "no binding needed" would accept any product
    naive = naive_binding(h)
    fake_product = {'tree_state_sha256': '0' * 64}
    naive_accepts = naive is None  # what "null means nothing to bind" would conclude
    try:
        refused = not HB.tree_state_matches(b, fake_product)
    except HB.BindingError:
        refused = True
    out['null_as_no_binding_fails'] = {'naive_value': naive, 'naive_would_accept_any_product': naive_accepts,
                                       'proper_binding_refuses_other_tree': refused}
    ok &= naive_accepts and refused
    try:
        HB.tree_state_matches({'tree_state_sha256': naive}, fake_product)
        out['null_binding_raises'] = False
        ok = False
    except HB.BindingError:
        out['null_binding_raises'] = True

    # residual field removed / nulled -> error, never a fallback to batches[]
    for label, mut in (('residual_tree_null', lambda d: d['stop']['close_held']['residual'].update(tree_state_sha256=None)),
                       ('residual_missing', lambda d: d['stop']['close_held'].pop('residual')),
                       ('files_modified', lambda d: d['stop']['close_held'].update(files_modified_or_deleted=True)),
                       ('token_differs', lambda d: [x.update(token='x') for x in d['batches'] if x['batch_id'] == 'dev-v1'])):
        d = copy.deepcopy(h)
        mut(d)
        try:
            HB.dev_residual_binding(d)
            out[label] = 'NOT_RAISED'
            ok = False
        except HB.BindingError as exc:
            out[label] = 'BindingError: %s' % exc
    # wrong file SHA
    try:
        HB.load_handoff(HANDOFF, digest='f' * 64)
        out['handoff_sha_mismatch'] = 'NOT_RAISED'
        ok = False
    except HB.BindingError:
        out['handoff_sha_mismatch'] = 'raised'
    out['matches_true_tree'] = HB.tree_state_matches(b, {'tree_state_sha256': b['tree_state_sha256']})
    ok &= out['matches_true_tree'] is True
    out['status'] = 'PASS' if ok else 'FAIL'
    print(json.dumps(out, indent=1, ensure_ascii=False))
    return 0 if ok else 1


if __name__ == '__main__':
    raise SystemExit(main())
