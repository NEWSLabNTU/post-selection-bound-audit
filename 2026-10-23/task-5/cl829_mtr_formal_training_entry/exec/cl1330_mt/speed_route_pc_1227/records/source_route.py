from pathlib import Path
import sys,hashlib,json,re
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
mt=home.parent
rec=home/'records'
rec.mkdir(exist_ok=True)
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

# Static source witnesses. Do not import any of the earlier programs or checks.
pins={"C17":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],"C18":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],"C19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"C331":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\rehearsal\\read54.py","7873a386b7cf5e2f8fcbcf59def1269f39c9053c9b6e86154a919dc461c800fb"],"C505":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\post27.py","527b28de253313a97affcde67e4e8575cd7d6acb9db1a188dca83164409b27af"],"C690":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\seed41.py","19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76"],"C691":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\store41.py","a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669"],"C708":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\join27.py","ced961086992e4bfd9d5887b623d532d075e183f16beab7b97577035e1d37e13"],"C709":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\check_join.py","51ca82b463aea7df246927bb53e6ce2b367f68306febc5256dff303e4dc94e97"],"C720":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\records\\layout_note.txt","50ddd3f390e9d6dfcf8e54068e1ddce1a8465fd8d250c170aa525030a08a4f32"],"C721":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\HANDOFF_JOIN_PC_r2.md","22b9f4aea3336636b06d6799b047cf332537a9caec97080522cfab1701fd47d4"],"C722":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\speed_join_pc_1227\\CLAIMS_HANDOFF_JOIN_PC_r2.txt","f8450bfb875bc4c18c09b1db73ad55c0cfec350fd4e648917d27d4312aed8d69"]}
bounds={'C19':[(81,86),(192,220)],'C690':[(164,185),(349,352)],'C691':[(81,88),(183,231)],
        'C18':[(153,176),(348,351)],'C17':[(124,136)],'C708':[(99,143),(209,224)],
        'C709':[(98,108)],'C331':[(78,88)],'C721':[(7,15)]}
patterns={'C690':r'number_of_stage|folders|last_state|handed|receipts|finish_|stage_',
          'C691':r'handle|Store|folder|sealed|log\(', 'C505':r'^def latest|candidates=|return max\(candidates'}
for k,(name,h) in pins.items():
    raw=(root/name).read_bytes()
    ck(k+' '+name,sha(raw),h)
    lines=raw.decode('utf-8-sig').splitlines()
    if k=='C722':
        ck('prior handoff last',lines[-1],'RESULT: PASS')
        ck('prior handoff source',[v for v in lines if v.startswith('draft sha256 after fill: ')],
                                  ['draft sha256 after fill: '+pins['C721'][1]])
    for i,l in enumerate(lines,1):
        if any(a<=i<=b for a,b in bounds.get(k,())) or (k in patterns and re.search(patterns[k],l)):
            say(k,i,l)
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
