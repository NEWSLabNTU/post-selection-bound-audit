# CL471 supplement 05, read-only facts on 142 (open_run writes nothing: it only tests paths and free space).
nvidia-smi -L >/dev/null
export PYTHONDONTWRITEBYTECODE=1
date -Iseconds
echo "### P: deployed LocalBudgetBackend.open_run with the formal write_domain as it stands"
/home/thsxw/cl464/venv310/bin/python -B - <<'PY'
import os, sys
sys.path.insert(0, '/home/thsxw/wf_train/entry')
import entry_budget
for domain in ('/tmp3/thsxw_wf/train', '/tmp3/thsxw_wf/gates'):
    b = entry_budget.LocalBudgetBackend(domain + '/probe-never-created', 40 << 30, 150000000000, domain)
    try:
        b.open_run()
        print('write_domain', domain, 'exists', os.path.isdir(domain), '-> OPEN_OK')
    except Exception as exc:
        print('write_domain', domain, 'exists', os.path.isdir(domain), '-> REFUSED', type(exc).__name__, exc)
    print('  created anything:', os.path.exists(domain + '/probe-never-created'))
PY
echo "### gate config"
sha256sum /home/thsxw/wf_train/configs/gate2b_s1_pin.json
echo "@@GATECFG"; base64 -w0 /home/thsxw/wf_train/configs/gate2b_s1_pin.json; echo
echo "### frozen dir"
ls /home/thsxw/wf_train/frozen
echo "### signal handling in the installed libraries"
P=/home/thsxw/cl464/venv310/lib/python3.10/site-packages
grep -n "SIGTERM\|received_sigterm" $P/pytorch_lightning/trainer/connectors/signal_connector.py $P/pytorch_lightning/loops/training_epoch_loop.py | head -24
sed -n '/def _sigterm_notifier_fn/,/^    def /p' $P/pytorch_lightning/trainer/connectors/signal_connector.py | head -20
sed -n '/def _sigterm_handler_fn/,/^    def /p' $P/pytorch_lightning/trainer/connectors/signal_connector.py | head -20
grep -n "SIGTERMException" -A3 $P/pytorch_lightning/trainer/call.py | head -24
grep -n "getppid" $P/torch/utils/data/_utils/worker.py | head
