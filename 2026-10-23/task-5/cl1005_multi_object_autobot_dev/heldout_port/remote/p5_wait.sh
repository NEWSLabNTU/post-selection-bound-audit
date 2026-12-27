# read only: wait up to 55 minutes until one more case has ended, then show all
R=/home/thsxw/cl131/cl1005_multiobj/heldout/reh; cnt() { ls $R/*[23]_launch/*/COMPLETE $R/*[23]_launch/*/EVIDENCE_INCOMPLETE 2>/dev/null | wc -l; }
n=$(cnt); for i in $(seq 1 330); do [ $(cnt) -gt $n ] && break; sleep 10; done
date -Iseconds; for k in a2 b2 c2 d2 e3; do [ -f $R/$k/root/run/EVENTS.jsonl ] && { echo "-- $k"; cut -c1-330 $R/$k/root/run/EVENTS.jsonl | grep -v '"ledger_loaded"\|child_started' | tail -9; ls $R/${k}_launch/*/ | grep "COMPL"; cat $R/${k}_launch/*/EXIT $R/$k/root/run/[SD]*.json 2>/dev/null | head -c 1500; }; done
nvidia-smi --query-gpu=memory.free --format=csv,noheader -i 0
