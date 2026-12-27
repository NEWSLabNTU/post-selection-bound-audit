D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s06; cd $D
# extra observation: the call of race 1 was refused and has ended; what does the report say now?
/usr/bin/python3 -I -S -B $D/wmo_evidence.py notstarted $D/t_race1/formal standin $(cat L1.txt) $D/NS_race1_after.json; echo "race 1 after the end rc=$?"
for f in chain_a.log NOT_STARTED_L1.json NOT_STARTED_L1_again.json NS_*.json race1.txt race2.txt; do echo "FILE $f $(sha256sum $f | cut -c1-64) $(base64 -w0 $f)"; done
