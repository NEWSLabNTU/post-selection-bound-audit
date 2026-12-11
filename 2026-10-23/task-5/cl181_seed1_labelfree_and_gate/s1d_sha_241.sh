date -Iseconds
F=/home/thsxw/cl131/formal_s20261006/ckpt/epoch=100-b067089d59cd14d7d.ckpt
stat -c '%s %Y %n' $F; sha256sum $F
[ "$(sha256sum $F | cut -c1-64)" = 84e51bcd26bffdcfdac323cc730616cc30ebc6f924a8735a054c123b4d03ff70 ] && echo SHA_OK || echo SHA_MISMATCH
echo === end
