W=/home/thsxw/cl131/cl1005_multiobj/womd; D=$W/cl1135/s06; cd $D
ps -u thsxw -o pid,lstart,args | grep "cl1135/s06" | grep -v grep | grep -v "tmux: server" | cut -c1-200 > STILL_RUNNING.txt
get() { echo "FILE $1 $(sha256sum "$2" | cut -c1-64) $(base64 -w0 "$2")"; }
get chain_b.log chain_b.log; get RELEASE_2.json reh/formal_release_2/RELEASE.json; get NOT_STARTED_L2_after.json NOT_STARTED_L2_after.json; get STILL_RUNNING.txt STILL_RUNNING.txt
E=$(ls -d reh/formal_launch/2* | tail -1); for f in $E/*; do [ -f $f ] && get ev/$(basename $f) $f; done
sha256sum call_rehearsal.sh wmo_start_common.sh wmo_evidence.py verify_release.py > PLACED.txt; get PLACED.txt PLACED.txt
(cd $W/v4 && sha256sum env.sh deploy.tar ../cfg_v4/config_real.json) > V4.txt; get V4.txt V4.txt
ls $W | grep '^formal' > FORMAL.txt; get FORMAL.txt FORMAL.txt
