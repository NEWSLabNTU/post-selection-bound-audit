"""Local public-key parsing and recorder fixtures. No SSH or Linux execution."""
import base64
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import unittest
from unittest.mock import patch

import launch_once
import validation_entry

ROOT=Path(__file__).parent
PUBLIC=(ROOT/'fixtures/registered_host_matches.stdout').read_text(encoding='utf-8')
ROWS=[x for x in PUBLIC.splitlines() if x and not x.startswith('#')]
ED=next(x for x in ROWS if x.split()[1]=='ssh-ed25519')
OTHERS=[x for x in ROWS if x.split()[1]!='ssh-ed25519']

class HostParserTests(unittest.TestCase):
    def test_actual_multialgorithm_fixture(self):
        row=validation_entry.pinned_ed25519_keys(PUBLIC)
        self.assertEqual([x['fingerprint'] for x in row['selected']],[validation_entry.HOST_KEY])
        self.assertEqual([x['key_type'] for x in row['ignored_non_ed25519']],['ssh-rsa','ecdsa-sha2-nistp256'])
    def test_normal_comments_do_not_enter_key(self):
        result=validation_entry.pinned_ed25519_keys(ED+' comment with spaces \u4e2d\u6587\n')
        self.assertEqual(result['selected'][0]['fingerprint'],validation_entry.HOST_KEY)
    def test_repeated_same_ed_allowed(self):
        self.assertEqual(len(validation_entry.pinned_ed25519_keys(ED+'\n'+ED)['selected']),2)
    def test_no_ed_rejects(self):
        with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys('\n'.join(OTHERS))
    def test_wrong_ed_rejects(self):
        fields=ED.split();fields[2]=base64.b64encode(b'wrong-key').decode()
        with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys(' '.join(fields))
    def test_conflicting_ed_rejects(self):
        fields=ED.split();fields[2]=base64.b64encode(b'other-key').decode()
        with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys(ED+'\n'+' '.join(fields))
    def test_invalid_base64_rejects(self):
        for line in (ED,OTHERS[0]):
            fields=line.split();fields[2]='!invalid!'
            with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys(ED+'\n'+' '.join(fields))
    def test_truncated_record_rejects(self):
        with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys(ED+'\nhost ssh-ed25519')
    def test_revoked_and_unsupported_markers_reject(self):
        for marker in ('@revoked','@cert-authority','@unknown'):
            with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys(ED+'\n'+marker+' '+ED)
    def test_marker_on_other_algorithm_rejects(self):
        with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys(ED+'\n@revoked '+OTHERS[0])
    def test_blank_and_comment_only_reject(self):
        with self.assertRaises(ValueError):validation_entry.pinned_ed25519_keys('\n# comment\n')
    def test_ssh_flags_remain_pinned(self):
        config=json.loads((ROOT/'TRANSPORT_ASCII.json').read_text())
        row=types.SimpleNamespace(stdout=PUBLIC.encode())
        with patch.object(validation_entry.subprocess,'run',return_value=row):
            argv=validation_entry.ssh_argv(config,'BOUND_COMMAND')
        self.assertIn('HostKeyAlgorithms=ssh-ed25519',argv)
        self.assertIn('StrictHostKeyChecking=yes',argv)
        self.assertEqual(argv[-2:],[validation_entry.HOST,'BOUND_COMMAND'])

class RecorderTests(unittest.TestCase):
    def test_real_local_exit1_missing_cases_preserves_stderr(self):
        with tempfile.TemporaryDirectory(prefix='cl52-local-record-') as tmp:
            output=Path(tmp)/'out'
            argv=[sys.executable,'-B','-I','-S','-c',"import sys;sys.stderr.write('FIXTURE_ORIGINAL_ERROR\\n');sys.exit(1)"]
            row=launch_once.record_entry(argv,output,tmp)
            self.assertEqual(row['entry_exit'],1);self.assertEqual(row['state'],'NOT_REACHED')
            self.assertEqual((output/'entry.stderr').read_bytes(),b'FIXTURE_ORIGINAL_ERROR\r\n')
            self.assertTrue(row['output_complete']);self.assertEqual(row['signals_sent'],[])
            print(json.dumps({'test':'actual_local_exit1_missing_cases','record':row}))
    def test_spawn_exception_recorded_without_cases(self):
        with tempfile.TemporaryDirectory(prefix='cl52-local-record-') as tmp:
            with patch.object(launch_once.subprocess,'Popen',side_effect=OSError('fixture launch refused')):
                row=launch_once.record_entry(['NOT_EXECUTED'],Path(tmp)/'out',tmp)
            self.assertEqual(row['state'],'NOT_REACHED');self.assertEqual(row['status'],'LOCAL_EXCEPTION_INCOMPLETE')
            self.assertTrue(row['exit_code_unknown']);self.assertFalse(row['output_complete'])
    def test_timeout_preserves_partial_and_unknown_without_signals(self):
        with tempfile.TemporaryDirectory(prefix='cl52-local-record-') as tmp:
            child=types.SimpleNamespace(pid=123,returncode=None,poll=lambda:None)
            def communicate(timeout):
                raise subprocess.TimeoutExpired(['NOT_EXECUTED'],timeout,output=b'known-partial',stderr=b'known-error')
            child.communicate=communicate
            with patch.object(launch_once.subprocess,'Popen',return_value=child):
                row=launch_once.record_entry(['NOT_EXECUTED'],Path(tmp)/'out',tmp)
            self.assertEqual(row['status'],'TIMEOUT_INCOMPLETE');self.assertTrue(row['exit_code_unknown'])
            self.assertEqual(row['signals_sent'],[]);self.assertFalse(row['output_complete'])
            self.assertEqual((Path(tmp)/'out/entry.stdout').read_bytes(),b'known-partial')
            self.assertEqual((Path(tmp)/'out/entry.stderr').read_bytes(),b'known-error')
            print(json.dumps({'test':'synthetic_timeout_no_process_created','record':row}))
    def test_existing_output_refused(self):
        with tempfile.TemporaryDirectory(prefix='cl52-local-record-') as tmp:
            with patch.object(launch_once.subprocess,'Popen') as popen:
                with self.assertRaises(FileExistsError):launch_once.record_entry(['NOT_EXECUTED'],tmp,tmp)
                popen.assert_not_called()
    def test_actual_chinese_approval_semantics_and_ascii(self):
        raw=(ROOT/'fixtures/PRIOR_APPROVAL_REFERENCE_NOT_REUSABLE.json').read_bytes()
        self.assertTrue(all(x<128 for x in raw))
        obj=json.loads(raw)
        self.assertEqual(obj['approval_basis']['user_approval_text'],'批准。是否需要打开VPN？')
        self.assertEqual(obj['approval_basis']['continue_text'],'繼續執行吧，不要再犯低級錯誤')

if __name__=='__main__':unittest.main(verbosity=2)
