W=/home/thsxw/cl131/cl1005_multiobj/womd
echo "== ours env.sh"; cat $W/v4/env.sh; sha256sum $W/v4/env.sh
echo "== registered controller, environment and argv"; sed -n '76,125p' /home/thsxw/cl436_womd_reader/formal_dev35_evo20/control/formal_serial_controller.py
df -B1 --output=target,avail /mnt/evo /home
