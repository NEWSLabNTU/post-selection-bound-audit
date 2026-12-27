set -eu
cd /home/thsxw/ndpnet_womd_prep_20261202/formal_08/20261008
for f in epoch32.ckpt training_config.json; do sha256sum "$f"; done
echo '91260117e385fa9890dec66427989df4972b29407c3b026cec5db7ed03477d17  epoch32.ckpt
49b45376ec0026359e0bd63fb6360fcb9f71e35be591551d0a577ec75cfb3e65  training_config.json' | sha256sum -c --quiet
for f in epoch32.ckpt training_config.json; do echo "FILE $f"; base64 -w 100000 "$f"; echo END; done
