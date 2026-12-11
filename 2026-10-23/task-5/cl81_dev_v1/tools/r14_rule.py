"""CL v0.81 P1(c): narrow rule R14 -- DRAFT_NOT_FROZEN, 待裁定.  Not a release of any item.

R14 (prompt r2 P1(c), text kept): a missing ego anchor of category EXCEPTION_IN_NATIVE_LOG may be mapped to
NO_CENTER_OBJECTS iff
  (i)   in the same worker processing context, for the same scene_id and the same export_name, the log has exactly one
        line `Warning: no center objects at time step <t>, scene_id=<scene_id>` (t == the anchor index) and exactly one
        line `Warning: 'NoneType' object is not iterable in <export_name>`, the latter after the former, with no line of
        another export_name between them;
  (ii)  no other warning / exception / traceback line in the whole log references that scene_id or export_name;
  (iii) the product holds 0 records of that scene;
  (iv)  the mapping record keeps the original category, the original lines (line numbers + log SHA), rule R14 and the
        ruling basis;
  (v)   any condition that existing evidence cannot decide (above all the worker / call context) -> UNVERIFIED, stays
        blocked; adjacency is never used as a substitute.
A mapping only lifts the block "do not start the filter confirmation shell"; it does not allow the missing ego.

Implementation choices (conservative, recorded in R14_RULE_DRAFT.md):
  * lines are read as serial_driver.dev_judgement reads native.log: utf-8 with errors='replace', splitlines();
  * "context" is a per-line identifier list supplied with the log; the production native.log has none -> UNVERIFIED;
  * a line between the pair that names another export_name -> NOT_MAPPED (rule text); any other line between the pair
    cannot be attributed -> UNVERIFIED;
  * records_in_scene unknown (None) -> UNVERIFIED;
  * a definite failure wins over UNVERIFIED (both stay blocked).
Results: MAPPED / NOT_MAPPED / UNVERIFIED / NOT_APPLICABLE."""
import hashlib
import re

RULE = 'R14'
STATUS = 'DRAFT_NOT_FROZEN'
SOURCE_CATEGORY = 'EXCEPTION_IN_NATIVE_LOG'
TARGET_CATEGORY = 'NO_CENTER_OBJECTS'
NONE_TEXT = "'NoneType' object is not iterable"
NOC_RE = re.compile(r'Warning: no center objects at time step (\d+), scene_id=(.+)')
EXPORT_RE = re.compile(r'sd_nuplan_v1\.1_[0-9A-Za-z]+\.pkl')
EFFECT = ('lifts only the block on starting the frozen-filter confirmation shell; the missing ego is not thereby '
          'allowed (allowance still needs the shell to confirm EGO_DROPPED)')


def evaluate(item, log_raw, log_sha256=None, context_ids=None, ruling_basis='待裁定'):
    """item: scenario_id, export_name, anchor_index (int), records_in_scene (int or None), category.
    log_raw: the whole native.log as bytes, or None when it is not available.
    log_sha256: the SHA the log must have (bound), or None.
    context_ids: None (the log carries no worker/call-context identifier) or one identifier per line."""
    sid, name = item['scenario_id'], item['export_name']
    out = {'rule': RULE, 'rule_status': STATUS, 'scenario_id': sid, 'export_name': name,
           'original_category': item.get('category'), 'mapped_category': None, 'result': None,
           'not_satisfied': [], 'undecidable': [], 'lines': [], 'log_sha256': None, 'ruling_basis': ruling_basis,
           'effect_if_mapped': EFFECT}
    fail, unv = out['not_satisfied'], out['undecidable']
    if item.get('category') != SOURCE_CATEGORY:
        out['result'] = 'NOT_APPLICABLE'
        fail.append('category %r is not %s' % (item.get('category'), SOURCE_CATEGORY))
        return out
    if log_raw is None:
        unv.append('native.log full text not available (需另批只读读取)')
        _records(item, fail, unv)
        out['result'] = 'NOT_MAPPED' if fail else 'UNVERIFIED'
        return out
    digest = hashlib.sha256(log_raw).hexdigest()
    out['log_sha256'] = digest
    if log_sha256 is not None and digest != log_sha256:
        fail.append('log SHA %s differs from the bound %s' % (digest, log_sha256))
    lines = log_raw.decode('utf-8', errors='replace').splitlines()
    if context_ids is not None and len(context_ids) != len(lines):
        unv.append('context list length %d != line count %d' % (len(context_ids), len(lines)))
        context_ids = None

    noc, other_noc_t = [], []
    for k, line in enumerate(lines):
        m = NOC_RE.fullmatch(line)
        if m and m.group(2) == sid:
            noc.append((k, int(m.group(1))))
    none_line = 'Warning: %s in %s' % (NONE_TEXT, name)
    nonetype = [k for k, line in enumerate(lines) if line == none_line]
    out['lines'] = [{'line_no': k + 1, 'text': lines[k]} for k in sorted({k for k, _ in noc} | set(nonetype))]

    # (i) exactly one of each
    if len(noc) != 1:
        fail.append('(i) %d no-center lines for scene_id=%s, want exactly 1' % (len(noc), sid))
    if len(nonetype) != 1:
        fail.append('(i) %d exact NoneType lines for %s, want exactly 1' % (len(nonetype), name))
    if len(noc) == 1 and len(nonetype) == 1:
        (i, t), j = noc[0], nonetype[0]
        if t != item['anchor_index']:
            fail.append('(i) time step %d != anchor index %d' % (t, item['anchor_index']))
        if not j > i:
            fail.append('(i) NoneType line %d is not after the no-center line %d' % (j + 1, i + 1))
        else:
            between = range(i + 1, j)
            other = [k + 1 for k in between if any(x != name for x in EXPORT_RE.findall(lines[k]))]
            if other:
                fail.append('(i) lines of another export_name between the pair: %s' % other)
            elif len(between):
                unv.append('(i) %d unattributed line(s) between the pair: %s' % (len(between), [k + 1 for k in between]))
        if context_ids is None:
            unv.append('(i)/(v) the log carries no worker / call-context identifier; same context not decidable')
        elif context_ids[i] != context_ids[j]:
            fail.append('(i) the two lines come from different contexts (%r, %r)' % (context_ids[i], context_ids[j]))
    # (ii) nothing else references the scene
    pair = {k for k, _ in noc} | set(nonetype)
    extra = [k + 1 for k, line in enumerate(lines) if k not in pair and (sid in line or name in line)]
    if extra:
        fail.append('(ii) other lines reference scene_id/export_name: %s' % extra)
        out['lines'] += [{'line_no': k, 'text': lines[k - 1], 'extra': True} for k in extra]
    # (iii)
    _records(item, fail, unv)

    out['result'] = 'NOT_MAPPED' if fail else 'UNVERIFIED' if unv else 'MAPPED'
    if out['result'] == 'MAPPED':
        out['mapped_category'] = TARGET_CATEGORY
    return out


def _records(item, fail, unv):
    n = item.get('records_in_scene')
    if n is None:
        unv.append('(iii) record count of the scene unknown')
    elif n != 0:
        fail.append('(iii) the product holds %d record(s) of the scene, want 0' % n)
