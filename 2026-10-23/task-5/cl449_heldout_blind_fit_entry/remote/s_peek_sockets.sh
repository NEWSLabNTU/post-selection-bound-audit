O=/home/thsxw/cl131/cl449_blindfit/evidence_v2
grep -nE " (socket|connect)\(" $O/strace/strace.txt | cut -c1-220
grep -nE "torchinductor|b_t2ad8n" $O/strace/strace.txt | cut -c1-200
grep -nE "comm\"" $O/strace/strace.txt | cut -c1-200 | head -4
echo; ls $O/fixtures | head -30
