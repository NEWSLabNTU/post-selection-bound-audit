cd /home/thsxw/cl131/cl240_placebo/v1
sha256sum ac_out/* dry_out/* tests.log ac.time dry.time dry.stderr >&2
tar -cf - ac_out dry_out tests.log ac.time dry.time dry.stderr ac.stdout ac.stderr run1.sh | gzip -n | base64 -w0
