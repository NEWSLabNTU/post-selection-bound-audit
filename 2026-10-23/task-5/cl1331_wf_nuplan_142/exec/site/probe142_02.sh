nvidia-smi -L
D=/tmp3/thsxw_wf/cl788/full02_20261130_r6
cat $D/sequence_env_r2.launch.json; echo; cat $D/sequence_env_r2.stdout.txt; echo; cat $D/sequence_env_r2.stderr.txt; echo; cat $D/sequence.terminal.json; echo
for s in 20261006 20261007 20261008; do echo "== $s"; ls -la $D/seed_$s; ls $D/seed_$s/formal | wc -l; ls -la --time-style=full-iso $D/seed_$s/formal/HEADER.json $D/seed_$s/formal/INDEX.json $D/seed_$s/formal/COMPLETE.json; cat $D/seed_$s/formal/COMPLETE.json; echo; head -c 1500 $D/seed_$s/formal/HEADER.json; echo; done
echo "== bundle"; ls -la $D/bundle $D/bundle_r7 $D/continuation_20261206_01 $D/continuation_20261206_02
echo "== full01"; ls -la /tmp3/thsxw_wf/cl788/full01_20261130_s05
