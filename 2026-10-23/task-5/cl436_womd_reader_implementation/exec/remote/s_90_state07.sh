R=/home/thsxw/cl436_womd_reader
date -Ins; uptime
for w in watch07_28 watch07_29; do echo "== $w: $(ls $R/$w 2>/dev/null | tr '\n' ' ')"; for f in seal_seen seal_sha256 gave_up heartbeat; do [ -f $R/$w/$f ] && echo "  $f: $(cat $R/$w/$f)"; done; done
for p in preaccess07_28 preaccess07_29; do echo "== $p: rc=$(cat $R/$p.rc 2>/dev/null) started=$(cat $R/$p.started 2>/dev/null) done=$(cat $R/$p.done 2>/dev/null)"; ls -ld $R/$p 2>/dev/null; tail -c 600 $R/$p.out 2>/dev/null; echo; tail -c 600 $R/$p.err 2>/dev/null; echo; done
echo "== our processes"; pgrep -u thsxw -af 'standin.real_preaccess|watch07' | cut -c1-200
ls -la /home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1 | head -40; ls /home/thsxw/cl131/cl308_womd_noise_w1/work/gates_wave1/code_wave1
