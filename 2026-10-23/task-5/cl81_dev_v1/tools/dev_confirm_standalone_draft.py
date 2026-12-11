"""CL v0.81 P1(e): standalone dev filter-confirmation outside the driver -- LOCAL DRAFT, DRAFT_NOT_FROZEN, not deployed.

Finding (serial_driver v4 567968a6): the confirmation shell exists only inside run_dev_batch -> dev_judgement
(L484-L512); main() accepts run|launch|accept-residual|launch-accept (L1365-L1371) and nothing starts DEVFILTER on
an existing product.  The worker dev_filter_confirm.py (c2751410) is itself plan-driven and product-independent.
This draft is the minimum a standalone entry needs, analogous to accept_residual (L1200-L1335), as pure functions:
  start_gate        -- the reviewed rule unchanged: the shell may start only if no blocking category remains; an
                       EXCEPTION_IN_NATIVE_LOG item counts as unblocked only with an R14 result MAPPED and a bound
                       ruling (R14 itself is 待裁定); UNVERIFIED / NOT_MAPPED keep the shell from starting;
  residual_problems -- the dev-v1 product read-only: residual tree_state from HANDOFF stop.close_held.residual
                       (handoff_binding), ledger row CLOSED_RESIDUAL with the billed bytes, no process referencing it;
  request_all       -- the DEVFILTER request for ALL 783 missing egos (dev_judgement L485-L489 verbatim), not only 14;
  plan_for          -- serial_driver.devfilter_plan unchanged, write domain = a control-dir folder, never the product;
  post_rows         -- two separate records per ego, both may hold at once:
                       filter:      the frozen trajectory_filter verdict + reason codes derived from its recorded input
                                    (base_dataset c190bd89 L1004/L1006/L1008/L1010);
                       anchor_step: validity at the anchor step and the object-type condition
                                    (get_interested_agents L660 / L663; CONFIG object_type ['VEHICLE']);
                       an ego counts as confirmed only with verdict EGO_DROPPED, matching ids and consistent reasons;
                       everything else stays blocked; no ego is confirmed by default.
No ledger write, no acceptance record, no change to the dev judgement semantics.  New ledger semantics (e.g. an
ACCEPTANCE-like record for dev) are listed in CONFIRM_SHELL_REVIEW_DRAFT.md only, not adopted here."""
import posixpath

ALLOWED_WITHOUT_RULING = ('FILTER_SILENT', 'NO_CENTER_OBJECTS')
R14_SOURCE = 'EXCEPTION_IN_NATIVE_LOG'
FILTER_CODES = {  # c190bd89 line -> code (the frozen filter's own order; all are evaluated, not only the first)
    1004: 'F_TYPE_NOT_VEHICLE_PEDESTRIAN_CYCLIST', 1006: 'F_VALID_RATIO_LT_0_5',
    1008: 'F_VEHICLE_MOVING_DISTANCE_LT_2M', 1010: 'F_NOT_VALID_AT_ANCHOR'}
SELECTED_TYPES = ('VEHICLE',)  # W.CONFIG object_type (E 74afc0e0 L42)


def start_gate(items, r14, ruling):
    """items: the receipt's ego_missing entries; r14: {(scenario_id, export_name): R14 result dict};
    ruling: None or {'ruling_id': str, 'r14_items': [[scenario_id, export_name], ...]}."""
    problems = []
    ruled = {tuple(x) for x in (ruling or {}).get('r14_items', [])}
    for e in items:
        cat, key = e['category'], (e['scenario_id'], e['export_name'])
        if cat in ALLOWED_WITHOUT_RULING:
            continue
        if cat != R14_SOURCE:
            problems.append('%s: blocking category %s' % (key[0], cat))
            continue
        res = (r14.get(key) or {}).get('result')
        if res != 'MAPPED':
            problems.append('%s: R14 result %s' % (key[0], res))
        elif not (ruling and ruling.get('ruling_id') and key in ruled):
            problems.append('%s: R14 MAPPED but no bound ruling' % key[0])
    return problems


def residual_problems(binding, product_tree_state, ledger_row, product_references):
    problems = []
    if not binding or not binding.get('tree_state_sha256'):
        return ['no residual binding (HANDOFF stop.close_held.residual.tree_state_sha256)']
    if (product_tree_state or {}).get('tree_state_sha256') != binding['tree_state_sha256']:
        problems.append('product tree_state differs from the close_held residual')
    if not ledger_row or ledger_row.get('state') != 'CLOSED_RESIDUAL':
        problems.append('ledger state %s, want CLOSED_RESIDUAL' % (ledger_row and ledger_row.get('state')))
    elif (ledger_row.get('token'), ledger_row.get('actual_written_bytes'), ledger_row.get('output_root')) != (
            binding['token'], binding['committed_residual_bytes'], binding['output_root']):
        problems.append('ledger row differs from the billed residual')
    if product_references is None or product_references:
        problems.append('a process references the product dir (or the check could not run)')
    return problems


def request_all(items, scenes, scenario_root):
    """dev_judgement L485-L489, verbatim expression, over every missing ego."""
    return [{'export_name': e['export_name'], 'path': scenes[(e['recording_id'], e['actual_anchor_timestamp_us'])]['path'],
             'sha256': scenes[(e['recording_id'], e['actual_anchor_timestamp_us'])]['sha256'],
             'scenario_id': e['scenario_id'], 'sdc_id': e['sdc_id'],
             'mapping_dir': posixpath.relpath(posixpath.dirname(scenes[(e['recording_id'], e['actual_anchor_timestamp_us'])]['path']),
                                              scenario_root)} for e in items]


def plan_for(S, bcfg, request, devdir):
    plan, worker = S.devfilter_plan(bcfg, request, devdir)
    return plan, worker


def filter_reasons(sdc_input):
    if not sdc_input:
        return None
    codes = []
    typ = sdc_input.get('type')
    if typ not in ('VEHICLE', 'PEDESTRIAN', 'CYCLIST'):
        codes.append(FILTER_CODES[1004])
    vl, tl = sdc_input.get('valid_length'), sdc_input.get('track_length')
    if vl is None or not tl or vl / tl < 0.5:
        codes.append(FILTER_CODES[1006])
    md = sdc_input.get('moving_distance')
    if typ == 'VEHICLE' and (md is None or md < 2.0):
        codes.append(FILTER_CODES[1008])
    if not (sdc_input.get('valid_at_current') or 0) > 0:
        codes.append(FILTER_CODES[1010])
    return codes


def post_rows(items, request, result_rows):
    """One record per missing ego; result_rows from dev_filter_result.json (order = request order)."""
    problems = []
    if [r.get('export_name') for r in result_rows] != [r['export_name'] for r in request]:
        problems.append('result rows do not match the request order')
        result_rows = [None] * len(items)
    out = []
    for e, row in zip(items, result_rows):
        rec = {'scenario_id': e['scenario_id'], 'export_name': e['export_name'], 'recording_id': e['recording_id'],
               'actual_anchor_timestamp_us': e['actual_anchor_timestamp_us'], 'receipt_category': e['category'],
               'filter': None, 'anchor_step': None, 'confirmed_filter_drop': False, 'blocked': True}
        if row is not None:
            inp = row.get('sdc_filter_input')
            reasons = filter_reasons(inp)
            verdict = row.get('verdict')
            if verdict == 'EGO_DROPPED':
                consistency = 'OK' if reasons else 'DROPPED_WITHOUT_DERIVED_REASON' if reasons == [] else 'NO_INPUT'
            elif verdict == 'EGO_KEPT':
                consistency = 'OK' if reasons == [] else 'KEPT_WITH_DERIVED_REASON' if reasons else 'NO_INPUT'
            else:
                consistency = 'NOT_APPLICABLE'
            rec['filter'] = {'invoked': row.get('filter_invoked'), 'verdict': verdict,
                             'reason_codes_derived_from_recorded_input': reasons, 'consistency': consistency,
                             'preprocess_error': row.get('preprocess_error'), 'sdc_filter_input': inp}
            rec['anchor_step'] = {
                'valid_at_anchor': None if not inp else (inp.get('valid_at_current') or 0) > 0,
                'object_type': None if not inp else inp.get('type'),
                'type_selected': None if not inp else inp.get('type') in SELECTED_TYPES,
                'source': 'dev_filter_confirm c2751410 L66-L70 sdc_input (summary type; track_infos object_type not recorded)'}
            ids_ok = row.get('scenario_id') == e['scenario_id'] and row.get('sdc_id') == e['sdc_id']
            rec['confirmed_filter_drop'] = verdict == 'EGO_DROPPED' and ids_ok and consistency == 'OK'
            rec['blocked'] = not rec['confirmed_filter_drop']
        out.append(rec)
    return out, problems
