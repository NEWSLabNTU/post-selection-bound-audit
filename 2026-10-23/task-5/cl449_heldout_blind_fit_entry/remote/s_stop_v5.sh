for p in $(pgrep -u thsxw -f '/home/thsxw/cl131/cl449_blindfit/(v5|evidence_v5)/'); do kill -TERM "$p"; done
sleep 3
pgrep -u thsxw -af '/home/thsxw/cl131/cl449_blindfit/(v5|evidence_v5)/' || echo none-left
ls /home/thsxw/cl131/cl449_blindfit/evidence_v5
