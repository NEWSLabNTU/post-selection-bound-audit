"""Per-turn premise map and literal command/AST scan only. No directory crawl."""
import ast
import csv
import json
import re
import contextlib
import traceback
from pathlib import Path
from hashlib import sha256

D=Path(__file__).resolve().parent
R=D/'records'
T5=D.parents[6]
SOURCE=[
 [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b",
  "premise",
  "0,1"
 ],
 [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287",
  "premise",
  "0,1"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/parent29n2.sh",
  "788c8769e2281fa0174f27e02ec0e0e87c3b3d8e77d0e37978cca02d2ebaac75",
  "premise",
  "0,1"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/SOFTWARE56.json",
  "c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/P09_HOST_OBSERVE_29N.md",
  "899c2b1434f30fc03da39f7b671d0ce19fb14fad83d038ae77e3d004892d8126",
  "premise",
  "0,1"
 ],
 [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/meta.json",
  "39aee6954d10b55527c738c0d959652c8fcc73f0508339d85a6211688774ea57",
  "premise",
  "0,1"
 ],
 [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/stdout.txt",
  "5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/records/receipts_29n_hosts.txt",
  "a875c02851e2e23cc50f1fe6345f76c9a284f709cf424fb843089e8f0b31be7a",
  "premise",
  "0,1"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/init29n2.py",
  "acd67501ada8e1a1989ae92b2a36033256935a8862ae44c568178ec7cbc6c926",
  "premise",
  "0,1"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_ORIGIN_AND_SETUP_29N.md",
  "30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be",
  "premise",
  "0,1,2"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt",
  "f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df",
  "premise",
  "0,2"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/HANDOFF_P09_WRITER_HOST_29N2.md",
  "a94981628f0e3afe5c4e70ac0234fb50ea5ef0cc9b7bbea2a5c600237973005e",
  "premise",
  "0,1"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/CLAIMS_HANDOFF_P09_WRITER_HOST_29N2.txt",
  "b701a8218a00714276e872387701bab6d67f5226effa10c576688b49bd9726fb",
  "premise",
  "0"
 ],
 [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2",
  "premise",
  "0,1,2"
 ],
 [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/request.txt",
  "74ba58bcb9a2bc5ee8c42b1ea964a5934983ab066971570cfb399323489a6b2b",
  "premise",
  "0"
 ],
 [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855",
  "premise",
  "0"
 ],
 [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P09_HOST_OBSERVE_29N.txt",
  "9947bcd9c887b55bec2c55cd06d32c690f11a25c72d7de403fe04c69ef8d8031",
  "premise",
  "0,2"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/next/writer29i.py",
  "a18b0efb3ffcf22493dca0eed2c0d2dbb961a19d583d269d28a90c63ec09fd7e",
  "context",
  "-"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/probe29n.py",
  "3b5f821bd0047161b69e6b827e5963fd18fad22797c34b602e16b96d01ded13c",
  "context",
  "-"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/render29n.py",
  "4874e15244bda47c41ac4204fdbbc639a2cb0607e13151840dd427af641c7e9e",
  "context",
  "-"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29l/reservation29l.py",
  "2eb884796c862338652709a0c494e17f95b9f157fcca3f93d0077edccfddc797",
  "context",
  "-"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/make56.py",
  "61305e9c5975f65be75a002525057bae381ddbd560b0d22201cd36b311f0f036",
  "context",
  "-"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/check_observe.py",
  "449c88aa62bdf864eb53e097522eb47f4d04f6f20e48e9e8a47f3733b7ae25a5",
  "context",
  "-"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/PLAN_29N2.tsv",
  "c38f222894a40a1465f593f9290c1c3dfa9ecd46b87409d3c2de5a05329bb078",
  "context",
  "-"
 ],
 [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/records/observe_after.txt",
  "8b4577213370a729dd2db3f9a7e380edb57b74878798acb43677bd1f28c1ce99",
  "context",
  "-"
 ],
 [
  "cl1330_keyan10/wf/approval22/preflight13/install01/put241.py",
  "fd9c4d57b26c80663ef57aa3271a34e41ff7f3cf036c50996d20ad2dc374260c",
  "context",
  "-"
 ],
 [
  "cl_mainline_operations_20261222/WF7B241_INSTALL_A01_r2.md",
  "47acb96c516a5335e11548a9966cbc5a95ac6e1f8c0ed7e84b7917d6a72745d3",
  "context",
  "-"
 ],
 [
  "cl958_reviewer_tools_v6/r3/gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6",
  "tool",
  "-"
 ]
]
HERE=[
 [
  "records/commands_ready.json",
  "5aae6311daece626dd4f1463820db3cecf116b3c81370da5d60af80747191986",
  4
 ],
 [
  "records/scope.txt",
  "18559ae6045ea932bc3a047a556ad334ee23d8128c72e28f79d7cedae8edc819",
  0
 ],
 [
  "scope.py",
  "9df43de04ae8ba96e82afb2c843d544f9973c468ead5c330d66c4fd6bbf3d6a6",
  0
 ],
 [
  "put_software.py",
  "7d370ccabe4f1929f351608848cecc53a0c6d559b17b5f02d4498a756b0aa1f4",
  1
 ],
 [
  "make_request.py",
  "df4000c7381f6b83ba97b221429eaf6c76c6630230eb4cdd7fa8ec6ba8584f52",
  1
 ],
 [
  "check_packet.py",
  "11561ba9debe656a2960ac2988be523a25081963f1d11aa47a86acf7d303d8aa",
  1
 ],
 [
  "PLAN_PACKET.tsv",
  "5d851e7bbb11484856273245608dfa666c70ce758bc5cc7e4b539cf4d11cee1c",
  1
 ],
 [
  "records/editor_first.txt",
  "78f102d9e59cb56414eb1a31f5029f3cf111c5ba30eef9148ab8b1e97fdff0a9",
  3
 ],
 [
  "records/editor_v1.txt",
  "c829be7a17ee5185d701229a02d854d7ecf11456115034b36c6d40e7fbe7c9ae",
  3
 ],
 [
  "records/editor_state.json",
  "859e632f27842493120ab74748fed888ab4fdf089bc86f9ab351035d49edb518",
  3
 ],
 [
  "raw_editor.py",
  "f65d945a913f1be4eaf7d6fa8b47ae305b335c0a3cd83bb586fe923e9176e368",
  3
 ],
 [
  "records/editor_scope.txt",
  "87a83acdaaacdbe498e7fb6b10d33606167123fd78469b7a675d69e67b2d27f2",
  3
 ],
 [
  "records/editor_v2.txt",
  "2645f94186edab619a545523cc6f651929e916417355033f7c58f9120311bfd8",
  3
 ],
 [
  "records/editor.diff",
  "8fecaf4065d897501219535ed33fc1da443ca815480af2d42cb51b85a2faa893",
  3
 ],
 [
  "desk_software.py",
  "001ea28bd7926d7d71919b1c10c8a92f6762df099f3e70735aa6f612f7d6a0df",
  2
 ],
 [
  "check_admin.py",
  "eae8940f0cd837a3572ecdaf34cb10d2f7a9da623203c504424e7cef611da11d",
  2
 ],
 [
  "PLAN_ADMIN.tsv",
  "3716ce5a37b128656c56b4f7cf508314c3c2f5000d8f278e7b5fdd998ba6b736",
  2
 ],
 [
  "records/scope_output.txt",
  "48407c98672868b54b0d76fb83fdf71b367ab9d2add6c25bb75d1b06b74ca61f",
  0
 ],
 [
  "records/scope_rc.txt",
  "b658b339a04d71fc151fb9d4723da21b882b09a0f6d5e35e5d525f2933b01933",
  0
 ],
 [
  "records/check_packet.txt",
  "12d41b6a25097d8290fa3b309b328499bb0247e40e04d35bc49c5c16cb0f264d",
  1
 ],
 [
  "records/check_packet_rc.txt",
  "1280a551c2fbb78ea61921caf29f8ccd185eeeba96ac05a50f69e850eaa34e1d",
  1
 ],
 [
  "request_software.sh",
  "7490c6ba1b38106dd31fba80d3ae34ff82392f6ad348abcbcbd045db813fddbd",
  1
 ],
 [
  "records/synthetic/p09_host_29n_a01/admin/software.layout.json",
  "bcdc6ca6b26f394c4bbcdff4e80b7731289c5f1a4d4352b73c03f509caeda144",
  1
 ],
 [
  "records/synthetic/p09_host_29n_a01/admin/software.readback.json",
  "ca3ede9f1d79089d6e6de8dda19ae083a1d1271d3dd2bbc4955fb916be1018d6",
  1
 ],
 [
  "records/editor_observed.txt",
  "504c1acf4b9d42b727757fd16c2d9928a457c9e99b2125060d89648e0839cfb1",
  3
 ],
 [
  "records/raw_editor_rc.txt",
  "7af2efbf29e8b44f3935a40e4d2c2c7f10a0e8a6e5aeeade37d37e4379c3fd26",
  3
 ],
 [
  "records/synthetic_admin/sentinel.json",
  "6437c7181d0272bdfa68cc54b02a03dca093a8f66499f0b2997c7925d866df8e",
  2
 ],
 [
  "records/synthetic_admin/accepted.json",
  "0bb2d6586954fb7d0d7ea1136d0a3c932bfb2b73a92884781a3e8a9271818a5e",
  2
 ],
 [
  "records/check_admin.txt",
  "aaec0d91a53db7b5aff0fab9c796ec738738b479c6e877d64ab03b14503a8403",
  2
 ],
 [
  "records/check_admin_rc.txt",
  "e8d5f0fa632380cb5fb30e57b2f4df636ee865bd80152893f992362d70d6848b",
  2
 ]
]
BAD=re.compile(r'(?im)(?:^|[;|&{(])\s*((?:rm|ri|del|erase|remove-item|move-item|rename-item|'
               r'copy-item|set-content|clear-content|rmdir|mv|rd|format-volume|diskpart|'
               r'stop-process|taskkill|kill|start-process|invoke-expression|invoke-command|'
               r'curl|wget|ssh|scp|sftp|sudo|git|wsl|ssh_log(?:\.py)?))(?=$|[\s;|}])')
danger=set('remove unlink rename rmtree rmdir truncate chmod chown kill terminate _exit startfile popen system Popen check_call check_output connect send sendall socket urlopen eval write_bytes write_text'.split())
detail=set('exec compile replace mkdir iterdir stat fstat fsync install observe write write_new _write_new _readback open read_bytes read_text checkout collect_software input receive before'.split())


def h(b):
    return sha256(b).hexdigest()


def eq(label,a,b):
    print(label,'observed',a,'expected',b,flush=True)
    if type(a)!=type(b) or a!=b:
        raise AssertionError(label)


def scan(name,raw):
    calls=sorted((n.lineno,getattr(n.func,'attr',getattr(n.func,'id','')))
                 for n in ast.walk(ast.parse(raw)) if isinstance(n,ast.Call))
    eq('destructive/network '+name,[i for i in calls if i[1] in danger],[])
    print('manual review',name,[i for i in calls if i[1] in detail])


def main():
    my_pin=h(Path(__file__).read_bytes())
    snaps=(R/'commands_ready.json').read_bytes()
    eq('session scope',h(snaps),HERE[0][1])
    a=json.loads(snaps)
    eq('command / add / generated',(len(a['commands']),len(a['add_only']),len(a['output'])),(28,16,13))
    eq('server and missing',(a['server_calls'],a['expected_but_missing']),([],[]))
    scripts=[]
    for cmd in a['commands']:
        text=a['prefixes'][cmd['prefix']]+cmd['cmd']
        eq('command '+str(cmd['n']),(cmd['exit'],BAD.findall(text)),(0,[]))
        scripts.extend(re.findall(r'python -IBS -X utf8 "\$ready/(\w+\.py)"',text))
        if 'Out-File' in text:
            eq('no clobber '+str(cmd['n']),'-NoClobber' in text,True)
    eq('invocations',scripts,['scope.py','check_packet.py','raw_editor.py','check_admin.py'])
    eq('new paths',[k[0] for k in HERE[1:]],a['add_only']+a['output'])
    for leaf in a['empty_fixture_dirs']:
        eq('synthetic path '+leaf,(D/leaf).resolve().is_relative_to(D) and (D/leaf).is_dir(),True)
    ledger=[]
    for rel,pin,role,statement in SOURCE:
        path=T5/rel
        eq('source '+rel,h(path.read_bytes()),pin)
        ledger.append((role,statement,rel,pin,'PC ordinary or prior administrative receipt'))
    for row in (T5/SOURCE[1][0]).read_text(encoding='utf-8-sig').splitlines():
        name,pin=row.split()
        ledger.append(('tool','0',str(Path.home()/'.codex/skills'/name/'SKILL.md'),pin,'scope.py'))
    table=json.loads((T5/SOURCE[8][0]).read_bytes())
    for i,item in enumerate(table['entries']):
        ledger.append(('premise','0,1',item['source'],item['sha256'],'scope.py and renderer, fixed attachment '+str(i)))
    eq('inventory rows',len(table['entries']),56)
    for rel,pin,ref in HERE:
        p=D/rel
        eq('fixed output '+rel,p.resolve().is_relative_to(D) and p.is_file(),True)
        data=p.read_bytes()
        eq('output '+rel,h(data),pin)
        ledger.append(('premise',str(ref),p.relative_to(T5).as_posix(),pin,'PC output, tool or fixture'))
        if rel.endswith('.py'):
            scan(rel,data)
    for key,total in [('packet',9),('admin',13)]:
        lines=(D/('PLAN_'+key.upper()+'.tsv')).read_text(encoding='utf-8-sig').splitlines()
        plan=list(csv.DictReader(lines,delimiter='\t'))
        eq(key+' checks',len(plan),total)
        script='check_'+key+'.py'
        eq(key+' frozen pins',{(r['script'],r['sha256']) for r in plan},
              {((D/script).relative_to(T5).as_posix(),h((D/script).read_bytes()))})
        eq(key+' exit',(R/('check_'+key+'_rc.txt')).read_text(encoding='utf-8-sig').splitlines()[0],'exit=0')
        checks=(R/('check_'+key+'.txt')).read_text(encoding='utf-8').splitlines()
        print(key,'actual comparisons',sum(' observed ' in line and ' expected ' in line for line in checks))
    with (R/'premises.tsv').open('x',encoding='utf-8',newline='') as out:
        writer=csv.writer(out,delimiter='\t',lineterminator='\n')
        writer.writerow(['role','statements','path (T5 relative or absolute)','sha256','origin'])
        writer.writerows(ledger)
    print('ledger rows including repeated context',len(ledger))
    print('No remote call. Historic #12824 only: meta.json L1-10, request.txt complete, stdout.txt L1, stderr empty.')
    print('Not recursive. Excludes orchestrator internals, Python/PowerShell dependencies, earlier run internals and post-snapshot audit and report tools.')
    eq('self after',h(Path(__file__).read_bytes()),my_pin)
    print('PASS recorded PC actions only')

if __name__=='__main__':
    with (R/'audit_ready.txt').open('x',encoding='utf-8') as out:
        with contextlib.redirect_stdout(out),contextlib.redirect_stderr(out):
            try:
                main()
            except BaseException:
                traceback.print_exc()
                raise
