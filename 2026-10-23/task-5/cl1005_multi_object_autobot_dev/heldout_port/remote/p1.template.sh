# step 3: deploy the pre-label program below its own root and start it in tmux (GPU 0 shared, gate 8192 MiB)
nvidia-smi --query-gpu=index,memory.free,memory.used --format=csv,noheader
df -B1 --output=target,avail /home /mnt/evo
R=/home/thsxw/cl131/cl1005_multiobj/heldout; V=$R/__VER__
[ -e $V ] && { echo "STOP: exists"; exit 3; }
[ "$(df -B1 --output=avail /mnt/evo | tail -1)" -ge 70000000000 ] || { echo "STOP: /mnt/evo"; exit 3; }
[ "$(nvidia-smi --query-gpu=memory.free --format=csv,noheader,nounits -i 0)" -ge 8192 ] || { echo "STOP: GPU0"; exit 3; }
umask 077; mkdir -p $R $R/tmp $R/cfg $R/prelabel && mkdir $V && cd $V && echo '__B64__' | base64 -d > deploy.tar
[ "$(sha256sum deploy.tar | cut -c1-64)" = __TARSHA__ ] || { echo "STOP: tar digest"; exit 4; }
tar -xf deploy.tar && chmod 700 ho_sandbox.sh && sha256sum *.py *.sh *.json
. ./env.sh
nice -n 19 python -I -B make_config.py prelabel $R/cfg/prelabel___RUN__.json || exit 5
C=$(sha256sum $R/cfg/prelabel___RUN__.json | cut -c1-64)
tmux new-session -d -s ho_prelabel___RUN__ "cd $V && . ./env.sh && ionice -c2 -n7 nice -n 19 python -I -B ho_prelabel.py $R/cfg/prelabel___RUN__.json $C $R/prelabel/__RUN__ < /dev/null 2>&1 | tee $R/prelabel/__RUN__.log; echo rc=\${PIPESTATUS[0]} >> $R/prelabel/__RUN__.log"
sleep 45; cat $R/prelabel/__RUN__.log; pgrep -u thsxw -af "ho_prelabel.py" | head -3
