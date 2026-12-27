# CL1191 section 3, reading only, on 241
echo "PROBE241 $(date +%s) $(date -Iseconds) $(id -u) $(/usr/bin/python3 -V)"; N=/home/thsxw/labdrive_home/mtr_formal/womd_241_20261205; ls -ld $N; df -h $N | tail -1; ls $N; mount | grep labdrive | cut -c1-260; echo "PROBE_END $(date +%s)"
