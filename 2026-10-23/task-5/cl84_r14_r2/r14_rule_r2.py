"""CL v0.84 P1: rule R14-r2 -- DRAFT_NOT_FROZEN, 待裁定.  Not a release of any item.

New version next to R14 (cl81_dev_v1/tools/r14_rule.py, 48b7227e), which stays unchanged together with its 28 test
cases and its old verdicts.  A MAPPED result here is the application of a rule revision; it is not FILTER_CONFIRMED
and not an acceptance of the missing ego.

R14 (i)-(v) are kept word for word (see r14_rule.py).  R14-r2 changes exactly two things (text in R14_R2.md):
  A. one class of allowed lines under (ii).  The exact full line
         Warning: object type in data is not a selected type for scene_id=<scene_id>
     (the print of the not-selected branch of get_interested_agents) is not an "other line" when
       - it names the item's scene_id;
       - it belongs to the contiguous run of such lines that ends right before the item's single no-center line
         (so: before the no-center line, in the same processing context, nothing else in between);
       - the type condition "the type of that object is not in the configured selected set" is established.  The
         line carries no type value, so the condition is established only by the source proof path (bound branch
         condition + configured set + context binding + unique print site, R14_R2_PROOF.json); no type value or
         object id is read, inferred or written here.  Proof missing / not closed -> UNVERIFIED; evidence that the
         type is in the selected set -> NOT_MAPPED.
     Everything else stays a (ii) failure: other wordings that merely contain "not selected", such a line after the
     no-center line or outside that run, a line of another scene inside the run, `obj_idx ... not valid`, other
     warnings.  No scene_id is listed anywhere in this rule.
  B. the evidence form for "same processing context" in (i)/(v).  A log with per-line identifiers is judged as in
     R14.  A log without them may instead rely on the combination of the bound code structure (one
     process_data_chunk(0) call, a serial loop, one StringIO for stdout and stderr; passed in as context_proof) and
     the full-text order evidence computed here from the log (progress lines strictly increasing, no scene referenced
     again after another scene).  The record keeps the fact that the log has no worker identifier; the order evidence
     alone is never taken as a single-worker proof.
Results: MAPPED / NOT_MAPPED / UNVERIFIED / NOT_APPLICABLE; a definite failure wins over UNVERIFIED (both blocked)."""
import hashlib
import re

RULE = 'R14-r2'
BASE_RULE = 'R14'
BASE_RULE_SHA256 = '48b7227efd9a8781bf5ca1a73ebb44ef1266deabd906e3068508a2d8395a0dca'
STATUS = 'DRAFT_NOT_FROZEN'
SOURCE_CATEGORY = 'EXCEPTION_IN_NATIVE_LOG'
TARGET_CATEGORY = 'NO_CENTER_OBJECTS'
NONE_TEXT = "'NoneType' object is not iterable"
NOC_RE = re.compile(r'Warning: no center objects at time step (\d+), scene_id=(.+)')
EXPORT_RE = re.compile(r'sd_nuplan_v1\.1_[0-9A-Za-z]+\.pkl')
NOT_SELECTED_PREFIX = 'Warning: object type in data is not a selected type for scene_id='
PROGRESS_RE = re.compile(r'(\d+)/(\d+) data processed')
SCENE_REF_RE = re.compile(r'scene_id=([0-9A-Za-z]+)|sd_nuplan_v1\.1_([0-9A-Za-z]+)\.pkl')
EFFECT = ('lifts only the block on starting the frozen-filter confirmation shell; the missing ego is not thereby '
          'allowed (allowance still needs the shell to confirm EGO_DROPPED)')
RESULT_NOTE = 'application of the R14-r2 rule revision; not FILTER_CONFIRMED, not an acceptance of the missing ego'
RANK = {'FAIL': 3, 'UNDECIDED': 2}
CONDITIONS = ('category', 'log_available', 'log_sha256', 'i_no_center_exactly_one', 'i_nonetype_exactly_one',
              'i_time_step_eq_anchor', 'i_nonetype_after_no_center', 'i_between_pair', 'i_v_same_context',
              'ii_r2_allowed_not_selected_lines', 'ii_r2_type_condition', 'ii_no_other_reference', 'iii_records_zero')


def log_order_evidence(lines):
    """Full-text order evidence (part B): progress lines and the order in which scenes are referenced."""
    progress = []
    for k, line in enumerate(lines):
        m = PROGRESS_RE.fullmatch(line)
        if m:
            progress.append((k + 1, int(m.group(1)), int(m.group(2))))
    runs, seen, returns = [], set(), []
    for k, line in enumerate(lines):
        for a, b in SCENE_REF_RE.findall(line):
            sid = a or b
            if runs and runs[-1] == sid:
                continue
            if sid in seen:
                returns.append({'line_no': k + 1, 'scene_id': sid})
            seen.add(sid)
            runs.append(sid)
    numbers = [n for _, n, _ in progress]
    increasing = bool(progress) and all(b > a for a, b in zip(numbers, numbers[1:]))
    denominators = sorted({d for _, _, d in progress})
    return {'progress_lines': len(progress), 'progress_first_last': [progress[0], progress[-1]] if progress else None,
            'progress_strictly_increasing': increasing, 'progress_denominators': denominators,
            'scenes_referenced': len(seen), 'scene_runs': len(runs),
            'scene_returns_after_other_scene': len(returns), 'returns_first': returns[:5],
            'ok': increasing and len(denominators) == 1 and not returns}


def evaluate(item, log_raw, log_sha256=None, context_ids=None, context_proof=None, type_proof=None,
             type_in_selected=None, ruling_basis='待裁定', order=None):
    """item: scenario_id, export_name, anchor_index (int), records_in_scene (int or None), category.
    log_raw: the whole native.log as bytes, or None when it is not available.
    log_sha256: the SHA the log must have (bound), or None.
    context_ids: None (the log carries no worker/call-context identifier) or one identifier per line.
    context_proof: None, or the code-structure part of the context evidence (R14_R2_PROOF.json `context_code_proof`);
        used only when context_ids is None.
    type_proof: None, or the source proof path of the type condition (R14_R2_PROOF.json `type_condition_proof`).
    type_in_selected: None (the log gives no type information: the production case) or {line_no: bool}, per-line
        evidence whether the object's type is in the selected set (synthetic logs only); never a type value.
    order: precomputed log_order_evidence(lines) of the same log (optional, saves recomputation)."""
    sid, name = item['scenario_id'], item['export_name']
    out = {'rule': RULE, 'rule_status': STATUS, 'base_rule': BASE_RULE, 'base_rule_sha256': BASE_RULE_SHA256,
           'scenario_id': sid, 'export_name': name, 'original_category': item.get('category'),
           'mapped_category': None, 'result': None, 'result_note': RESULT_NOTE,
           'not_satisfied': [], 'undecidable': [], 'conditions': {c: None for c in CONDITIONS}, 'lines': [],
           'context': None, 'type_condition': None, 'log_sha256': None, 'ruling_basis': ruling_basis,
           'effect_if_mapped': EFFECT}
    fail, unv, cond = out['not_satisfied'], out['undecidable'], out['conditions']

    def mark(key, result, detail=None):
        """keep the worst result per condition: FAIL > UNDECIDED > anything else (first one kept)"""
        cur = cond[key]
        if cur is not None and RANK.get(cur['result'], 1) >= RANK.get(result, 1):
            return
        cond[key] = {'result': result, 'detail': detail}

    if item.get('category') != SOURCE_CATEGORY:
        out['result'] = 'NOT_APPLICABLE'
        fail.append('category %r is not %s' % (item.get('category'), SOURCE_CATEGORY))
        mark('category', 'FAIL')
        return out
    mark('category', 'PASS')
    if log_raw is None:
        unv.append('native.log full text not available')
        mark('log_available', 'UNDECIDED')
        _records(item, fail, unv, mark)
        out['result'] = 'NOT_MAPPED' if fail else 'UNVERIFIED'
        return out
    mark('log_available', 'PASS')
    digest = hashlib.sha256(log_raw).hexdigest()
    out['log_sha256'] = digest
    if log_sha256 is not None and digest != log_sha256:
        fail.append('log SHA %s differs from the bound %s' % (digest, log_sha256))
        mark('log_sha256', 'FAIL')
    else:
        mark('log_sha256', 'PASS' if log_sha256 is not None else 'NOT_BOUND')
    lines = log_raw.decode('utf-8', errors='replace').splitlines()
    if context_ids is not None and len(context_ids) != len(lines):
        unv.append('context list length %d != line count %d' % (len(context_ids), len(lines)))
        context_ids = None

    noc = []
    for k, line in enumerate(lines):
        m = NOC_RE.fullmatch(line)
        if m and m.group(2) == sid:
            noc.append((k, int(m.group(1))))
    none_line = 'Warning: %s in %s' % (NONE_TEXT, name)
    nonetype = [k for k, line in enumerate(lines) if line == none_line]
    pair = {k for k, _ in noc} | set(nonetype)

    # (i) exactly one of each, order, time step, lines between -- as R14
    mark('i_no_center_exactly_one', 'PASS' if len(noc) == 1 else 'FAIL', len(noc))
    mark('i_nonetype_exactly_one', 'PASS' if len(nonetype) == 1 else 'FAIL', len(nonetype))
    if len(noc) != 1:
        fail.append('(i) %d no-center lines for scene_id=%s, want exactly 1' % (len(noc), sid))
    if len(nonetype) != 1:
        fail.append('(i) %d exact NoneType lines for %s, want exactly 1' % (len(nonetype), name))
    pair_ok = len(noc) == 1 and len(nonetype) == 1
    if pair_ok:
        (i, t), j = noc[0], nonetype[0]
        if t != item['anchor_index']:
            fail.append('(i) time step %d != anchor index %d' % (t, item['anchor_index']))
            mark('i_time_step_eq_anchor', 'FAIL', [t, item['anchor_index']])
        else:
            mark('i_time_step_eq_anchor', 'PASS', [t, item['anchor_index']])
        if not j > i:
            fail.append('(i) NoneType line %d is not after the no-center line %d' % (j + 1, i + 1))
            mark('i_nonetype_after_no_center', 'FAIL', [i + 1, j + 1])
            mark('i_between_pair', 'FAIL', 'order reversed')
        else:
            mark('i_nonetype_after_no_center', 'PASS', [i + 1, j + 1])
            between = range(i + 1, j)
            other = [k + 1 for k in between if any(x != name for x in EXPORT_RE.findall(lines[k]))]
            if other:
                fail.append('(i) lines of another export_name between the pair: %s' % other)
                mark('i_between_pair', 'FAIL', other)
            elif len(between):
                unv.append('(i) %d unattributed line(s) between the pair: %s' % (len(between), [k + 1 for k in between]))
                mark('i_between_pair', 'UNDECIDED', [k + 1 for k in between])
            else:
                mark('i_between_pair', 'PASS', 0)
    else:
        for key in ('i_time_step_eq_anchor', 'i_nonetype_after_no_center', 'i_between_pair'):
            mark(key, 'FAIL', 'no single pair')

    # (i)/(v) same processing context: per-line identifiers (R14) or, without them, part B
    ctx = {'per_line_identifier': context_ids is not None}
    if context_ids is not None:
        ctx['basis'] = 'per_line_identifiers'
        if not pair_ok:
            mark('i_v_same_context', 'NOT_EVALUATED', 'no single pair')
        elif context_ids[noc[0][0]] != context_ids[nonetype[0]]:
            fail.append('(i) the two lines come from different contexts (%r, %r)'
                        % (context_ids[noc[0][0]], context_ids[nonetype[0]]))
            mark('i_v_same_context', 'FAIL', 'pair contexts differ')
        else:
            mark('i_v_same_context', 'PASS', 'per-line identifiers')
    else:
        ctx['basis'] = 'code_structure_plus_full_text_order (R14-r2 B)'
        ctx['log_has_worker_identifier'] = False
        ctx['order_evidence'] = order if order is not None else log_order_evidence(lines)
        ctx['code_proof_status'] = None if context_proof is None else context_proof.get('status')
        ctx['code_proof_sha256'] = None if context_proof is None else context_proof.get('proof_sha256')
        if not pair_ok:
            mark('i_v_same_context', 'NOT_EVALUATED', 'no single pair')
        elif context_proof is None:
            unv.append('(i)/(v) the log carries no worker / call-context identifier and no code-structure context '
                       'proof was supplied; same context not decidable')
            mark('i_v_same_context', 'UNDECIDED', 'no per-line identifier, no code-structure proof')
        elif context_proof.get('status') != 'CLOSED':
            unv.append('(i)/(v) code-structure context proof not closed: %s' % context_proof.get('open_links'))
            mark('i_v_same_context', 'UNDECIDED', 'code-structure proof not closed')
        elif not ctx['order_evidence']['ok']:
            oe = ctx['order_evidence']
            unv.append('(i)/(v) full-text order evidence does not hold (progress strictly increasing=%s, '
                       'denominators=%s, scene returns=%d)' % (oe['progress_strictly_increasing'],
                                                               oe['progress_denominators'],
                                                               oe['scene_returns_after_other_scene']))
            mark('i_v_same_context', 'UNDECIDED', 'order evidence does not hold')
        else:
            mark('i_v_same_context', 'PASS', 'code-structure proof CLOSED + order evidence holds')
    out['context'] = ctx

    # R14-r2 A: the contiguous run of exact not-selected lines ending right before the single no-center line
    run = []
    if len(noc) == 1:
        own = NOT_SELECTED_PREFIX + sid
        k = noc[0][0] - 1
        while k >= 0 and lines[k] == own and (context_ids is None or context_ids[k] == context_ids[noc[0][0]]):
            run.append(k)
            k -= 1
        run.reverse()
    tc = {'needed': bool(run), 'basis': None, 'proof_status': None, 'proof_sha256': None,
          'type_values_output': False}
    if run:
        ev = type_in_selected or {}
        in_sel = [k + 1 for k in run if ev.get(k + 1) is True]
        if in_sel:
            fail.append('(ii) R14-r2: evidence that the object type is in the selected set for line(s) %s; such a '
                        'line is not the allowed not-selected warning' % in_sel)
            mark('ii_r2_type_condition', 'FAIL', in_sel)
            tc['basis'] = 'per-line type evidence'
            run = [k for k in run if k + 1 not in in_sel]
        elif all(ev.get(k + 1) is False for k in run):
            tc['basis'] = 'per-line type evidence'
            mark('ii_r2_type_condition', 'PASS', tc['basis'])
        else:
            tc['basis'] = 'source proof path (bound branch + configured set + context binding + unique print site)'
            tc['proof_status'] = None if type_proof is None else type_proof.get('status')
            tc['proof_sha256'] = None if type_proof is None else type_proof.get('proof_sha256')
            if type_proof is None:
                unv.append('(ii) R14-r2: the log gives no type value; the type condition needs the source proof path, '
                           'none supplied')
                mark('ii_r2_type_condition', 'UNDECIDED', 'no proof')
            elif type_proof.get('status') != 'CLOSED' or type_proof.get('text') != NOT_SELECTED_PREFIX:
                unv.append('(ii) R14-r2: type-condition proof path not closed: %s' % type_proof.get('open_links'))
                mark('ii_r2_type_condition', 'UNDECIDED', 'proof not closed')
            else:
                mark('ii_r2_type_condition', 'PASS', 'proof CLOSED')
        mark('ii_r2_allowed_not_selected_lines', 'PASS', len(run))
    else:
        mark('ii_r2_type_condition', 'NOT_NEEDED')
        mark('ii_r2_allowed_not_selected_lines', 'NOT_NEEDED', 0)
    out['type_condition'] = tc
    allowed = set(run)

    out['lines'] = [{'line_no': k + 1, 'text': lines[k]} for k in sorted(pair)]
    out['lines'] += [{'line_no': k + 1, 'text': lines[k], 'r2_allowed_not_selected': True} for k in sorted(allowed)]
    # (ii) nothing else references the scene
    extra = [k + 1 for k, line in enumerate(lines) if k not in pair and k not in allowed and (sid in line or name in line)]
    if extra:
        fail.append('(ii) other lines reference scene_id/export_name: %s' % extra)
        out['lines'] += [{'line_no': k, 'text': lines[k - 1], 'extra': True} for k in extra]
        mark('ii_no_other_reference', 'FAIL', extra)
    else:
        mark('ii_no_other_reference', 'PASS', 0)
    out['lines'].sort(key=lambda r: r['line_no'])
    out['allowed_not_selected_count'] = len(allowed)
    # (iii)
    _records(item, fail, unv, mark)

    out['result'] = 'NOT_MAPPED' if fail else 'UNVERIFIED' if unv else 'MAPPED'
    if out['result'] == 'MAPPED':
        out['mapped_category'] = TARGET_CATEGORY
    return out


def _records(item, fail, unv, mark):
    n = item.get('records_in_scene')
    if n is None:
        unv.append('(iii) record count of the scene unknown')
        mark('iii_records_zero', 'UNDECIDED')
    elif n != 0:
        fail.append('(iii) the product holds %d record(s) of the scene, want 0' % n)
        mark('iii_records_zero', 'FAIL', n)
    else:
        mark('iii_records_zero', 'PASS', 0)
