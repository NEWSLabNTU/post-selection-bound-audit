#!/usr/bin/env bash
# Synthetic self-test of mini_metadata_preread_v2.py in WSL; temp files only.
set -u
T=$(mktemp -d); T=$(realpath "$T")
PY=/home/thsxw/miniconda3/envs/wayformer/bin/python
SCRIPT=/mnt/d/Codex/Skillformer/aris-handoff/tools/mini_metadata_preread_v2.py
mkdb() { "$PY" -I -B -c "
import sqlite3,sys; c=sqlite3.connect(sys.argv[1]); c.execute('create table secret(x text)'); c.execute(\"insert into secret values('payload')\")
c.execute('create view log as select x as logfile, x as map_version from secret' if sys.argv[2]=='view' else 'create table log(logfile text, map_version text)')
sys.argv[2]!='view' and c.execute('insert into log values(?,?)', ('p_veh-1', sys.argv[2])); c.commit()" "$1" "$2"; }
mkdir -p "$T/maps/us-nv-las-vegas-strip/9.9" "$T/out"
mkdb "$T/p_veh-1_00001_00002.db" us-nv-las-vegas-strip
echo '{"us-nv-las-vegas-strip": {"version": "9.9"}, "us-ma-boston": {"version": "../../x"}}' > "$T/maps/nuplan-maps-v1.0.json"
echo g > "$T/maps/us-nv-las-vegas-strip/9.9/map.gpkg"
run() { "$PY" -I -B "$SCRIPT" "$1" "$2" "$T/out/$(date +%s%N).json" > /dev/null 2> "$T/err"; echo "exit=$? $(cut -c1-90 "$T/err")"; }
echo "ok:            $(run "$T/p_veh-1_00001_00002.db" "$T/maps")"; ls "$T/out"
echo "relative maps: $(cd "$T" && run "$T/p_veh-1_00001_00002.db" maps)"
touch "$T/p_veh-1_00001_00002.db-wal"; echo "wal sidecar:   $(run "$T/p_veh-1_00001_00002.db" "$T/maps")"; rm "$T/p_veh-1_00001_00002.db-wal"
mkdb "$T/p_veh-1_view.db" view; echo "view log:      $(run "$T/p_veh-1_view.db" "$T/maps")"
mkdb "$T/p_veh-1_bos.db" us-ma-boston; echo "bad version:   $(run "$T/p_veh-1_bos.db" "$T/maps")"
mkdb "$T/p_veh-1_x.db" "/etc"; echo "bad location:  $(run "$T/p_veh-1_x.db" "$T/maps")"
mv "$T/maps/us-nv-las-vegas-strip/9.9/map.gpkg" "$T/real.gpkg"; ln -s "$T/real.gpkg" "$T/maps/us-nv-las-vegas-strip/9.9/map.gpkg"
echo "symlink gpkg:  $(run "$T/p_veh-1_00001_00002.db" "$T/maps")"; rm "$T/maps/us-nv-las-vegas-strip/9.9/map.gpkg"; mv "$T/real.gpkg" "$T/maps/us-nv-las-vegas-strip/9.9/map.gpkg"
ln -s "$T" "$T/linkdir"; echo "symlink dir:   $(run "$T/linkdir/p_veh-1_00001_00002.db" "$T/maps")"
ln "$T/p_veh-1_00001_00002.db" "$T/p_veh-1_hard.db"; echo "hard link:     $(run "$T/p_veh-1_hard.db" "$T/maps")"
echo "outputs written: $(ls "$T/out" | wc -l) (expect 1)"
rm -rf -- "${T:?}"
