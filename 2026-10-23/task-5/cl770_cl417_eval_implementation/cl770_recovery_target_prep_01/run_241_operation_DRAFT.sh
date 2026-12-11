#!/bin/bash
# Reviewed bytes and a separately issued approval are required before submitting this draft.
set -euo pipefail
umask 077
test "$#" = 10
entry=$1
entry_sha=$2
python=$3
python_sha=$4
site=$5
site_sha=$6
operation=$7
operation_sha=$8
source_lock_sha=$9
visible_device=${10}
test -n "$visible_device" && [[ "$visible_device" =~ ^GPU-[a-fA-F0-9-]+$ || "$visible_device" = cpu ]]
if [[ "$visible_device" = cpu ]]; then
    visible_device=
fi
test "$(realpath -e -- "$entry")" = "$entry"
test "$(realpath -e -- "$python")" = "$python"
for sha in "$entry_sha" "$python_sha" "$site_sha" "$operation_sha" "$source_lock_sha"; do
    [[ "$sha" =~ ^[a-f0-9]{64}$ ]]
done
read -r seen _ < <(sha256sum -- "$entry")
test "$seen" = "$entry_sha"
read -r seen _ < <(sha256sum -- "$python")
test "$seen" = "$python_sha"
export CUDA_VISIBLE_DEVICES="$visible_device" CUBLAS_WORKSPACE_CONFIG=:4096:8
exec "$python" -I -B -X utf8 "$entry" --site "$site" --site-sha "$site_sha" \
    --operation "$operation" --operation-sha "$operation_sha" --source-lock-sha "$source_lock_sha"
