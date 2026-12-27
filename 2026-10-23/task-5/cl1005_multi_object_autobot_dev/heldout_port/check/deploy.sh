#!/bin/bash
# deploy.sh TEMPLATE OUT VER RUN FILE... : fills version and run name, then packs the files
sed "s/__VER__/$3/g; s/__RUN__/$4/g" "$1" > "$2.tmp"; python -B ../womd_port/cl1135_prelaunch/s06/check/make_deploy.py "$2.tmp" "$2" "${@:5}"; rm "$2.tmp"
