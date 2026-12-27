nice -n 19 nvidia-smi --query-gpu=uuid --format=csv,noheader >/dev/null || exit 9
set -eu
cd /mnt/disk1/thsxw/ndpnet_densetnt_evalprep_20261203/cl1169_recv_export
if test -f pack.exit && test "$(cat pack.exit)" != 0; then exit 67; fi
test -f parts/ndpnet_20261006.manifest.json.0.ok || exit 75
printf '%s' 'bmljZSAtbiAxOSBudmlkaWEtc21pIC0tcXVlcnktZ3B1PXV1aWQgLS1mb3JtYXQ9Y3N2LG5vaGVhZGVyID4vZGV2L251bGwgfHwgZXhpdCA5CnVtYXNrIDA3NwpleGVjIG5pY2UgLW4gMTkgcHl0aG9uMyAtQiAvaG9tZS90aHN4dy93b21kX3JlY3ZfdjEvbmRwbmV0Ly5jbDExNjkvcmVjZWl2ZS5weQo=' | nice -n 19 base64 -d
exec nice -n 19 cat parts/ndpnet_20261006.manifest.json.0.frame
