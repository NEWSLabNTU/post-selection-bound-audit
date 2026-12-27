A="$*"
echo "$PYTHONHASHSEED|$CUDA_VISIBLE_DEVICES|$A" >> ../../calls
case "$A" in
 *diag_full*) [ -f ../../slow ] && sleep 6; N=$(cat ../../n 2>/dev/null || echo 0); N=$((N+1)); echo $N > ../../n; RC=$(sed -n "${N}p" ../../codes); [ "${RC:-0}" = 0 ] || exit $RC; echo '{}' > $(echo "$A" | grep -o 'DIAG64_[^ ]*');;
 *merge_cause*) echo '{}' > DIAG64_FULL.json;;
esac
exit 0
