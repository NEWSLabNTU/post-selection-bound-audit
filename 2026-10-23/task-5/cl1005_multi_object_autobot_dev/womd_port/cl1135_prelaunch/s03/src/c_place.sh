# Item C of approval CL1158: signature record on 241 and the filled release maker.  Writes two files in its own folder, runs
# neither.  usage: bash c_place.sh FOLDER   (the signature record is already in FOLDER, unpacked from the bound tar)
set -u
umask 077
D=$1; S2=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s02
SIGN=$D/SIGNATURE_CL1146_MULTIOBJ_WOMD_SIGN_SHEET_r2.md; FILLED=$D/make_release_filled_85f3acd5.py
bad=0
same() {                                               # name, file, digest that must be there
  local g; g=$(sha256sum "$2" 2>/dev/null | cut -c1-64)
  if [ "$g" = "$3" ]; then echo "$1 | expected $3 | observed $g | SAME"; return 0; fi
  echo "$1 | expected $3 | observed ${g:-absent} | DIFFERENT"; return 1
}
while read -r h n; do same "approved $n" "$S2/$n" "$h" || bad=1; done <<'L'
dd7fbaca919e8f57f6632b1c412bb50dd16d0c95d5e61d40c35a7563dcd03c67 call_formal.sh
23599501d9be50b449db78ad2c14e9b3ed363604736703950cc4f6cdbeee9d81 wmo_start_common.sh
046ae516491ccd49061139a185771b74afdae410779921d0738bd97ed9d1ae87 wmo_evidence.py
310f23da87fc3e5338e514a2c465c61e09ca6e768136da5842add3e2474caf75 make_release.py
184a1e9a8f7461408396e24e394d192f04713b396835195540e1e5d14e3067a7 fill_ruling_sha.py
ad726a17da8cb4de2523c7122d9ee0bba0a8d11fa46c7d229606856be8e59fef verify_release.py
fa86691a3ead4f47b426c1e4ef6a9a30c35f8c114fce9a1666a2cd59224d701c shared_log.py
L
[ $bad -eq 0 ] || { echo "C STOP AND REPORT: approved file"; exit 1; }
same "signature record on 241" "$SIGN" 85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af || { echo "C STOP AND REPORT: signature record"; exit 1; }
/usr/bin/python3 -I -S -B $S2/fill_ruling_sha.py $S2/make_release.py "$FILLED" "$(sha256sum "$SIGN" | cut -c1-64)" || { echo "C STOP AND REPORT: not filled"; exit 1; }
same "filled release maker" "$FILLED" eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721 || { echo "C STOP AND REPORT: filled release maker"; exit 1; }
diff $S2/make_release.py "$FILLED"
mkdir "$D/neg" && { cat "$SIGN"; echo; } > "$D/neg/one_byte_more.md"
same "must fail: signature record with one byte more" "$D/neg/one_byte_more.md" 85f3acd5b83b2395bf42b8192bed4320bc78c0656930e71e6f13d1ac177104af && { echo "C STOP AND REPORT: comparison"; exit 1; }
/usr/bin/python3 -I -S -B $S2/fill_ruling_sha.py $S2/make_release.py "$D/neg/filled_with_that.py" "$(sha256sum "$D/neg/one_byte_more.md" | cut -c1-64)"
same "must fail: maker filled with the digest of that one" "$D/neg/filled_with_that.py" eca61d950a57d97a5f6361d47812002300932eb6fa3f63f805f8bd789dc28721 && { echo "C STOP AND REPORT: comparison"; exit 1; }
for x in formal formal_release formal_launch; do [ -e /home/thsxw/cl131/cl1005_multiobj/womd/$x ] && { echo "C STOP AND REPORT: $x exists"; exit 1; } || echo "$x | expected absent | observed absent"; done
stat -c '%a %s %n' "$SIGN" "$FILLED"
echo "C PASS"
