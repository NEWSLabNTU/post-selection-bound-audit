# 243, READ-ONLY, research 11: progress of my table readings
D=/mnt/disk1/thsxw/k11_ndp_tables2_20261220
echo "$(date -Is) ; $(tail -1 $D/chain.log) ; $(cat $D/ledger_2026100?.log 2>/dev/null | tail -1 | cut -c1-200) ; done $(ls $D/out | tr "\n" " ")"
