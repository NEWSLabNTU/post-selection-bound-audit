# CL1017-16: dry mode of the deployed launch08_05.sh copy, run from its file as chain133_08.py runs it (bash <file>).
# Dry: every check and a 1 MiB write test in runtime/, then stop; nothing created or started.
S=/var/tmp/thsxw_dense08_root_20261211/server_waiter
echo "NOW $(date -Is)"; sha256sum "$S/launch08_05.sh"
bash "$S/launch08_05.sh" dry
echo "DRY_RC $?"
