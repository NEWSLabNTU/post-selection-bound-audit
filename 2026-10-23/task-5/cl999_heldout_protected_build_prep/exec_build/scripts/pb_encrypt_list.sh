#!/bin/bash
# CL999B supplement 02 item 3, on the PC: encrypt the checked list for 243 so that its bytes never enter a launch payload,
# an ssh_log request or a console. A fresh AES-256-CBC key and IV are made in this process only (never written to disk)
# and themselves encrypted with the 243 public key (RSA-OAEP, SHA-256); the private key exists only on 243.
# usage: bash pb_encrypt_list.sh LIST PUBLIC_KEY_PEM PUBLIC_KEY_SHA256 OUTDIR
# Writes OUTDIR/list.enc and OUTDIR/listkey.enc (must not exist). Prints path, bytes and sha256 of the list and of the
# two ciphertexts only. Exit 2 on a wrong public key digest or an existing output, 3 on an openssl failure.
set -u
L=$1; PUB=$2; PUBSHA=$3; O=$4
g=$(sha256sum "$PUB" | cut -c1-64)
[ "$g" = "$PUBSHA" ] || { echo "ENCRYPT STOP: public key digest $g, expected $PUBSHA"; exit 2; }
{ [ -e "$O/list.enc" ] || [ -e "$O/listkey.enc" ]; } && { echo "ENCRYPT STOP: output exists"; exit 2; }
mkdir -p "$O"
K=$(openssl rand -hex 32) || exit 3; IV=$(openssl rand -hex 16) || exit 3
openssl enc -aes-256-cbc -K "$K" -iv "$IV" -in "$L" -out "$O/list.enc" || exit 3
printf '%s%s' "$K" "$IV" | openssl pkeyutl -encrypt -pubin -inkey "$PUB" -pkeyopt rsa_padding_mode:oaep \
  -pkeyopt rsa_oaep_md:sha256 -pkeyopt rsa_mgf1_md:sha256 -out "$O/listkey.enc" || exit 3
unset K IV
for f in "$L" "$O/list.enc" "$O/listkey.enc"; do echo "$f $(stat -c %s "$f") bytes $(sha256sum "$f" | cut -c1-64)"; done
