# CL471 supplement 05 item 5: read-only code facts for the written stop method (nothing is signalled).
nvidia-smi -L >/dev/null
L=/home/thsxw/cl464/venv310/lib/python3.10/site-packages/pytorch_lightning
echo "### exceptions"; grep -n "class SIGTERMException" -A6 $L/utilities/exceptions.py
echo "### call.py"; grep -n "def _call_and_handle_interrupt" -A42 $L/trainer/call.py; grep -n "def _interrupt" -A16 $L/trainer/call.py
echo "### signal_connector"; sed -n '55,72p;105,124p' $L/trainer/connectors/signal_connector.py | cat -n
echo "### registered in trainer"; grep -n "register_signal_handlers()\|received_sigterm" $L/trainer/trainer.py
echo "### loop"; sed -n '258,273p;418,423p' $L/loops/training_epoch_loop.py
echo "### worker"; sed -n '58,72p' /home/thsxw/cl464/venv310/lib/python3.10/site-packages/torch/utils/data/_utils/worker.py
echo "### entry"; grep -n "signal\|SystemExit\|KeyboardInterrupt" /home/thsxw/wf_train/entry/*.py
