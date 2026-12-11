set -euo pipefail
root=/home/thsxw/mtr_formal_241/womd_accept_20261202_01
shopt -s nullglob
for marker in "$root"/archive_requests/*.archive_request.json.ready; do
    stem=$(basename "$marker" .archive_request.json.ready)
    if [[ ! -e "$root/archive_acks/$stem.archive_ack.json" ]]; then
        printf '%s ' "$root/archive_requests/$stem.archive_request.json"
        cat "$marker"
    fi
done
