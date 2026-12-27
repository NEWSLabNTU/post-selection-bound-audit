# read only
date -Iseconds; R=/home/thsxw/cl131/cl1005_multiobj/heldout; ps -o pid,ppid,etimes,time,rss,cmd -u thsxw | grep "reh_code\|reference.py\|make_reh" | grep -v grep | cut -c1-160; cat $R/standin/reference.log; ls -la $R/standin $R/cfg $R/reh
