"""The faults put into copies. name -> [(module, [(old text, new text), ...]), ...]"""
FLAGS = lambda how: [('staged_r10', [
    ("for part in ('F_statistics','F_projection','F_profile','F_endpoint','C_profile'):", "for part in ('F_statistics','F_acted','F_projection','F_profile','F_endpoint','C_profile'):"),
    ("                g,_=unpack(read(arm),receipts[arm],seed,arm)", "                g,w_=unpack(read(arm),receipts[arm],seed,arm)"),
    ("                if part=='F_statistics':out.gate=fields31.back(g['table'])", "                if part=='F_statistics':out.gate=fields31.back(g['table'])\n                elif part=='F_acted':out.flags=w_.get('S|F0')"),
    ("            doc['records']={str(s)", "            doc['last']={str(s):" + how + " for s in three.SEEDS if getattr(parts[s],'flags',None) is not None}\n            doc['records']={str(s)")])]
COUNTS = "acted=int(v.sum()),abstained=int((can&~v).sum()),not_replaceable=int((~can).sum())"
SAME = "if {(have[s]['windows'], have[s]['order_sha256']) for s in passers} == {(len(ids), C.ids_digest(ids))}:"
ALT = {
    'none': [],
    'gains': [('staged_r10', [("    acted=z.fit.acted\n", "    acted={k:v!=z.fit.totals['baseline'] for k,v in z.fit.totals.items() if k!='baseline'}\n")])],
    'merged': [('staged_r10', [(COUNTS, "acted=int(v.sum()),abstained=int((~v).sum()),not_replaceable=0")])],
    'merged_entry': [('staged_r10', [(COUNTS, "acted=int(v.sum()),not_acted=int((~v).sum())")])],
    'joint_list': FLAGS("parts[s].flags.tolist()"),
    'joint_text': FLAGS("''.join(str(int(x)) for x in parts[s].flags)"),
    'joint_words': FLAGS("''.join('AN'[int(1-x)] for x in parts[s].flags)"),
    'joint_keys': FLAGS("{'w%d'%i:float(x) for i,x in enumerate(parts[s].flags)}"),
    'joint_acting': FLAGS("{'w%d'%i:'' for i,x in enumerate(parts[s].flags) if x}"),
    'pooled_kept': [('endpoint40', [(SAME, "if True:")])],
    'pooled_same_count': [('endpoint40', [(SAME, "if {have[s]['windows'] for s in passers} == {len(ids)}:")])],
    'pooled_seeds_only': [('endpoint40', [(SAME, "if len({(have[s]['windows'], have[s]['order_sha256']) for s in passers}) == 1:")])],
    'pooled_no_band': [('endpoint40', [("                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ')",
                                        "                out['pooled'] = {k: dict(v, ci95=None) for k, v in pooled(have, passers, len(ids)).items()}\n                out.update(status='failed', failure=dict(stage='joint', category='window_lists_differ')")])],
    'absent0': [('projection39', [("ABSENT = {'fixed6': 'absent: not computed, a choice of scope'", "ABSENT = {'fixed6': 0")])],
    'one_reason_out': [('projection39', [("ABSENT = {'fixed6': 'absent: not computed, a choice of scope', ", "ABSENT = {")])],
}
ALT['gains_but_C'] = [('staged_r10', [("    acted=z.fit.acted\n", "    acted={k:v!=z.fit.totals['baseline'] if k!='C|F0' else z.fit.acted[k] for k,v in z.fit.totals.items() if k!='baseline'}\n")])]
ALT['fix_markers'] = [('check_extra40', [("        if isinstance(x, list) and len(x) > LONGEST:", "        if isinstance(x, list) and len(x) > LONGEST and not (kind == 'projection' and k == 'suppressed' and all(isinstance(v, str) for v in x)):")])]
ALT['no_contents'] = [('check_extra40', [("    return ['%s: %s' % (N[kind], x) for x in sorted(set(bad))]\n", "    return []\n")])]
ALT['no_counts_rule'] = [('check_records40', [("        if h['counts'][k] != dict(acted=int(x.sum()), abstained=int((can & ~x).sum()), not_replaceable=int((~can).sum())):", "        if False:")])]
