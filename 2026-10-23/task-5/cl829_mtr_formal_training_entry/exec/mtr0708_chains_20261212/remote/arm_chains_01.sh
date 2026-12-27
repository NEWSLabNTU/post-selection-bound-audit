nvidia-smi
# Start the two chains detached (setsid nohup).  Seed 08 runs the MIG acceptance after b1; both wait before training for the release file.
set -eu
R=/tmp3/thsxw_mtr_formal
C=$R/mtr0708_chain
date -Is
sha256sum -c - <<S
bc3016c116f36316310e86c349679e60f71d9933300bd8a96d41997356748eaa  $C/chain_mtr.py
90b6d0cfceb3a78173757897a39ff49be1c17bab227928625c082412020a731f  $R/mig08_acceptance_20261206/tools/accept_mig08.py
775b300480e25fe77e0e990cf0f9ed8a8594534fb48ec2185d3da9af4c33c4dc  $R/control/cl829-mtr-nuplan-s20261008/MTR_NUPLAN_S20261008_CANDIDATE.json
89bbd8e6894c2a676ff1dd0bd7219069fadb3b17db564a29526875b36eb3dded  $R/control/cl829-mtr-nuplan-s20261008/launch_08_a0001.py
395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4  $R/control/cl829-mtr-nuplan-s20261007/MTR_NUPLAN_S20261007_CANDIDATE.json
28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a  $R/control/cl829-mtr-nuplan-s20261007/launch_07_a0001.py
S
(cd $R/mig08_acceptance_20261206 && sha256sum -c --quiet SUMS.sha256 && echo ACCEPT_TREE_OK)
for s in 08 07; do test ! -e $C/state_$s; done
for s in 08 07; do test ! -e $R/control/cl829-mtr-nuplan-s202610$s/RELEASE_S$s.json; done
test ! -e $R/mig08_acceptance_20261206/state
for s in 8 7; do setsid nohup /usr/bin/python3 -I -S -B $C/chain_mtr.py --seed $s --mode real > $C/chain_0$s.out 2> $C/chain_0$s.err < /dev/null & done
sleep 20
for s in 08 07; do echo "== $s"; cat $C/state_$s/chain.log; cat $C/chain_$s.err; done
pgrep -af "chain_mtr.py --seed"
echo ARM_0708_DONE
