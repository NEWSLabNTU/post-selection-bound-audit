from pathlib import Path
p=Path(__file__).resolve().parents[2]/'cl1005_multi_object_autobot_dev/heldout_port/code/launch_gen2/call_a2.sh'
print(p.read_bytes().splitlines()[10])
print(Path(__file__).with_name('a2_admin.py').read_bytes().splitlines()[23])
