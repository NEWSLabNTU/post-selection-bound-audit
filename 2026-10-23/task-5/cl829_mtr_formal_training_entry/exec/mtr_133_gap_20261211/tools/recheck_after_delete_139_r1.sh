set -u
# On 139, after the approved deletion: hashes every NAS copy of the pair list again (uncached read is not forced), and
# compares the deletion log with the list; confirms that the 32 kept files are unchanged and that only empty w folders lost
# files. Reads only; writes into nas_transfer_20261212/delete_20261212.
W=/var/tmp/thsxw_mtr_womd07_139_noise_20261212/nas_transfer_20261212; O=$W/delete_20261212; cd "$W"; date -Iseconds
[ "$(sha256sum < PAIR_LIST.tsv | cut -c1-64)" = 116b95eb836f663f346adf62f8aea67164d8990ff8a1f10ccd0a120ee0377b20 ] && echo LIST_OK
awk -F'\t' '{print $6"  "$5}' PAIR_LIST.tsv > "$O/NAS_WANT.sha256"; awk -F'\t' '$1=="KEEP" {print $4"  "$2}' PAIR_LIST.tsv > "$O/KEEP_WANT.sha256"
xargs -d '\n' -P 6 -n 200 nice -n 10 sha256sum < <(cut -c67- "$O/NAS_WANT.sha256") | sort -k2 > "$O/NAS_RECHECK.sha256"
sort -k2 "$O/NAS_WANT.sha256" | cmp - "$O/NAS_RECHECK.sha256" && echo "NAS_RECHECK_OK files $(wc -l < "$O/NAS_RECHECK.sha256")" || echo NAS_RECHECK_FAIL
sha256sum -c --quiet --strict "$O/KEEP_WANT.sha256" && echo "KEEP_OK $(wc -l < "$O/KEEP_WANT.sha256")"
awk -F'\t' '$1=="DATA" {print $2"\t"$3"\t"$4}' PAIR_LIST.tsv | cmp - "$O/DELETED.tsv" && echo "DELETED_EQUALS_LIST $(wc -l < "$O/DELETED.tsv")"
echo "shards left locally: $(find /var/tmp/thsxw_mtr_womd07_139_noise_20261212/noise/seg_* -name '*.npz' | wc -l)"
sha256sum "$O/DELETED.tsv" "$O/NAS_RECHECK.sha256"; df -B1 --output=avail,target /var/tmp | tail -n 1; date -Iseconds
