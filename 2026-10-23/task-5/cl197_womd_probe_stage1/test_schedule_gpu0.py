"""Exercise the serial controller with fake processes, without SSH, GPUs or data."""
import importlib.util,json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch

HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('schedule_under_test',HERE/'cl197_runtime.py')
R=importlib.util.module_from_spec(spec);spec.loader.exec_module(R)

class Scheduling(unittest.TestCase):
    def test_requested_gpu_and_minimum_memory(self):
        with patch.object(R.subprocess,'check_output',side_effect=['snapshot','0, uuid0, 10000\n1, uuid1, 20000','']):
            self.assertEqual(R.select_gpu()['gpu'],0)
        with patch.object(R.subprocess,'check_output',side_effect=['snapshot','0, uuid0, 8191\n1, uuid1, 20000','']):
            with self.assertRaisesRegex(RuntimeError,'GPU 0'):R.select_gpu()

    def test_serial_process_exit_and_all_seed_barriers(self):
        with tempfile.TemporaryDirectory(prefix='test_schedule_',dir=HERE) as tmp:
            out=Path(tmp);self.assertEqual(out.resolve().parent,HERE);events=[];processes=[]
            summary=dict(final_windows=5954,excluded_windows=0,included_indices_sha256='bound',
                         checks=dict(windows=5954,native_bitwise=5954,slot_identity=5954))
            (out/'INPUT_SUMMARY.json').write_text(json.dumps(summary))
            (out/'DONE_inputs_shared').write_text(json.dumps(dict(summary_sha256='bound',cache_index_sha256='bound')))
            (out/'STORAGE_POLICY.json').write_text('{}')
            def require(stage,seed):
                self.assertTrue((out/('DONE_%s_%s'%(stage,seed))).exists())
            class Process:
                def __init__(obj,args,**kwargs):
                    if processes:self.assertEqual(processes[-1].returncode,0)
                    stage=args[-1];seed=int(args[args.index('--seed')+1])
                    prior={'ledger':'gate','score':'ledger','stats':'score'}.get(stage)
                    if prior:require('all_'+prior,'shared')
                    self.assertEqual(kwargs['env']['CUDA_VISIBLE_DEVICES'],'0' if stage in ['gate','ledger'] else '')
                    self.assertTrue(kwargs['start_new_session'])
                    events.append((stage,seed));obj.pid=100+len(events);obj.returncode=None
                    obj.marker=out/('DONE_%s_%d'%(stage,seed));processes.append(obj)
                def poll(obj):
                    obj.marker.write_text('{}');obj.returncode=0;return 0
            with patch.object(R,'OUT',out),patch.object(R,'stop_check'),patch.object(R,'verify_runtime'),\
                 patch.object(R,'sha',return_value='bound'),patch.object(R,'require',side_effect=require),\
                 patch.object(R,'select_gpu',return_value=dict(gpu=0,uuid='uuid0',free_mib=10000,same_gpu_processes=[])),\
                 patch.object(R.subprocess,'Popen',side_effect=Process),patch.object(R.subprocess,'check_output',return_value='snapshot'):
                R.controller()
            self.assertEqual(events,[(stage,seed) for stage in ['gate','ledger','score','stats'] for seed in R.SEEDS])
            self.assertTrue((out/'DONE_run_shared').exists())

if __name__=='__main__':unittest.main(verbosity=2)
