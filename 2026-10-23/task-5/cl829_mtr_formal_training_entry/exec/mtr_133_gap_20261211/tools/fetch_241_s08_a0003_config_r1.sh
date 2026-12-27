set -u
# CL1017-17 read-only on 241: the seed-08 a0003 training configuration (the run config the 08 ledgers bind), its digest,
# and the digests of the other json files in that package folder, for staging on 133 and 139. No writes, no signals.
date -Iseconds
P=/home/thsxw/mtr_formal_241/evo_nas_s08_a0003
ls -la --time-style=+%m-%d_%H:%M "$P" | cut -c1-160 | head -n 20
sha256sum "$P"/*.json
F="$P/MTR_WOMD_S20261008_NAS.json"
echo "CONFIG_BYTES $(stat -c %s "$F")"
echo "CONFIG_B64_BEGIN"; base64 -w 0 "$F"; echo; echo "CONFIG_B64_END"
echo CL1017_17_FETCH241_END
