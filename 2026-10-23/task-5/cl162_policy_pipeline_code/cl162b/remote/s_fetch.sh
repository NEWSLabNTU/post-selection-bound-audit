B=/home/thsxw/cl131/policy_pipeline_v1_0/cl162b
cd $B && (find runs/run1_noclip runs/run2_noclip runs/run3_clip5 logs -type f; echo run.sh; echo run.rc) | sort | xargs sha256sum >&2
cd $B && tar -cf - runs/run1_noclip runs/run2_noclip runs/run3_clip5 logs run.sh run.rc | base64 -w0
