#!/usr/bin/env python3
"""CL v0.94 append-only verification records for checkpoints in a settled root (rulings 23:20, 23:24, 23:36).

A settled root's billing state and a checkpoint's validity are judged apart.  Passing is an independent record about one
checkpoint in one old root; it never changes the root, and it is never written there.  A correction or revocation is one
more record that names the record it replaces, by identity and content SHA, on the same old root and checkpoint.

The current result comes from the reference graph alone, never from time or file order.  It must be unique: a fork, several
unreplaced ends, a cross-object, missing or circular reference all block."""
import hashlib
import json
import os

SCHEMA = 'cl94-verification-record-v1'
CURRENT_RULE_VERSION = 'cl94-crossroot-v1'
KINDS = ('verification', 'correction', 'revocation')
RESULTS = ('pass', 'fail')
RECORD_KEYS = {'schema', 'record_id', 'kind', 'old_root_id', 'checkpoint_sha256', 'rule_version', 'result', 'evidence', 'supersedes'}


class VerificationRefused(RuntimeError):
    pass


def content_sha256(record):
    body = {k: v for k, v in record.items() if k in RECORD_KEYS}
    return hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False, separators=(',', ':')).encode('utf-8')).hexdigest()


def make_record(record_id, kind, old_root_id, checkpoint_sha256, rule_version, result, evidence, supersedes=None):
    return {'schema': SCHEMA, 'record_id': record_id, 'kind': kind, 'old_root_id': old_root_id,
            'checkpoint_sha256': checkpoint_sha256, 'rule_version': rule_version, 'result': result, 'evidence': evidence,
            'supersedes': supersedes}


def _shape_problems(record):
    problems = []
    if set(record) - {'content_sha256'} != RECORD_KEYS:
        return ['record has fields %s' % sorted(record)]
    if record['schema'] != SCHEMA:
        problems.append('%s: unknown schema' % record['record_id'])
    if record['kind'] not in KINDS:
        problems.append('%s: unknown kind %r' % (record['record_id'], record['kind']))
    if record['kind'] == 'revocation':
        if record['result'] is not None:
            problems.append('%s: a revocation carries no result' % record['record_id'])
        if record['supersedes'] is None:
            problems.append('%s: a revocation must name the record it revokes' % record['record_id'])
    elif record['result'] not in RESULTS:
        problems.append('%s: result must be pass or fail' % record['record_id'])
    if record['kind'] == 'correction' and record['supersedes'] is None:
        problems.append('%s: a correction must name the record it corrects' % record['record_id'])
    if record['kind'] == 'verification' and record['supersedes'] is not None:
        problems.append('%s: a first verification replaces nothing' % record['record_id'])
    if not record['evidence']:
        problems.append('%s: no evidence source' % record['record_id'])
    if record.get('content_sha256') != content_sha256(record):
        problems.append('%s: content SHA differs from the record' % record['record_id'])
    return problems


def current_result(records, old_root_id, checkpoint_sha256, approved_rule_version):
    """{usable, state, record, problems}.  usable is true only for one unique end that passes under the approved rule."""
    out = {'usable': False, 'state': 'none', 'record': None, 'problems': []}
    by_id, problems = {}, []
    for record in records:
        problems.extend(_shape_problems(record))
        rid = record.get('record_id')
        if rid in by_id:
            problems.append('record id %s repeats' % rid)
        by_id.setdefault(rid, record)
    mine = [r for r in by_id.values() if r.get('old_root_id') == old_root_id and r.get('checkpoint_sha256') == checkpoint_sha256]
    referenced = {}
    for record in by_id.values():
        ref = record.get('supersedes')
        if ref is None:
            continue
        rid = record['record_id']
        if not isinstance(ref, dict) or set(ref) != {'record_id', 'content_sha256', 'old_root_id', 'checkpoint_sha256'}:
            problems.append('%s: reference must bind record identity, content SHA, old root and checkpoint' % rid)
            continue
        target = by_id.get(ref['record_id'])
        if target is None:
            problems.append('%s: referenced record %s is missing' % (rid, ref['record_id']))
            continue
        if ref['content_sha256'] != content_sha256(target):
            problems.append('%s: referenced content SHA differs from record %s' % (rid, ref['record_id']))
        for key in ('old_root_id', 'checkpoint_sha256'):
            if ref[key] != record[key] or target[key] != record[key]:
                problems.append('%s: cross-object reference (%s)' % (rid, key))
        referenced.setdefault(ref['record_id'], []).append(rid)
    for target, sources in referenced.items():
        if len(sources) > 1:
            problems.append('fork: record %s is replaced by %s' % (target, sorted(sources)))
    for record in by_id.values():
        seen, node = set(), record
        while node is not None and isinstance(node.get('supersedes'), dict):
            rid = node['record_id']
            if rid in seen:
                problems.append('circular reference through record %s' % rid)
                break
            seen.add(rid)
            node = by_id.get(node['supersedes'].get('record_id'))
    if problems:
        out['state'], out['problems'] = 'blocked', problems
        return out
    if not mine:
        return out
    ends = [r for r in mine if r['record_id'] not in referenced]
    if len(ends) != 1:
        out['state'] = 'blocked'
        out['problems'] = ['%d unreplaced ends for this checkpoint: %s' % (len(ends), sorted(r['record_id'] for r in ends))]
        return out
    end = ends[0]
    out['record'] = end
    if end['kind'] == 'revocation':
        out['state'] = 'revoked'
    elif end['rule_version'] != approved_rule_version:
        out['state'] = 'rule_version_differs'
    elif end['result'] == 'pass':
        out['usable'], out['state'] = True, 'pass'
    else:
        out['state'] = 'fail'
    return out


def load_records(bindings):
    """Only explicitly bound files are read: {path, sha256} each, nothing is searched for."""
    records = []
    for binding in bindings:
        with open(binding['path'], 'rb') as handle:
            data = handle.read()
        if hashlib.sha256(data).hexdigest() != binding['sha256']:
            raise VerificationRefused('verification record file SHA differs: %s' % binding['path'])
        if data and not data.endswith(b'\n'):
            raise VerificationRefused('last line of %s is incomplete' % binding['path'])
        for line in data.decode('utf-8').splitlines():
            records.append(json.loads(line))
    return records


class VerificationStore:
    """Appends only, through the run's controlled files, so each record is inside an approved reservation before it exists."""

    def __init__(self, path, files, forbidden_roots=()):
        full = os.path.abspath(path)
        for root in forbidden_roots:
            base = os.path.normcase(os.path.abspath(root))
            if os.path.normcase(full) == base or os.path.normcase(full).startswith(base + os.sep):
                raise VerificationRefused('a verification record may not be written into an old root: %s' % path)
        if files is None:
            raise VerificationRefused('no approved write domain and budget: a record may not be written first and billed later')
        self.path, self.files = full, files

    def append(self, record):
        problems = [p for p in _shape_problems(dict(record, content_sha256=content_sha256(record)))]
        if problems:
            raise VerificationRefused('; '.join(problems))
        row = dict(record, content_sha256=content_sha256(record))
        self.files.append_row(self.path, row, budget='verification')
        return row


def reference_to(record):
    return {'record_id': record['record_id'], 'content_sha256': content_sha256(record), 'old_root_id': record['old_root_id'],
            'checkpoint_sha256': record['checkpoint_sha256']}
