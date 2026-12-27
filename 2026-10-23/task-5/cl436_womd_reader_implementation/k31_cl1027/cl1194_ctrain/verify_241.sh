nvidia-smi --query-gpu=index --format=csv,noheader
set -euo pipefail
export LC_ALL=C CUDA_VISIBLE_DEVICES=''
date -Is
dir=/home/thsxw/womd_recv_v1/ctrain
test "$(realpath -e -- "$dir")" = "$dir"
cd "$dir"
printf 'ROOT %s\n' "$PWD"
verify_one() {
    local expected=$1 name=$2 observed
    test -f "$name" && test ! -L "$name" || { printf 'REFUSE %s regular file required\n' "$name"; exit 2; }
    observed=$(nice -n 19 ionice -c3 sha256sum -- "$name")
    observed=${observed%% *}
    printf 'SHA256 %s expected %s observed %s\n' "$name" "$expected" "$observed"
    test "$observed" = "$expected" || { printf 'MISMATCH %s\n' "$name"; exit 3; }
}
verify_one 32707aea3b8dc609e8db03bb6f33a943197e0edc8043a3c5ecdeb9d679d14e97 LANDED_CL1192.json
count=0
while read -r digest filename; do
    verify_one "$digest" "$filename"
    count=$((count+1))
done <<'END_PINS'
a74ae386e6eff8129f46bc9a8e2c1947bef5c0cbe6fc3d0755010e99afe4a61f  C_TRAIN_densetnt_20261006_META.json
ee88139b29cd75762c2c06605e6026a8487d38fe2f6a4158ac09915a49a5a4c4  C_TRAIN_densetnt_20261006.npz
5543f1d514b4818c7992112a6fed39e00ebcdb173072c8720fc238c8c880f720  C_TRAIN_densetnt_20261007_META.json
596a79ff13065e58a1032952d799793d8d37063daf080f55d5cd535a845cddd7  C_TRAIN_densetnt_20261007.npz
6aa37e85a792a652898e7de4399e50dc1172d8124d787afc69ef34e68e83261c  C_TRAIN_densetnt_20261008_META.json
0c69b4490662dbad0d4fc33b3b9303b0def40460650baaefd0f76e20107f2c04  C_TRAIN_densetnt_20261008.npz
e24e2b6e222a15139f82d737d8baf7b203a8e39d0ef70333e30342fae2344f12  C_TRAIN_ndpnet_20261006_META.json
8fa391c3c45fbeab3d40617d09f7e1d0178c6bcd591774af5e6be0fb4171d87f  C_TRAIN_ndpnet_20261006.npz
5212c177c0c07d70d97e296fed80bc216ea2c92320043d6531841a3f3685889c  C_TRAIN_ndpnet_20261007_META.json
ef35eb6486be54ad26adfcbba4ec860076e42cf93ce391b6b81c8d9c58f6e75e  C_TRAIN_ndpnet_20261007.npz
2946ccf0cd4dd71e6a83f09f86caaa5c197a1713ee38b42a270f5daac3632cd1  C_TRAIN_ndpnet_20261008_META.json
c0c1862741cab2f548561276ad4c603e0f81b760725eda4c5e67a7e111261def  C_TRAIN_ndpnet_20261008.npz
57a3109470e5e695aaaeff03dde64efe3b55b12e9301b7daa1ad9bfd9314591a  RECORDS_densetnt_20261006.npz
e550f707caae8fbb83953d3f9cf0eb6ca6fef13347c2e49046ecb4b1eafa4da5  RECORDS_densetnt_20261007.npz
3c9f8a8add29fd3cb0cc7e3b57ecd61f2872b129fcb97d65d1b8bd165ed70563  RECORDS_densetnt_20261008.npz
db5d5911f0ec298ed95e2ecedb0b4efb57dc63f6b211f3190e92be670e98d2ce  RECORDS_ndpnet_20261006.npz
b77a14ef0fe086036df9ea9bb3738a5cac37acbea238a237da3c9b0369a72462  RECORDS_ndpnet_20261007.npz
b9d713e992ced51ff2908bde7b396bf06598c7db4aa9dd928a067fb6f7baca78  RECORDS_ndpnet_20261008.npz
END_PINS
printf 'FILES expected 18 observed %s\n' "$count"
test "$count" = 18
date -Is
printf 'PASS CL1194 SHA256 18/18\n'
