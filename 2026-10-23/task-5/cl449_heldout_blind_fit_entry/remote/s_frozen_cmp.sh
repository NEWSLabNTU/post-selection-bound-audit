B=/home/thsxw/cl131; V=$B/cl449_blindfit/v2
c() { if cmp -s "$1" "$2"; then r=IDENTICAL; else r=DIFFERENT; fi; echo "$r $(sha256sum "$1" | cut -c1-64) $1 <-> $2"; }
for f in cl240_core cl243_core cl244_core cl245_core cl247_core cl248_core cl253_core cl259_core; do c $V/frozen/cl259/$f.py $B/cl259_dirprior/v1/$f.py; done
for f in __init__ core features_v1; do c $V/frozen/cl162v12/cl162/$f.py $B/policy_pipeline_v1_2_cl224/supp01/code/cl162/$f.py; done
for f in $(cd $V/frozen/cl131/cl131 && ls *.py); do c $V/frozen/cl131/cl131/$f $B/formal_s20261007/code/cl131/$f; done
for f in ego_scorer reference_predictors; do c $V/frozen/scorer/$f.py $B/policy_pipeline_v1_2_cl224/supp01/code/inputs/scorer/$f.py; done
ls $B/policy_pipeline_v1_2_cl224/supp01/code/inputs/scorer/
