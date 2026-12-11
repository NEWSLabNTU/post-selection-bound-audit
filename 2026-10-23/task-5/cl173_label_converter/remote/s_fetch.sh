cd /home/thsxw/cl131
L="cl173_converter/run.sh cl173_converter/run.rc cl173_converter/logs policy_pipeline_v1_1/repro.rc policy_pipeline_v1_1/logs $(ls cl173_converter/slices/*/HEADER.json) $(ls cl173_converter/synth/*/table_*/HEADER.json) $(ls cl173_converter/synth/*/slice_*/HEADER.json)"
find $L -type f | sort | xargs sha256sum >&2
tar -cf - $L | base64 -w0
