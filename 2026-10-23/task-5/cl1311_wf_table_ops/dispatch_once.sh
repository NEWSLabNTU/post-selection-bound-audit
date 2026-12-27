set -eu
umask 077
ulimit -c 0
test "$(id -un)" = thsxw
test "$(hostname)" = arm-a100
cd /tmp3/thsxw_wf/womd_v1
test "$(pwd -P)" = /tmp3/thsxw_wf/womd_v1
for n in wft_tables_cl1308_a01 wft_tables_cl1308_control_a01; do test ! -e "$n" && test ! -L "$n" || exit 41; done
cd wft_tables_cl1308_entry
sha256sum --check --strict --status <<'SHA'
6cfcbb430ec60c62cbac735cf7391e04aadafdfb455db01725ceff109ecb9010  cl1308_wf_womd_tables/__init__.py
db1f8afda884b0b00bc9859c38ddf4ad02f5d3a3c9770fc3702bea09de9f85d5  cl1308_wf_womd_tables/consumer.py
adef77b6931a19193e2e260f8024d814d68a1f92c097a87680c2c988e427f6a9  cl1308_wf_womd_tables/identity.json
4bcda6fb1efa102dea7e15ad228f0b885de1e79fed2ae641a44f53ba2cc5d27c  cl1308_wf_womd_tables/independent.py
4316915cf7b10b606d74abc5f93cc6d0c17cb69e4e97bf0ce7aa66ee15cc9731  cl1308_wf_womd_tables/private.py
0a5aef322a1bc7ffe497d9dee71d5e800d4bad501018dbeb03e02903ec812a1c  cl1308_wf_womd_tables/tables.py
e87ee636d2a70a08ac0eceeeae64437712ceada98102cc116316cb28fe9fafdd  contract.py
1cbc149881c5ef203b32d0f9cdaebbb1c9423823528676c38b438df26a1cbce2  outer.sh
f03f440f88b21b88d133411fa85b33062eee7f23e6f4692f3cda15ca2260c546  supervisor.py
0e208f39de010f0b98e7d1fd22deb3e205ded7590a493235f6ac61ad7a013206  FILES.json
b13cd9190a6cc41db96d227d453c8808b9377043655b6691679e0270edf56288  receipts/ACTIVE.json
944624c9a14da2d496e199ab4607bfb1c6eee075774a59b69766ba1267d14749  receipts/administrative.json
033e8066c8214ed5ff543d0afa2850bc6bfed2b8fde9ea69dde63b1ad3357914  receipts/public.json
a85a53da29a2819892042db806459a4082fdcd3cbb4c722a1a3e83c37a9842ae  receipts/terminal.json
SHA
date -Is
tmux -L WFTABLE1308a01 -f /dev/null new-session -d -s WF-TABLE-CL1308-a01 -x 700 -y 30 /bin/bash --noprofile --norc -c 'set -eu; tmux -L WFTABLE1308a01 set-option -w -t WF-TABLE-CL1308-a01 remain-on-exit on; exec /usr/bin/env -i HOME=/home/thsxw USER=thsxw PATH=/usr/bin:/bin LANG=C.UTF-8 CUDA_VISIBLE_DEVICES="" OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 /bin/bash --noprofile --norc /tmp3/thsxw_wf/womd_v1/wft_tables_cl1308_entry/outer.sh 0e208f39de010f0b98e7d1fd22deb3e205ded7590a493235f6ac61ad7a013206 b13cd9190a6cc41db96d227d453c8808b9377043655b6691679e0270edf56288'
tmux -L WFTABLE1308a01 display-message -p -t WF-TABLE-CL1308-a01 '#{session_name} #{pane_pid} dead=#{pane_dead} status=#{pane_dead_status}'
