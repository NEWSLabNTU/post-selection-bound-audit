# step B3 again: the queue file without the carriage returns that came from the PC; a call that is refused ends its own case
R=/home/thsxw/cl131/cl1005_multiobj/heldout; umask 077
[ -e $R/reh/run_all_2.sh ] && { echo STOP; exit 3; }
grep -c $'\r' $R/reh/run_all.sh; ls $R/reh; cat $R/reh/a_launch/REFUSALS.txt
tr -d '\r' < $R/reh/run_all.sh | sed 's#< /dev/null; echo "caller rc=$?"#< /dev/null; rc=$?; echo "caller rc=$rc"; [ $rc -eq 3 ] \&\& continue#; s# $R/reh/${k}_launch/REFUSALS.txt 2># 2>#' > $R/reh/run_all_2.sh
diff $R/reh/run_all.sh $R/reh/run_all_2.sh | grep "^>" ; cat -A $R/reh/rel/a.md.start_line | tail -c 20
for k in a b c d e; do sha256sum $R/reh/rel/$k.md | cut -c1-64; tr -d '\n' < $R/reh/rel/$k.md.start_line | sha256sum | cut -c1-64; done
tmux new-session -d -s ho_reh_queue2 "bash $R/reh/run_all_2.sh 2>&1 | tee $R/reh/run_all_2.log"
sleep 45; cat $R/reh/run_all_2.log
