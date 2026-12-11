nvidia-smi -L >/dev/null
E=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128
for d in $E/lib/python3.10/site-packages/metadrive_simulator-*.dist-info $E/lib/python3.10/site-packages/scenarionet-*.dist-info; do echo "== $d"; cat $d/direct_url.json 2>/dev/null; echo; cat $d/RECORD | head -5; done
ls $E/lib/python3.10/site-packages | grep -iE 'metadrive|scenarionet|seaborn|__editable__|\.pth$|\.egg-link'
cat $E/lib/python3.10/site-packages/*.pth 2>/dev/null | head; cat $E/lib/python3.10/site-packages/*.egg-link 2>/dev/null
$E/bin/python -B -I -c 'import metadrive, scenarionet; print(metadrive.__file__, scenarionet.__file__)'
grep -n seaborn /mnt/evo/thsxw/unitraj_av2_v1/repos/MetaDrive/metadrive/base_class/base_object.py | head -3
$E/bin/python -B -I -c 'import metadrive.base_class.base_object' 2>&1 | tail -2
