F=/mnt/disk1/thsxw/cl417_exposure/p1/P1_P2_RESULT.json
sha256sum $F >&2
xxd -p $F | tr -d "
"
