set -u
# Read-only on 241 (owner's approval 2026-12-12 to swap the seed-08 triggers from a0003 to a0004): the a0004 training
# configuration, its size and digest, base64, for the staged files on 139 and 133. No writes, no signals.
F=/home/thsxw/mtr_formal_241/evo_nas_s08_a0004/MTR_WOMD_S20261008_NAS.json
date -Iseconds
sha256sum "$F"
echo "CONFIG_BYTES $(stat -c %s "$F")"
echo "CONFIG_B64_BEGIN"; base64 -w 0 "$F"; echo; echo "CONFIG_B64_END"
echo FETCH241_A0004_END
