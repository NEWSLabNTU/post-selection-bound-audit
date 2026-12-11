date -Iseconds
@@FILE build_inputs_r2.py /home/thsxw/cl417_exposure/ctl/build_inputs_r2.py
cd /home/thsxw/cl417_exposure/ctl || exit 3
nohup setsid nice -n 10 python3 -B -I /home/thsxw/cl417_exposure/ctl/build_inputs_r2.py > /home/thsxw/cl417_exposure/ctl/inputs_r2.out 2> /home/thsxw/cl417_exposure/ctl/inputs_r2.err < /dev/null &
echo "pid=$!"
