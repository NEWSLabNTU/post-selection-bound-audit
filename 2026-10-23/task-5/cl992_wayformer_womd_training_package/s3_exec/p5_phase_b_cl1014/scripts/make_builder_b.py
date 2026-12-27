"""CL1014-05 phase B: build_eval_wf_b.py = p5code_r4b/build_eval_wf_r4.py (550d5a6f) with the release's changes only:
(1) ALLOWED_WRITE_PREFIX = the phase B folder; (2) the start access line before the first scene is opened, and an end
line when the scan stops the run (the end line after a completed build is written by end_line.py after the readback);
(3) the release's additional reading: at base_dataset line 788, whether the 384th and 385th sorted distances of the ego
row are equal (read from the argsort result; the result itself is unchanged); (4) pid and scan deserialization count in
the receipt.  mode build, 20 converted shards and the same builder_config.json are set in the plan, not here."""
import hashlib, pathlib
here = pathlib.Path(__file__).resolve().parent
src_path = here.parents[1] / 'p5_phase_a_cl1014' / 'scripts' / 'p5code_r4b' / 'build_eval_wf_r4.py'
src = src_path.read_text(encoding='utf-8')
assert hashlib.sha256(src.encode()).hexdigest() == '550d5a6f14e5248fc3ff0f2d79025f784ffd50844b9d88d87a9c74e0dc2edfc9'
def rep(a, b):
    global src
    assert src.count(a) == 1, a
    src = src.replace(a, b)
rep('"""CL1014 Wayformer WOMD P5 builder (r4:', '"""CL1014 Wayformer WOMD P5 builder (phase B, CL1014-05: phase B folder, access lines, line-788 cut-tie reading; r4:')
rep('usage: python -B -s build_eval_wf_r4.py', 'usage: python -B -s build_eval_wf_b.py')
rep("ALLOWED_WRITE_PREFIX = Path('/mnt/evo/thsxw/womd_train/cl992_p5_rehearsal')   # CL1014 access block (P5)",
    "ALLOWED_WRITE_PREFIX = Path('/mnt/evo/thsxw/womd_eval/wf_eval_inputs_cl1014')   # CL1014-05 access block (phase B)\n"
    "ACCESS_LOG = ALLOWED_WRITE_PREFIX / 'INPUT_PROCESS_ACCESS.jsonl'\n"
    "ACCESS_PURPOSE = 'Wayformer WOMD evaluation inputs (history and map); futures cleared right after deserialization; no evaluation future field stored'\n"
    "ACCESS_FILE_SET = '/mnt/evo/thsxw/womd_eval/formal_v1/converted/*/raw_identity.jsonl referenced converted_file (registered windows only)'\n"
    "CURRENT = {'key': None}           # the window being processed (for the line-788 reading)\n"
    "CUT = 384                        # num_of_src_polylines (MAP_SHAPE[0])\n"
    "EMPTY = 1e10                     # distance base_dataset gives to empty segments (line 787)")
rep("def sha_bytes(b):", '''def access_line(kind, **fields):
    row = dict(access_accounting='build, not a read', kind=kind, pid=os.getpid(), purpose=ACCESS_PURPOSE,
               file_set=ACCESS_FILE_SET, time=datetime.datetime.now().astimezone().isoformat(), **fields)
    with ACCESS_LOG.open('x' if kind == 'start' else 'a', encoding='utf-8') as h:
        h.write(json.dumps(row, sort_keys=True, ensure_ascii=False) + '\\n')
    print('ACCESS_LINE ' + json.dumps(row, sort_keys=True, ensure_ascii=False), flush=True)


def sha_bytes(b):''')
rep("        path, sdc = sources[key]\n        scene = read_scenario(str(path.parent), {path.name: ''}, path.name)\n        count += 1\n",
    "        path, sdc = sources[key]\n        CURRENT['key'] = key\n        scene = read_scenario(str(path.parent), {path.name: ''}, path.name)\n        count += 1\n")
rep("            path, sdc = sources[key]\n            mapping = {path.name: ''}\n",
    "            path, sdc = sources[key]\n            CURRENT['key'] = key\n            mapping = {path.name: ''}\n")
rep('''    calls = collections.Counter()
''', '''    calls = collections.Counter()
    cut_ties = {}   # window key -> reading at line 788 (first call per window, i.e. the scan pass)
''')
rep('''        calls[line] += 1
        return scalar_argsort.argsort(a, axis)

    proxy.argsort = argsort
    base.np = proxy
    return calls
''', '''        calls[line] += 1
        out = scalar_argsort.argsort(a, axis)
        if line == 788 and CURRENT['key'] not in cut_ties:
            d = real.asarray(a)
            rows = []
            for r in range(d.shape[0]):
                n = d.shape[-1]
                if n <= CUT:
                    rows.append({'columns': int(n), 'tie_at_cut': False})
                    continue
                v384, v385 = float(d[r, out[r, CUT - 1]]), float(d[r, out[r, CUT]])
                group = real.flatnonzero(d[r] == v384)
                kept = int(real.isin(group, out[r, :CUT]).sum())
                rows.append({'columns': int(n), 'tie_at_cut': v384 == v385, 'empty': v384 >= EMPTY,
                             'd384': v384, 'd385': v385, 'tie_group': int(group.size), 'tie_kept': kept})
            cut_ties[CURRENT['key']] = rows
        return out

    proxy.argsort = argsort
    base.np = proxy
    return calls, cut_ties
''')
rep("    sources = sources_for(plan, keys)\n",
    "    access_line('start', registered_windows=len(keys), window_manifest_sha256=plan['window_list_sha256'],\n"
    "                output_scope=str(ALLOWED_WRITE_PREFIX), output_future_field_count=0)\n"
    "    sources = sources_for(plan, keys)\n")
rep("    ARGSORT_CALLS = install_scalar_argsort(base)\n", "    ARGSORT_CALLS, CUT_TIES = install_scalar_argsort(base)\n")
rep('''    for row in listed:
        print('LISTED ' + json.dumps(row, sort_keys=True), flush=True)
    if listed:
        print('STOPPED %d listed windows; no cache written; target not created: %s' % (len(listed), target), flush=True)
        raise SystemExit(4)
''', '''    for row in listed:
        print('LISTED ' + json.dumps(row, sort_keys=True), flush=True)
    real_ties = sorted(k for k, rows in CUT_TIES.items() if any(r['tie_at_cut'] and not r['empty'] for r in rows))
    empty_ties = sorted(k for k, rows in CUT_TIES.items() if any(r['tie_at_cut'] and r['empty'] for r in rows))
    over_cut = sum(1 for rows in CUT_TIES.values() if any(r['columns'] > CUT for r in rows))
    print('CUT_TIE_788 windows_read=%d windows_over_384_columns=%d tie_at_cut_nonempty=%d tie_at_cut_empty_padding=%d'
          % (len(CUT_TIES), over_cut, len(real_ties), len(empty_ties)), flush=True)
    for k in real_ties:
        print('CUT_TIE ' + json.dumps({'key': k, 'rows': CUT_TIES[k]}, sort_keys=True), flush=True)
    if listed:
        print('STOPPED %d listed windows; no cache written; target not created: %s' % (len(listed), target), flush=True)
        access_line('end', registered_windows=len(keys), window_manifest_sha256=plan['window_list_sha256'],
                    deserialized_scenarios=scanned, stored_scenarios=0, output_future_field_count=0,
                    outcome='stopped by the scan rule; no cache written')
        raise SystemExit(4)
''')
rep("    receipt = {'started': started,", "    receipt = {'pid': os.getpid(), 'scan_deserialized_scenes': scanned,\n"
    "               'cut_tie_788': {'windows_read': len(CUT_TIES), 'windows_over_384_columns': over_cut,\n"
    "                               'tie_at_cut_nonempty': real_ties, 'tie_at_cut_empty_padding': len(empty_ties)},\n"
    "               'started': started,")
out = here.parent / 'code' / 'build_eval_wf_b.py'
with open(out, 'w', encoding='utf-8', newline='\n') as h: h.write(src)
print('build_eval_wf_b.py', hashlib.sha256(out.read_bytes()).hexdigest())
