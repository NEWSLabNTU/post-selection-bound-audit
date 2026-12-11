cd /home/thsxw/cl131/cl247_bias/v2
sha256sum dry_out/* replay_out/REPLAY.json tests.log >&2
tar -cf - dry_out replay_out tests.log dry.time replay.time dry.stderr run1.sh | gzip -n | base64 -w0
