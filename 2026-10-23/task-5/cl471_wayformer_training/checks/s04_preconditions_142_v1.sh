# CL471 supplement 04, read-only on 142: deployed SHAs, cited lines, and in-memory probes of the deployed entry's config checks.
nvidia-smi -L >/dev/null
W=/home/thsxw/wf_train
echo "### SHA"
cd $W && sha256sum tools/formal_daemon.py tools/make_frozen.py tools/make_config.py entry/*.py
sha256sum /tmp3/thsxw_wf/cl471/code/repack_daemon.sh | sed 's#/tmp3/thsxw_wf/cl471/code/##'
echo "### occurrences of the plan total in the launch code"
grep -nE '705832|705_832|705,832' tools/formal_daemon.py tools/make_frozen.py tools/make_config.py entry/*.py /tmp3/thsxw_wf/cl471/code/repack_daemon.sh || echo NONE
show() { echo "--- $1:$2"; sed -n "${2}p" "$W/$1"; }
echo "### lines: condition 1"
grep -nE "SHA256SUMS_LZF|GATES_PASSED|len\(prods\)|def products|glob\.glob\('/tmp3|prepare\(s\)|if a and b|if all\(o\[0\]" tools/formal_daemon.py
grep -nE "len\(keys\)|rows\.append" tools/make_frozen.py
grep -nE "h_count|expected_total" entry/entry_samples.py
show entry/entry_config.py 81,104
show entry/train_entry.py 567,568
grep -n "ge 20" /tmp3/thsxw_wf/cl471/code/repack_daemon.sh
echo "### lines: condition 2"
grep -nE "train_batch_size|'max_epochs'|'devices'|^ENTRY =" tools/make_config.py
grep -nE "make_config\.py" tools/formal_daemon.py
grep -nE "FIXED_MAX_EPOCHS|train_batch_size" entry/entry_config.py
grep -nE "FIXED_MAX_EPOCHS|train_batch_size" entry/train_entry.py
grep -nE "FORMAL_ROW_FIELDS =|APPLICATION_ROW_FIELDS =" -A1 entry/entry_ledger.py
echo "### probes (memory only)"
export PYTHONDONTWRITEBYTECODE=1 CUDA_VISIBLE_DEVICES=
/home/thsxw/cl464/venv310/bin/python -B - /tmp3/thsxw_wf/cl471/rehearsal_20261122T174843/configs/formal-s20261006-v1.r_now.json <<'PY'
import copy, json, sys
sys.path.insert(0, '/home/thsxw/wf_train/entry')
import entry_config
doc = json.load(open(sys.argv[1], encoding='utf-8'))
roots = doc['fields']['train_roots']['value']
def probe(name, field=None, value=None):
    d = copy.deepcopy(doc)
    if field:
        d['fields'][field]['value'] = value
    try:
        v = entry_config.resolve(d, 'train')
        entry_config.check_flow(v, 'train', 'train')
        print('PROBE', name, 'ACCEPTED', 'roots', len(v['train_roots']), 'records', sum(r['h_count'] for r in v['train_roots']), 'batch', v['train_batch_size'], 'epochs', v['max_epochs'])
    except Exception as exc:
        print('PROBE', name, 'REFUSED', getattr(exc, 'problems', exc))
probe('P1 as rehearsed')
probe('P2 one root only', 'train_roots', roots[:1])
probe('P3 first count one short', 'train_roots', [dict(roots[0], h_count=roots[0]['h_count'] - 1)] + roots[1:])
probe('P4 batch 64', 'train_batch_size', 64)
probe('P5 max_epochs 100', 'max_epochs', 100)
PY
echo "### state"
date -Iseconds
echo "sums=$(test -e /tmp3/thsxw_wf/repack/lzf/SHA256SUMS_LZF.txt && echo yes || echo no) ok=$(ls /tmp3/thsxw_wf/repack/markers | grep -c '\.ok$') train_entry_procs=$(pgrep -fc '[t]rain_entry.py')"
cat $W/daemon_state.json; echo
pgrep -fa '[f]ormal_daemon[.]py'
