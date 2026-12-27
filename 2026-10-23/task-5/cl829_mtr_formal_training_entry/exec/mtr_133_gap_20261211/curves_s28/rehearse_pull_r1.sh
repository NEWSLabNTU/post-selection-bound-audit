set -u
# CPU rehearsal of pull_139_curves_r1.sh on 133 with local folders in place of 139 and the NAS. usage: bash rehearse_pull_r1.sh PULL OUT
# L1 three good segments (one appears late) are placed, one with a changed byte is not and is reported, nothing is deleted.
P=$1; O=$2; mkdir -p "$O/b139" "$O/nas" || exit 3
echo 'r139() { bash -c "$*"; }' > "$O/stubs.sh"
seg() { d=$O/b139/thsxw_mtr_womd$1_139_curves_20261212/$2/$3; mkdir -p "$d/n1/w"; echo "$1 $2 $3" > "$d/n1/w/a.npz"; echo x > "$d/END_1.json"; (cd "$d" && sha256sum END_1.json n1/w/a.npz > SHA256SUMS.txt); echo v > "$d/SEG_VERIFIED.json"; }
seg 07 amp1_0p3m seg_0000_0750; seg 08 amp3_3p0m seg_2250_3000; seg 06 amp2_1p0m seg_0750_1500; echo changed > "$O/b139/thsxw_mtr_womd06_139_curves_20261212/amp2_1p0m/seg_0750_1500/n1/w/a.npz"
( sleep 2; seg 07 amp2_1p0m seg_1500_2250 ) & PN_B139=$O/b139 PN_NAS=$O/nas PN_STUBS=$O/stubs.sh PN_INTERVAL=1 PN_LIMIT_S=6 bash "$P" > "$O/p.log" 2>&1; wait
r=1; for x in s07_noise_curves_20261212/amp1_0p3m/seg_0000_0750 s08_noise_curves_20261212/amp3_3p0m/seg_2250_3000 s07_noise_curves_20261212/amp2_1p0m/seg_1500_2250; do [ -s "$O/nas/$x/n1/w/a.npz" ] || r=0; done
[ ! -e "$O/nas/s06_noise_curves_20261212/amp2_1p0m/seg_0750_1500" ] && [ "$(grep -c 'PC_BAD 06/amp2_1p0m/seg_0750_1500' "$O/p.log")" = 1 ] && [ "$(grep -c PC_PLACED "$O/p.log")" = 3 ] && grep -q 'PC_GAVE_UP left 32' "$O/p.log" || r=0
[ $r = 1 ] && echo PULL_REHEARSAL_ALL_PASS || { echo PULL_REHEARSAL_FAIL; tail -n 12 "$O/p.log"; }
