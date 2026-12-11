#!/bin/bash
# CL999E on 241: encrypt the per-window attribute file for 243 (step 2: the 241 file is the window universe).
# Writes only W/inputs/cl999e_xfer (the 243 public key). The file's digest must be c4add5b3 before anything is done.
# A fresh AES-256-CBC key and IV exist only in this process; they are encrypted with the 243 public key (RSA-OAEP,
# SHA-256). Prints the two ciphertexts as hexadecimal between markers (hex cannot form a name or a protected word),
# their digests, and the plaintext digest. Plaintext bytes are never printed.
set -u
export LC_ALL=C
W=/home/thsxw/cl999_ho7b_decision
I=$W/inputs/cl999e_xfer
A=$W/inputs/window_attributes.csv
[ -e "$I" ] && { echo "STOP: transfer dir exists"; exit 4; }
umask 077
mkdir -p "$I" || exit 4
base64 -d > "$I/pub_243_ho7b.pem" <<'B64_PUB_243_HO7B_PEM'
LS0tLS1CRUdJTiBQVUJMSUMgS0VZLS0tLS0KTUlJQm9qQU5CZ2txaGtpRzl3MEJBUUVGQUFPQ0FZ
OEFNSUlCaWdLQ0FZRUE2YmJJYlB6TGxISlFiYXNkMHU0bwprYytybjFVb1Fta2Y1aER5di9YMWlR
bTlST3RiSi9yTnhlYW5tZzZoUk5yQitaYklld2E0V3VmVW5RTS9tVGhnCkp4ZTBtdHpIUVBHYUtW
d2t3ZFVYclBMQ2lSR3U1Qm1QMk04VDFUUVlUejB6dGs1RjUvUy9IdUNVWEdyMlZadGQKa1VwTExs
UmlFaHJCamJldWxSVVhtSklwZXhkNEp3ZnFBZ2YxSjlyYVVYR1hnU2tEYUxPN3FadjFCdFk5Mmoy
YQpLc3cxMldQVWJuc0kyMHVGVG92Y1ducDhwTHdDbjJUL1E2b0lqekE3WldmT3hrWTFDbGZVQnlQ
ekZlZC9pSDkvCnY4QzdqQXN2azVEdjE1dGlET2oycm1TZXl1SHNNaEczb1RJcllXd1pVMzRZUzMr
NVkrNkF6L0EzVlp0Ymx0aXMKWFlnTlN0TTA0bDJ3QlFsbEhGT0F1WHlVUHhDRnJWQmQyenNNVm5K
b0tINGJFbWlHdXVtZ3F3NU1HOE1Ed2hKVwpsZ056VHNBR1pMVjkwaGtLNEdQc0ltZDRPQ1dDM00y
aGRzRE9ySmU2RC93blphTXZ4WE9qM28xaSt4aGNEK3l2CkVMQitOV0VzakhtMzFIbFlkQTJZRG4x
MXZuNzZLL3l0dWg4YTNuYVlEaGh0QWdNQkFBRT0KLS0tLS1FTkQgUFVCTElDIEtFWS0tLS0tCg==
B64_PUB_243_HO7B_PEM
SUMS=$(cat <<'SUMS_END'
a510d4c4deeb49eb471a68653766ab3e3eac10a54fc335594a24d9d086db07f0 pub_243_ho7b.pem
SUMS_END
)
bad=0
while read -r h n; do [ -z "$h" ] && continue; g=$(sha256sum "$I/$n" | cut -c1-64); [ "$g" = "$h" ] && echo "payload OK $n" || { echo "payload BAD $n"; bad=1; }; done <<< "$SUMS"
[ $bad = 0 ] || { echo "STOP: payload digest"; exit 4; }
G=$(sha256sum "$A" | cut -c1-64)
echo "attribute file sha256 $G; equals c4add5b3: $([ "$G" = c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430 ] && echo yes || echo no)"
[ "$G" = c4add5b3d1ecf29cd94853b77865d154e1a2b8b1d451ab9d444fd6089e6aa430 ] || { echo "STOP: attribute digest"; exit 4; }
K=$(openssl rand -hex 32) || exit 4; IV=$(openssl rand -hex 16) || exit 4
E1=$(openssl enc -aes-256-cbc -K "$K" -iv "$IV" -in "$A" | od -An -v -tx1 | tr -d ' \n') || exit 4
E2=$(printf '%s%s' "$K" "$IV" | openssl pkeyutl -encrypt -pubin -inkey "$I/pub_243_ho7b.pem" -pkeyopt rsa_padding_mode:oaep \
  -pkeyopt rsa_oaep_md:sha256 -pkeyopt rsa_mgf1_md:sha256 | od -An -v -tx1 | tr -d ' \n') || exit 4
unset K IV
echo "ciphertext hex chars ${#E1}; key ciphertext hex chars ${#E2}"
echo "=====BEGIN ATTRS_ENC====="; printf '%s\n' "$E1" | fold -w 128; echo "=====END ATTRS_ENC====="
echo "=====BEGIN ATTRSKEY_ENC====="; printf '%s\n' "$E2" | fold -w 128; echo "=====END ATTRSKEY_ENC====="
echo "== end $(date '+%F %T %z')"
