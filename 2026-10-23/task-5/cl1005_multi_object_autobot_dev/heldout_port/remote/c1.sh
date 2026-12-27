# checks of rehearsal case a2 and of the label-free run's files (names)
R=/home/thsxw/cl131/cl1005_multiobj/heldout; cd $R/v2 && . ./env.sh; N="nice -n 19 python -I -B $R/reh_code/check_run.py $R/v2 $R/cfg/prelabel_a1.json"; mkdir -p $R/checks; chmod 700 $R/checks
$N $R/reh/a2 $R/checks/a2.json; echo "rc=$?"
$N --names $R/checks/names1.json $R/prelabel $R/reh/a2_launch $R/reh/a_launch $R/cfg $R/standin/reference.log $R/standin/Q4.json; echo "rc=$?"
tail -25 $R/reh/a2_launch/2*/EVIDENCE_CHECK.txt; grep -h "^gpu0\|^pid" $R/reh/a2_launch/2*/DURING.txt | grep "thsxw" | sort -t= -k4 -n | awk -F= '{print $4}' | sort -n | tail -1; du -sb $R/reh/a2 $R/prelabel/a1 $R/standin
