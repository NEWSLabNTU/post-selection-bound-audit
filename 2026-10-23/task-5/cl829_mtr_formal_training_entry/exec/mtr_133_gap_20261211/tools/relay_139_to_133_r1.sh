set -u
# CL1017-07 relay through this PC (139 and 133 have no SSH between them): seed-07 shared code + run config, and the
# 32 formal-ledger reference shards picked by pick_zero_windows.py (ZERO_N2_WINDOWS_32.json 48aab957...).
# 139 side: read-only tar of existing files. 133 side: writes only under the own new runtime directory.
R=/var/tmp/thsxw_mtr_womd07_139_20261210
D=/var/tmp/thsxw_mtr_womd07_133_20261211
S="ssh -o BatchMode=yes -o ConnectTimeout=20"
echo "RELAY1_START $(date -Iseconds)"
timeout 900 $S thsxw@10.4.42.139 "cd $R && tar cf - shared config_s07_a0008.json" | timeout 900 $S thsxw@10.4.42.133 "set -e; cd $D; test ! -e shared; tar xf -; (cd shared && find . -type f -print0 | sort -z | xargs -0 sha256sum) | sha256sum | sed 's/^/SHARED_MANIFEST /'; find shared -type f | wc -l | sed 's/^/SHARED_FILES /'; sha256sum config_s07_a0008.json"
echo "RELAY1_RC ${PIPESTATUS[*]} $(date -Iseconds)"
timeout 900 $S thsxw@10.4.42.139 "cd $R/production/formal && tar cf - w/decc248ce1d4c41767fbf5cd.npz w/00199423eaf9c6221656562a.npz w/f46b36e46ec71c052693bec0.npz w/0c22cd5cf1ac8f362a965af7.npz w/98bcc5b87525f666fa199c28.npz w/fab4a331e90483a395973a3e.npz w/5dff7fb6155cb34fafd10bc6.npz w/4ea1b22229c65cababed5bf4.npz w/da05c1696a56f2adcb4386e0.npz w/7573bb772cf39fdd853c3e40.npz w/f846e4dd476280085ce493fa.npz w/a1d7824d660f91d67653934c.npz w/98c6a5cfd87d80d764f505da.npz w/7cc09cf1a361cfb90bf7f271.npz w/c7a756ca7d687dcebe0a23c8.npz w/82e2d9961656137f6a6dc225.npz w/28944f06f1327872b3cde092.npz w/d0a6ec88c8a547c28ee72ae9.npz w/21113db39820a58263a0f350.npz w/97ebfe245d66589029cc69d6.npz w/3559e3b46f5fc969ac4e9bf5.npz w/5c41a12421575bcbbd8dd634.npz w/abb8e71225ce87eac21a7e0c.npz w/b40e0d7a8c2fb32026574ed6.npz w/be44ab10d221b2fb5d98dd8a.npz w/1b1ee8f9871a26a3dd1b3569.npz w/ee592a155af496c23fb87b25.npz w/0001dd43bed5f82d73606271.npz w/0db1b69c7da128649b0f320d.npz w/6e98080edb696e5f02f51657.npz w/cb6d120a93e0b798c4abc746.npz w/468a5289ca74ae2c4e4d4bb6.npz " | timeout 900 $S thsxw@10.4.42.133 "set -e; cd $D; mkdir ref_formal; tar xf - -C ref_formal; cd ref_formal; sha256sum w/*.npz; du -sb . | sed 's/^/REF_BYTES /'"
echo "RELAY2_RC ${PIPESTATUS[*]} $(date -Iseconds)"
