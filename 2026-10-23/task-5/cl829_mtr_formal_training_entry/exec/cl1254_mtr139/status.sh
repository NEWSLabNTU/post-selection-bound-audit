set -eu
cd /home/thsxw/cl1254_mtr139
date -Is
tail -8 audit.log
if test -f EXIT.txt; then cat EXIT.txt; if grep -q " 0$" EXIT.txt; then sha256sum -c outputs.sha256; cat outputs.sha256 0*.summary; fi; else tmux has-session -t =cl1254cpu; fi
