W=/home/thsxw/cl131/cl1005_multiobj/womd; E=$W/formal_launch/20261214T123651; K=$W/formal/root/run
ls $E; find $W/formal -type f -printf '%m %s %P\n'
get() { [ -f "$2" ] && echo "FILE $1 $(sha256sum "$2" | cut -c1-64) $(base64 -w0 "$2")"; }
for f in $E/*; do get ev/$(basename $f) $f; done
get RELEASE.json $W/formal_release/RELEASE.json
get RELEASE.json.sha256 $W/formal_release/RELEASE.json.sha256
for f in RESULTS_MAIN.json RESULTS_DESCRIPTIVE.json EVENTS.jsonl; do get run/$f $K/$f; done
ls $W/formal_launch
J=/home/thsxw/cl436_womd_reader/formal_dev35_evo20/run-root
get reg/READINGS.json $J/joint/READINGS.json; get reg/THRESHOLDS.json $J/joint/THRESHOLDS.json
for s in 20261006 20261007 20261008; do get reg/SEED_AGGREGATES_$s.json $J/seed/$s/SEED_AGGREGATES.json; done
date -Iseconds
