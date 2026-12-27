set -eu
umask 077
src="$HOME/ndpnet_womd_prep_20261202/formal_08/20261008"
mountpoint="$HOME/labdrive_home"
dst="$mountpoint/ndpnet_densetnt_evalprep_20261203/private_ndpnet_s08_20261211"
test "$(findmnt -n -T "$mountpoint" -o TARGET)" = "$mountpoint"
test "$(findmnt -n -T "$mountpoint" -o FSTYPE)" = fuse.sshfs
mkdir -m 700 "$dst"
cp -- "$src/epoch32.ckpt" "$src/training_config.json" "$dst/"
sha256sum -- "$dst/epoch32.ckpt" "$dst/training_config.json"
