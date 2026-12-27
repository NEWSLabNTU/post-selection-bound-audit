nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0.in.$$ <<'JSONEND'
{"pair_sha256": "01c3f5d59559b86a5259a04e940d6528bb2e537b34551a0dc65ad3070840f13d", "permit_pins": {"142": "4bf15859c1770518fb2de89f583a546783168aa24228908a9d79d74f50a438cd", "241": "573ba21624b6a199eb4a6f07824f459bd520287f7978cf5a5e76329762a75005"}, "public": {"142": {"host": 142, "keys": "ab631824c9c867b5c32b79840a40273a1fccc9b01ac611a6b2e5c5393bbafc56fa028d0f1a4f0953059e7170909aefca590a84de263a589a5dcb374a38c529b7", "spec_sha256": "0f150c59f18468b97e3c26b269f45404ba728fe0dd1ec7a577dce8a020c4b7b1"}, "241": {"host": 241, "keys": "e2d2b8f75406b7ee88bb08e743dbc7ffcd5cef0382c6e0398462c70b5ef1735db8912481510445449496439ea4cc044bda3a0ecf53da9216720629032534983c", "spec_sha256": "0f150c59f18468b97e3c26b269f45404ba728fe0dd1ec7a577dce8a020c4b7b1"}}, "stage": "s20261008"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0.in.$$ /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_241_a01/service/cards.py go s20261008 /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/in.json > /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/part 2>&1; mv /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/part /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_241_a01/service/ex/job_go_s20261008_c3d322e0/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
