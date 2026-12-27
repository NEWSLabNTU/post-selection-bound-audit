set -eu
umask 077
L=$1
[ -f $L/FINISHED ] && [ -s $L/KEPT_06.npz ]
echo "went on with $L"
