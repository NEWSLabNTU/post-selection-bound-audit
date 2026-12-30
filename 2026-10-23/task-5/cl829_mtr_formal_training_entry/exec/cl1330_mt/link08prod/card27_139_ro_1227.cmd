nvidia-smi -i 0 --query-gpu=index,name,memory.used,utilization.gpu --format=csv,noheader,nounits || exit 11
test "$(id -un)" = thsxw && test "$(hostname)" = newslab-server139 || exit 12
/usr/bin/python3 -IBS -c '
import os
for path in ("/home/thsxw","/mnt/wd/thsxw","/var/tmp"):
    fd = os.open("/",os.O_RDONLY|os.O_DIRECTORY)
    try:
        for part in path[1:].split("/"):
            child = os.open(part,os.O_RDONLY|os.O_DIRECTORY|os.O_NOFOLLOW,dir_fd=fd)
            os.close(fd)
            fd = child
        st = os.fstatvfs(fd)
        if st.f_frsize <= 0 or min(st.f_bavail,st.f_favail) < 0 or st.f_favail == (1 << 64)-1:
            raise SystemExit(13)
        print(st.f_bavail * st.f_frsize,st.f_favail)
    finally:
        os.close(fd)
'
