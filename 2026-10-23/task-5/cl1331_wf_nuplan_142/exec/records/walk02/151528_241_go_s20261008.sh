nvidia-smi -L >/dev/null
umask 077
cat > /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2.in.$$ <<'JSONEND'
{"pair_sha256": "8e6f3485ac7bc582e064b4278d26fdf1122387b787e4633ef2c8bbd59b82bc74", "permit_pins": {"142": "541d266e9834d53658cc1e5afdb5e0067dab168f13a2243f1da44920b3efe6c3", "241": "a7c502822203867f977c448493df75e80e51709cd1394ed1998857529b46f1b9"}, "public": {"142": {"host": 142, "keys": "d2ad70ea77c1db398d204315fdb54ff0cebfa0a3087591d376bda7be341d90557a850f661857108f408b76c00f4b059e851089faa6ed987fd665edf4bf6e9a30", "spec_sha256": "206417a966e2a9ee6e67d96b90ae7fa973b014202cc8f027ce504c998c4e0901"}, "241": {"host": 241, "keys": "1d5d385135de4fefacc29f3937238139e82a4a5075fa0feae85b96dcd3594849b97f69c5e7d4794ca4fb4ba26a287640dabe4cdf8dd332874c9b4066d4316e5d", "spec_sha256": "206417a966e2a9ee6e67d96b90ae7fa973b014202cc8f027ce504c998c4e0901"}}, "stage": "s20261008"}
JSONEND
if mkdir /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2 2>/dev/null; then
  mv /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2.in.$$ /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/in.json
  CUDA_VISIBLE_DEVICES= setsid sh -c "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -I -B /home/thsxw/wf_nuplan_7b_walk_02/service/cards.py go s20261008 /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/in.json > /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/part 2>&1; mv /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/part /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/out" </dev/null >/dev/null 2>&1 &
fi
for i in $(seq 160); do [ -f /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/out ] && break; sleep 0.25; done
if [ -f /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/out ]; then tail -n 12 /home/thsxw/wf_nuplan_7b_walk_02/service/ex/job_go_s20261008_00392ec2/out; echo; echo ANSWERED; else echo STILL RUNNING; fi
