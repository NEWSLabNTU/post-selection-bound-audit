# -*- coding: utf-8 -*-
"""CL107 ruling B.2 (a): the v3 roots table T8_ROOTS_V3.json, made from the old table (T8_ROOTS_FINAL.json, untouched) and
the equivalence table make_addendum.py wrote.  Per root it writes the new h5_dir, train_data_path, artifact_sha256 (new 0.h5)
and file_list_sha256; acceptance_state COMMITTED (pair ruling: all 20 new roots are (ledger COMMITTED, acceptance COMMITTED),
the v2 convention for ordinary roots); basis the user-signed equivalence addendum as deployed read-only by the
formal v3 start (path and SHA bound).  Before the signature the basis SHA is an explicit placeholder, and any root without
evidence keeps placeholders: run_t8.roots_problems then refuses the table, so no formal stdin can be made from it.

token and ledger_state are written as the evidence shows them for the new root (the repack token, COMMITTED): the start's
ledger check (remote_formal_start.py:238-241) matches them against the live ledger with the new h5_dir (confirmed by the
user).  The pair check (run_t8.py:191) is not changed.  Every v2 value is kept per root under "v2".  Local only.
usage: python -B make_roots_v3.py      exit 0 written, 3 stopped (nothing written)"""
import copy
import hashlib
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
T5 = os.path.dirname(HERE)
OLD_REL = 'cl98_server_test_d0_tools/tpack_t8r2/T8_ROOTS_FINAL.json'
OLD_SHA = '8b6c1a8ad9ce68eb6e216540193e2c8782286b1a6facf4fe9f67251c971a0f67'
EQ_NAME = 'EQUIVALENCE_TABLE.json'
OUT_NAME = 'T8_ROOTS_V3.json'
APPLICATION_SHA = '943b222c44dcd980ab211456584a2e6970cb4f155de421428c3e92f317cea9a3'
P = '/mnt/disk1/thsxw/unitraj_av2_v1'
FORMAL_V3_DEPLOY = P + '/code/task_CL107_formal_v3'
ADDENDUM_NAME = 'FREEZE_EQUIVALENCE_ADDENDUM_v1_SIGNED.md'
ADDENDUM_SERVER_PATH = FORMAL_V3_DEPLOY + '/frozen/' + ADDENDUM_NAME  # written 0444 by the formal v3 start (static file)
PENDING_ROOT = '__CL107_PENDING_ROOT_EVIDENCE__'
PENDING_SIGNATURE = '__CL107_PENDING_USER_SIGNATURE__'
RULED = ('h5_dir', 'train_data_path', 'artifact_sha256', 'file_list_sha256', 'token', 'ledger_state')


class Stop(Exception):
    pass


def sha_bytes(data):
    return hashlib.sha256(data).hexdigest()


def json_bytes(value):
    return (json.dumps(value, ensure_ascii=False, sort_keys=True, indent=1) + '\n').encode('utf-8')


def build(old_doc, eq_doc, eq_sha, signed_sha=None):
    if eq_doc.get('schema') != 'cl107-equivalence-table-v0' or (eq_doc.get('application') or {}).get('sha256') != APPLICATION_SHA:
        raise Stop('equivalence table schema %r / application %r' % (eq_doc.get('schema'), (eq_doc.get('application') or {}).get('sha256')))
    rows = {r['root_id']: r for r in eq_doc['roots']}
    if [r['root_id'] for r in old_doc['roots']] != [r['root_id'] for r in eq_doc['roots']]:
        raise Stop('the equivalence table roots are not the old table roots in order')
    basis = {'path': ADDENDUM_SERVER_PATH, 'sha256': signed_sha or PENDING_SIGNATURE}
    out_roots, pending = [], []
    for old in old_doc['roots']:
        t = rows[old['root_id']]
        new = copy.deepcopy(old)
        new['v2'] = {k: old.get(k) for k in RULED + ('acceptance_state', 'basis', 'basis_kind', 'provenance_sha256', 'content_sha_label', 'file_list_sha_label')}
        if t['status'] == 'filled':
            if t['old_h5_sha256'] != old['artifact_sha256'] or t['old_file_list_sha256'] != old['file_list_sha256'] or t['h_count'] != old['h_count']:
                raise Stop('%s: the equivalence row does not start from the v2 root' % old['root_id'])
            new.update(h5_dir=t['new_h5_dir'], train_data_path=t['new_train_data_path'], artifact_sha256=t['new_h5_sha256'],
                       file_list_sha256=t['new_file_list_sha256'], token=t['ledger_token'], ledger_state='COMMITTED')
            new['repack'] = {'ledger_artifact_id': t['ledger_artifact_id'], 'committed_bytes': t['committed_bytes'], 'evidence': t['evidence']}
        else:
            new.update({k: PENDING_ROOT for k in RULED})
            new['repack'] = {'pending_reason': t['pending_reason']}
            pending.append(old['root_id'])
        new.update(acceptance_state='COMMITTED', basis=dict(basis),
                   basis_kind='user-signed freeze equivalence addendum, deployed read-only (CL107 ruling B.2 a)',
                   content_sha_label='new 0.h5 SHA-256 from the repack verify output (server, HDF5 2.0.0)',
                   file_list_sha_label='new file_list.pkl SHA-256 from the repack verify output')
        out_roots.append(new)
    doc = {k: v for k, v in old_doc.items() if k not in ('roots', 'csha', 'status', 'basis_table')}
    doc.update(roots=out_roots, v2_csha=old_doc.get('csha'), basis_table={'path': OLD_REL, 'sha256': OLD_SHA},
               equivalence_table={'path': 'cl107_formal_v3/' + EQ_NAME, 'sha256': eq_sha},
               status='FINAL_V3' if not pending and signed_sha else 'DRAFT_NOT_FREEZABLE',
               pending_roots=pending, signature_pending=not signed_sha,
               pair_ruling='2026-11-07: (ledger COMMITTED, acceptance COMMITTED) for all 20 new roots; run_t8.py:191 unchanged',
               notice='v3 roots: each new root replaces its v2 root one for one; v2 values per root under "v2"; COMMITTED is space only')
    return doc


def main(argv=None):
    a = argv if argv is not None else sys.argv[1:]
    out_dir = a[0] if a else HERE
    try:
        with open(os.path.join(T5, OLD_REL), 'rb') as fh:
            old_bytes = fh.read()
        if sha_bytes(old_bytes) != OLD_SHA:
            raise Stop('old roots table SHA %s' % sha_bytes(old_bytes))
        with open(os.path.join(HERE, EQ_NAME), 'rb') as fh:
            eq_bytes = fh.read()
        signed = os.path.join(HERE, ADDENDUM_NAME)  # the user-signed copy, once it is placed here; absent: the placeholder stays
        signed_sha = None
        if os.path.isfile(signed):
            with open(signed, 'rb') as fh:
                signed_sha = sha_bytes(fh.read())
        doc = build(json.loads(old_bytes.decode('utf-8')), json.loads(eq_bytes.decode('utf-8')), sha_bytes(eq_bytes), signed_sha)
    except Stop as exc:
        print(json.dumps({'kind': 'stopped', 'reason': str(exc)}, ensure_ascii=False))
        return 3
    data = json_bytes(doc)
    with open(os.path.join(out_dir, OUT_NAME), 'wb') as fh:
        fh.write(data)
    print(json.dumps({'kind': 'written', 'sha256': sha_bytes(data), 'status': doc['status'], 'pending_roots': len(doc['pending_roots'])}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
