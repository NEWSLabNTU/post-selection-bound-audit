set -u
# CPU rehearsal of pull_139_reg_r1.sh on 133 with local folders in place of 139 and the NAS. usage: bash rehearse_reg_pull_r1.sh PULL TABLE OUT
# Three good segments of three kinds (one appears late) are placed at the place the table names, one with a changed byte is not and is reported.
P=$1; TB=$2; O=$3; mkdir -p "$O/b139" "$O/nas" || exit 3; L=$(grep -c . "$TB")
echo 'r139() { bash -c "$*"; }' > "$O/stubs.sh"
seg() { d=$O/b139/$1; mkdir -p "$d/n2/w"; echo "$1" > "$d/n2/w/a.npz"; echo x > "$d/END_1.json"; (cd "$d" && sha256sum END_1.json n2/w/a.npz > SHA256SUMS.txt); echo v > "$d/SEG_VERIFIED.json"; }
A=thsxw_mtr_womd07_139_curves_20261212/reg_0p1m/seg_0000_0750; B=thsxw_mtr_womd08_139_curves_20261212/reg_n2_0p01m/seg_5250_5858; C=thsxw_mtr_womd06_139_curves_20261212/amp3_3p0m/seg_3000_3750; X=thsxw_mtr_womd06_139_curves_20261212/reg_0p1m/seg_0750_1500
seg $A; seg $B; seg $X; echo changed > "$O/b139/$X/n2/w/a.npz"
( sleep 2; seg $C ) & PN_TABLE=$TB PN_B139=$O/b139 PN_NAS=$O/nas PN_STUBS=$O/stubs.sh PN_INTERVAL=1 PN_LIMIT_S=6 bash "$P" > "$O/p.log" 2>&1; wait
r=1
for x in "$A s07_noise_reg_20261212/reg_0p1m/seg_0000_0750" "$B s08_noise_reg_20261212/reg_n2_0p01m/seg_5250_5858" "$C s06_noise_curves_20261212/amp3_3p0m/seg_3000_3750"; do set -- $x; [ "$(cat "$O/nas/$2/n2/w/a.npz")" = "$1" ] || r=0; done
[ ! -e "$O/nas/s06_noise_reg_20261212/reg_0p1m/seg_0750_1500" ] && [ "$(grep -c 'PR_BAD s06_noise_reg_20261212/reg_0p1m/seg_0750_1500' "$O/p.log")" = 1 ] && [ "$(grep -c PR_PLACED "$O/p.log")" = 3 ] && grep -q "PR_GAVE_UP left $((L-4))" "$O/p.log" || r=0
[ $r = 1 ] && echo REG_PULL_REHEARSAL_ALL_PASS || { echo REG_PULL_REHEARSAL_FAIL; tail -n 12 "$O/p.log"; }
