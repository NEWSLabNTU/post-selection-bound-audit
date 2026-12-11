#!/bin/bash
# CL999B supplement 02 item 3, on 243: decrypt the checked list that reached 243 only as ciphertext.
# The PC encrypted the list with a fresh AES-256-CBC key (scripts/pb_encrypt_list.sh) and encrypted that key with the
# RSA-3072 public key whose private half was generated on 243 under $ROOT/transfer and never left it (OAEP, SHA-256).
# usage: bash pb_list_decrypt.sh PRIVATE_KEY_PEM KEY_CIPHERTEXT LIST_CIPHERTEXT OUT
# OUT must not exist. Prints the byte count only. Exit 0 on success, 2 if OUT exists, 3 on any decryption failure.
set -u
K=$1; KE=$2; LE=$3; OUT=$4
[ -e "$OUT" ] && { echo "DECRYPT STOP: output exists"; exit 2; }
KIV=$(openssl pkeyutl -decrypt -inkey "$K" -pkeyopt rsa_padding_mode:oaep -pkeyopt rsa_oaep_md:sha256 \
      -pkeyopt rsa_mgf1_md:sha256 -in "$KE" 2>/dev/null) || { echo "DECRYPT FAIL: key"; exit 3; }
[ "${#KIV}" = 96 ] || { echo "DECRYPT FAIL: key length"; exit 3; }
( umask 077; openssl enc -d -aes-256-cbc -K "${KIV:0:64}" -iv "${KIV:64:32}" -in "$LE" -out "$OUT" 2>/dev/null ) \
  || { echo "DECRYPT FAIL: list"; exit 3; }
echo "DECRYPT ok: $(stat -c %s "$OUT") bytes"
