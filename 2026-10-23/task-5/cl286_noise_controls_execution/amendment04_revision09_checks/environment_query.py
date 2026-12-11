"""Read-only raw diagnostic, sent from a saved local file to python -B stdin."""
import datetime,json,os,platform,subprocess,sys
import numpy,h5py
print('python '+platform.python_version(),flush=True)
print('numpy '+numpy.__version__,flush=True)
print('h5py '+h5py.__version__,flush=True)
print('executable '+sys.executable,flush=True)
print('timestamp '+datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=8))).isoformat(),flush=True)
st=os.statvfs('/home')
print('home_available_bytes '+str(st.f_bavail*st.f_frsize),flush=True)
print('load_average '+json.dumps(os.getloadavg()),flush=True)
print(subprocess.check_output(['df','-B1','--output=source,fstype,size,used,avail,pcent,target','/home','/home/thsxw/cl131/cl286_noise_controls_data'],text=True),end='',flush=True)
