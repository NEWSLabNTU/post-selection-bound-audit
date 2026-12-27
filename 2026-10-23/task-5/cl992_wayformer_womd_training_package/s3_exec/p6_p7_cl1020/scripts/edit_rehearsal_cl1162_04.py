from pathlib import Path
f = Path('code/cl1162_rehearsal/rehearse_cl1162.py')
s = f.read_bytes().decode()
def sub(a, b):
    global s
    assert s.count(a) == 1, a
    s = s.replace(a, b)
sub("    return {f.relative_to(place).as_posix(): sha(f.read_bytes()) for f in place.rglob('*') if f.is_file() and f.relative_to(place).parts[0].startswith('s08_')}\n",
    "    return place, data, {f.relative_to(place).as_posix(): sha(f.read_bytes()) for f in place.rglob('*') if f.is_file() and f.relative_to(place).parts[0].startswith('s08_')}\n"
    "\n\nMAY_DIFFER = {'time', 'finished', 'pid', 'seconds', 'one_window_per_batch', 'reference', 'same_batches_again', 'forward_and_write_seconds', 'rows_per_second', 'params_sha256', 'reference_seal_sha256',\n"
    "              'ledger_seal_sha256', 'zero_gates_seal_sha256', 'input_gates_seal_sha256'}\n"
    "\n\ndef leaves(x, at=()):\n"
    "    if isinstance(x, dict):\n        return [y for k in sorted(x) for y in leaves(x[k], at + (k,))]\n"
    "    if isinstance(x, list):\n        return [y for i, v in enumerate(x) for y in leaves(v, at + (i,))]\n    return [(at, x)]\n"
    "\n\ndef other_fields(a, b):\n"
    "    \"\"\"Fields of two records (path, value lists) that differ and are neither a time, a pid nor the digest of a file that holds one; paths are compared after the places were named.\"\"\"\n"
    "    if [k for k, _ in a] != [k for k, _ in b]:\n        return ['another structure']\n"
    "    return ['/'.join(map(str, k)) for (k, u), (_, v) in zip(a, b) if u != v and k[-1] not in MAY_DIFFER and not (k[0] == 'files' and k[1] in ('HEADER.json', 'START.json', 'FILES.sha256'))]\n")
sub("    a, b = real_once('real_released_place', False), real_once('real_elsewhere', True)\n", "    (pa, da, a), (pb, db, b) = real_once('real_released_place', False), real_once('real_elsewhere', True)\n")
sub("    check('real_every_array_file_byte_identical', len(arrays) > 100 and not any(n in differ for n in arrays), '%d array files; %d files differ, named %s' % (len(arrays), len(differ), sorted({n.rsplit('/', 1)[-1] for n in differ})))\n",
    "    want = ['s08_reference_xy30/%s' % p.name for p in (pa / 's08_reference_xy30').glob('*.npy')]\n"
    "    for i in pa.glob('s08_*/**/INDEX.json'):\n        want += [(i.parent / r['file']).relative_to(pa).as_posix() for r in json.loads(i.read_bytes())['windows']]\n"
    "    sets = {n.split('/')[0] for n in arrays}\n"
    "    check('real_array_files_are_the_ones_the_indexes_list', sorted(arrays) == sorted(want) and sets == {'s08_' + n for n in ALL} - {'s08_zero_gates'}, '%d in %d folders' % (len(arrays), len(sets)))\n"
    "    check('real_every_array_file_byte_identical', not any(n in differ for n in arrays), '%d array files; %d files differ, named %s' % (len(arrays), len(differ), sorted({n.rsplit('/', 1)[-1] for n in differ})))\n"
    "    named = lambda f, place, data: leaves(json.loads(f.read_text().replace(str(place), '<sets>').replace(str(data), '<p7>')))\n"
    "    bad, some = [], None\n"
    "    for n in differ:\n        if n.endswith('.json'):\n            x, y = named(pa / n, pa, da), named(pb / n, pb, db)\n            bad += [n + ': ' + k for k in other_fields(x, y)]\n"
    "            some = (x, y) if n == 's08_N2_a1/START.json' else some\n"
    "    check('real_records_differ_only_in_times_and_digests', bad == [], str(bad)[:600])\n"
    "    x, y = some\n    moved = [(k, .5 if k[-1] == 'amplitude_index' else v) for k, v in y]\n"
    "    check('n2_an_altered_field_of_a_record_is_found', [k.rsplit('/', 1)[-1] for k in other_fields(x, moved)] == ['amplitude_index'], str(other_fields(x, moved)))\n")
f.write_bytes(s.encode())
