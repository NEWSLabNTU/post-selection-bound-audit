nvidia-smi -L >/dev/null
umask 077
cat > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587.in.$$ <<'JSONEND'
{"pair_sha256": "634119f7dc0214b0096027d577e11275bac0ec377e58d590282be3a892b3a169", "permit_pins": {"142": "692501e4f54a150c5860509b8bad8223520ac00350f09b098304931703e32417", "241": "6aeb95923d1a9b121e041f3ceefebf869a9492c029c2fa6974eb363208a2386d"}, "public": {"142": {"host": 142, "keys": "f1b4b80028118c6e3d52eac3cb4ea1ddcfcbcfd94493107c780e68ad95e4fb24e08d841ce3d346a44e0426b55f45058823628b74d40c512ce99706605daa945b", "spec_sha256": "ebc8e953dba74a36835af4e5fd31068b8bb7d3368216390667aca984ba6a2d26"}, "241": {"host": 241, "keys": "97da4115a00ba4bde028058487ecd1a89f283ef10eb7c5583f9db99e57ba7132b8312587592bbc6f18d5ed4bc50582d3b9d6e705608be078005dd84ba745941c", "spec_sha256": "ebc8e953dba74a36835af4e5fd31068b8bb7d3368216390667aca984ba6a2d26"}}, "stage": "s20261007"}
JSONEND
if mkdir /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587 2>/dev/null; then
  mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587.in.$$ /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/home/thsxw/cl464/venv310/bin/python -I -B /tmp3/thsxw_wf/wf1206_walk_02/service/cards.py go s20261007 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/in.json > /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/part 2>&1; mv /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/part /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/out ] && break; sleep 0.25; done
if [ -f /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/out ]; then tail -n 12 /tmp3/thsxw_wf/wf1206_walk_02/service/ex/job_go_s20261007_0b2c3587/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
