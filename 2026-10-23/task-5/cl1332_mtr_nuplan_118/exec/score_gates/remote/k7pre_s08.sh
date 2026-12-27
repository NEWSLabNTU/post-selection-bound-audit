nvidia-smi --query-gpu=index,memory.free --format=csv,noheader
E=/home/thsxw/mtr_eval_118_20261212; P=$E/prod_r1
ls -d $P/jobs/*s08*; ls $P/jobs/*s08*/gpu1_originals_s08.json; sha256sum $P/jobs/*s08*/gpu1_originals_s08.json
sha256sum -c <<EOF_SITE 2>&1
8708d533e96067e028e30fe2c176446ac9878d09c3d0078254dbfb9b132461f9  $P/diag_64k7/diag_float64_r3.py
d6fc56b9b739b155071afef90df80fbfad6c2cd8949a71fc78f0a5f92b7ec537  $P/diag_64k7/diag_map_selection_r2.py
85876d5573cf3e6c072c2eaa2804c71422ad450a34b1bbe7be461b380e02302f  $P/diag_64k7/judge_float64_r2.py
6bcf1ea2594c0a972611db50c0c867cec08b0ea86c106f216b936a7f9f43d86e  $P/tools/ledger_4090_r2.py
468216c043774647131e5649a8ef7d4acb0589f70ba28b9c4a151ab43b3d0262  $P/tools/ledger_4090_s08_pc.py
8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d  $P/tools/compare_ledgers.py
6d56745be87a4c86a07c435737a96779ac1813faadbc02b0a2dccb5bca248f37  $P/jobs/checks_gpu1_s08/gpu1_originals_s08.json
602c88d17e32abe6e1d76499e468a2cd7589a9c3a92364a1c02ccd30d38f4f45  $P/payload/EVAL_08_118_GPU1.json
7dacbf49081746b7adf58f76c3b60602d4773a14b9ae9d2dd81b8bceb65ae731  $E/payload/WEIGHTS_08_E40.json
04d51faca65d48f2f729d2d3bfc11eae30c9cac40d61f60720c928e1f944565b  $E/payload/A1_DERIVED_FROM_06_SEED08.json
643911881d12fe6d7840a05fc8044d4d9af6f3f42edd86802ddf1d3910093192  $E/tools/formal_model_118.py
d4eb76487a8fca85ce8ceb31e0c18843b1a916f11ac163c25b42c41d230c1492  $E/tree/label_free_entry/throughput/entry_tp.py
6580fd95caaf7f216aa2072adae5050527f32f97f0fe9aa6505487ef7aab094d  $E/tree/label_free_entry/throughput/mtr_adapter_tp.py
9860bcbbf344d173a0f8ec3d7e8bb9f3455620720c728d28c31901a69514084b  /home/thsxw/cl820/cl823/src/unitraj/models/mtr/MTR.py
EOF_SITE
ls -la /home/thsxw/labdrive_home/mtr_formal/nuplan/eval_4090_checks_20261212/gpu1_originals_s08 | head -8
ls -d $P/diag_64k7*
echo K7PRE_END
