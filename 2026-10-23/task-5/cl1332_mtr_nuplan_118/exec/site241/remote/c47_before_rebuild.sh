nvidia-smi --query-gpu=index,memory.used --format=csv,noheader
date -Is
df -BG --output=avail,used,pcent /home | tail -1
D=/home/thsxw/cl829_mtr_dev_input_20261212
ls -la $D $D/all_01 | cut -c1-160
ls $D/all_01/windows | wc -l
ls -la /home/thsxw/cl829_mtr_input_split_r1 | cut -c1-160
sha256sum $D/all_01/WINDOWS.jsonl /home/thsxw/cl829_mtr_input_split_r1/package/tools/build_inputs_split.py /home/thsxw/cl829_mtr_input_split_r1/package/tools/FACTS_dev.json
w=$(ls $D/all_01/windows | head -1); ls -la $D/all_01/windows/$w; head -c 700 $D/all_01/windows/$w/INPUT.json; echo
head -1 $D/all_01/WINDOWS.jsonl | cut -c1-1500
uptime; free -g | sed -n 2p
ps -u thsxw -o pid,etimes,psr,pcpu,rss,args --sort=-pcpu | head -14 | cut -c1-170
echo C47_END
