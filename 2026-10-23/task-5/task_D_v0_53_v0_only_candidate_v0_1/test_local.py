"""Only AST/compile and pure parameter/parser fixtures. No Linux probes."""
import ast
import hashlib
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
import v0_collect as v
import prepare_stdin as p

HERE=Path(__file__).resolve().parent
UNIT='cl52-v0-56d29a04f7c54c9a88e7cf611e49b603.scope'


class LocalOnly(unittest.TestCase):
    def test_syntax(self):
        for path in HERE.glob('*.py'):
            source=path.read_text(encoding='utf-8')
            ast.parse(source);compile(source,path.name,'exec')

    def test_in_memory_payload_syntax_no_execution(self):
        with patch('subprocess.Popen',side_effect=AssertionError('process launch forbidden')):
            payload=p.build(UNIT)
            compile(payload,'stdin-candidate','exec')
            compile(v.scope_code(),'scope-candidate','exec')
            compile(v.NAMESPACE_CODE,'namespace-candidate','exec')
            self.assertNotIn("['ssh'",payload)
            saved=HERE/'V0_STDIN.py'
            if saved.exists():self.assertEqual(saved.read_text(encoding='utf-8'),payload)

    def test_unit(self):
        self.assertEqual(v.unit_name(UNIT),UNIT)
        for item in ('old.scope','cl52-v0-x.scope',UNIT+';id',UNIT.replace('56d','56D')):
            with self.assertRaises(ValueError):v.unit_name(item)

    def test_exact_scope_parameters(self):
        args=v.scope_argv(UNIT,'/fixed/python','fixed body')
        for param in ('MemoryMax=8589934592','MemorySwapMax=0','TasksMax=64','CPUQuota=100%',
                      'RuntimeMaxSec=30s','TimeoutStopSec=5s','KillMode=control-group','SendSIGKILL=yes'):
            self.assertEqual(args.count(param),1)
        self.assertEqual(args[-7:],['/fixed/python','-B','-I','-S','-c','fixed body',UNIT])
        self.assertNotIn('--wait',args);self.assertNotIn('--pty',args)

    def test_properties(self):
        self.assertEqual(v.properties('LoadState=not-found\nActiveState=inactive\n'),
                         {'LoadState':'not-found','ActiveState':'inactive'})
        for bad in ('LoadState=loaded\nLoadState=not-found','permission denied'):
            with self.assertRaises(ValueError):v.properties(bad)

    def test_cgroup(self):
        self.assertEqual(v.cgroup_path('0::/user.slice/'+UNIT),'/'+'user.slice/'+UNIT)
        for bad in ('1:memory:/x','0::/x\n0::/y','0::/../x'):
            with self.assertRaises(ValueError):v.cgroup_path(bad)

    def test_exact_limits(self):
        good={'memory.max':'8589934592','memory.swap.max':'0','pids.max':'64','cpu.max':'100000 100000'}
        v.check_limits(good)
        for key,value in (('memory.max','max'),('memory.swap.max','1'),('pids.max','65'),
                          ('cpu.max','max 100000'),('cpu.max','200000 100000')):
            with self.assertRaises(ValueError):v.check_limits(dict(good,**{key:value}))

    def test_output_frames(self):
        value={'kind':'scope','limits':{'memory.max':'8589934592'},'namespace_exit':0}
        text='systemd diagnostic\n'+v.PREFIX+json.dumps(value)+'\n'
        self.assertEqual(v.parse_frame(text,'scope'),value)
        for bad in ('',text+text):
            with self.assertRaises(ValueError):v.parse_frame(bad,'scope')
        with self.assertRaises(json.JSONDecodeError):v.parse_frame(v.PREFIX+'{','scope')

    def test_read_status_distinguishes_unknown_absent(self):
        with patch('builtins.open',side_effect=PermissionError('fixture denied')):
            self.assertEqual(v.read_text('/fixture')['status'],'UNKNOWN')
        with patch('builtins.open',side_effect=FileNotFoundError('fixture absent')):
            self.assertEqual(v.read_text('/fixture')['status'],'ABSENT')

    def test_no_next_phase_or_mount_command(self):
        payload=p.build(UNIT)
        self.assertNotIn('mount-proc',v.scope_code().split('def scope_probe')[1].split('ns = checked')[1].split('n = parse_frame')[0])
        for prohibited in ('import torch','import numpy','import h5py','RuntimeGuard','LedgerClient'):
            self.assertNotIn(prohibited,payload)
        self.assertNotIn('systemctl stop',payload)


if __name__=='__main__':
    before={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in HERE.glob('*.py')}
    result=unittest.TextTestRunner(stream=sys.stdout,verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(LocalOnly))
    after={x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in HERE.glob('*.py')}
    print(json.dumps({'scope':'LOCAL_SYNTAX_AND_PURE_FIXTURES_ONLY','tests':result.testsRun,
      'failures':len(result.failures),'errors':len(result.errors),'code_before':before,'code_after':after,
      'unchanged':before==after,'linux_or_namespace_executed':False},sort_keys=True))
    raise SystemExit(0 if result.wasSuccessful() and before==after else 1)
