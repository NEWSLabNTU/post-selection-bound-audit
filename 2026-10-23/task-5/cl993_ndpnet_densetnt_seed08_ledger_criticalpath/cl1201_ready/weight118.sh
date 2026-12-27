set -eu
p=/home/thsxw/ndpnet_womd_prep_20261202/formal_08/20261008/epoch32.ckpt
date -Is; stat -c '%s' "$p"; sha256sum "$p"
