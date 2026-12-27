nvidia-smi --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader
# CL1091 items 2 and 3, only reads on 133: one ledger per call, size and time before and after its whole-file digest.
set -eu
case "$1" in
20261006|20261007) F=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_$1/predictions.sqlite;;
20261008) F=/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_$1/predictions.sqlite;;
*) exit 2;;
esac
echo "NOW $(date -Is) HOST $(hostname) SEED $1"
echo "BEFORE $(stat -c '%s %y %n' "$F")"
echo "SHA $(nice -n 19 sha256sum "$F")"
echo "AFTER $(stat -c '%s %y %n' "$F")"
echo "END $(date -Is)"
