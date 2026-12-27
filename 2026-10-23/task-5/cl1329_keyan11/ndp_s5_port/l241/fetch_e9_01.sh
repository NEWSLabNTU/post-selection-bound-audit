# Fetch of NDPNet S5 p01 restricted/E9.json for the content receipt on the PC (research 11, 2026-12-24; coordinator
# 12-24 acceptance ORDER_TONGCHOU_ACCEPT_S5_FINAL_20261224.md item 1, "照你 12-22 的计划用 receipt_p01.py 核 S5 内容").
# Read-only: prints the file's size and SHA-256, then the file as one base64 line between two markers.  Starts, stops,
# writes and deletes nothing on 241.
set -u
R=/home/thsxw/cl1330_ndp_s5_E9-S5-125705-p01
F="$R/restricted/E9.json"
echo "FETCH $(date '+%F %T %z')"
echo "E9 $(stat -c %s "$F") $(sha256sum "$F" | awk '{print $1}')"
echo "BEGIN_B64"
base64 -w 0 "$F"
echo
echo "END_B64"
echo "PROC $(ps -eo args | grep -F "$R/code/entry5.py" | grep -vc grep)"
