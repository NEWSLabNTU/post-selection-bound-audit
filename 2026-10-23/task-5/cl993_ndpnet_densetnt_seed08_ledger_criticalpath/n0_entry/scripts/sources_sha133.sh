# Read-only: digests of the NDPNet feature-builder files the N0 entry imports on 133 (waymo_dataset.py, build_training_scene_graph.py).
W=/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203
find "$W/sources" \( -name waymo_dataset.py -o -name build_training_scene_graph.py -o -name womd_data.py -o -name scenario_to_m2i.py \) -print0 | sort -z | xargs -0 sha256sum
