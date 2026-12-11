echo "== thsxw unitraj tree"; ls /mnt/wd/thsxw/ /mnt/wd/thsxw/unitraj_av2_v1/ /mnt/wd/thsxw/unitraj_av2_v1/repos 2>&1
echo "== autobot.py anywhere under /mnt/wd/thsxw /home/thsxw"
timeout 300 find /mnt/wd/thsxw /home/thsxw -name autobot.py -not -path '*/site-packages/*' 2>/dev/null | head -20 | while read f; do echo "$(sha256sum "$f" | cut -c1-64) $f"; done
echo "== ckpt anywhere under /mnt/wd/thsxw /home/thsxw"
timeout 300 find /mnt/wd/thsxw /home/thsxw -name '*.ckpt' 2>/dev/null | head -40 | while read f; do ls -la "$f"; done
echo "== nuplan dir listing (other user's, read-only)"
ls -la /mnt/wd/teacup1117/carriers/AutoVLA/dataset/nuplan 2>&1 | head -20
for d in /mnt/wd/teacup1117/carriers/AutoVLA/dataset/nuplan/*; do [ -d "$d" ] && echo "$(timeout 60 du -sh "$d" 2>/dev/null | cut -f1) $d $(timeout 60 find "$d" -maxdepth 3 | head -3 | tr '\n' ' ')"; done 2>/dev/null | head -20
echo "== train data under thsxw (h5)"; timeout 120 find /mnt/wd/thsxw -maxdepth 5 -name '*.h5' 2>/dev/null | head -10; du -sh /mnt/wd/thsxw/unitraj_av2_v1/data 2>/dev/null
