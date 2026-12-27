"""full_job.sh: the start check's arrays are made once, in the common part; two lanes that begin together would both write them. The test counts them and starts both lanes together."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def sub(p, pairs):
    s = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert s.count(a) == 1, (p.name, s.count(a), a); s = s.replace(a, b)
    p.write_bytes(s.encode()); print(p.name, 'edited', len(pairs))
sub(H / 'code/full_job.sh', [
 ("  common) export CL1148_SET=full_v1; step common", "  common) export CL1148_SET=$START; step start_common \"$H/code/ego_arrays.py\" arrays training-00008 66 || exit $?\n    export CL1148_SET=full_v1; step common"),
 ("    export CL1148_SET=$START\n    step \"start_common_$M\" \"$H/code/ego_arrays.py\" arrays training-00008 66 || exit $?\n    export CUDA_VISIBLE_DEVICES=$GPU\n", "    export CL1148_SET=$START CUDA_VISIBLE_DEVICES=$GPU\n"),
 ("#   common: model-independent arrays of all ego records, 100 roots, CPU\n", "#   common: model-independent arrays: the trial's 66 records for the start check, then all ego records, 100 roots, CPU; run once per start, never by two lanes at a time\n"),
])
sub(H / 'tools/test_wait_full.py', [
 ("case('03_common_once_before_both', (1, True), (sum('arrays-all' in x for x in c), c[0].startswith('ego_arrays.py arrays-all')))", "case('03_arrays_once_before_both', ['ego_arrays.py arrays training-00008 66 | set=start_01 card=none path=none', 'ego_arrays.py arrays-all | set=full_v1 card=none path=none'], [x for x in c if x.startswith('ego_arrays')]); case('03b_first', True, c[0].startswith('ego_arrays.py') and c[1].startswith('ego_arrays.py'))\n    w = C / 'J/logs_full'; case('03c_no_log_written_twice', 1, max(int(x.name.split('.')[1]) for x in w.glob('*.log')))"),
])
