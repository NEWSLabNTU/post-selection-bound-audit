"""29N 08 administrative join only. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C7918": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/HANDOFF_FIELD_29N.md",
  "8dff326c2e7063392436c397f990d6db7e77d486bd9bc82ed298da3307cff04c"
 ],
 "C7919": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_HANDOFF_FIELD_29N.txt",
  "f583b93255f192ff05e6e963ae0c1c01604367ce5ea66ed1bf0ea7760ce44bcf"
 ],
 "C7920": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/first_field_29n.txt",
  "7cd4207f26f19f070ddab52ac5c804d0718305e19d7ecaf500727ea547245a46"
 ],
 "C8150": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "C8151": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "C8173": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/FIELD_REASON_N.txt",
  "b144c9cf64f9eb3cbd40c003c8f6939c745347876af76ef3049f80fc30b52d82"
 ],
 "C8174": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/bind_skills_n.py",
  "7ac0d86c8bcb5ddbfff8c849234ebd9a5ff5462e5dab16a31eece1dae7b5f073"
 ],
 "C8175": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/records/bind_skills_n.txt",
  "43b67b8858f678e77c5ef6810a994c4f5ba3b95fe0799e28b2d548bfe868b367"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/rebind_n.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    import difflib
    me()
    pair('C8150','C8151')
    for k in pins:raw(k)
    eq('two hashes separately measured',lines('C8175')[-1],'RESULT: PASS')
    old=lines('C7918')
    new=old.copy()
    new[3]='台北 {{NOW}}。第 07 版两技能的绝对原路径及全摘要逐条绑定，research-core 见 C:/Users/12254/.codex/skills/research-core/SKILL.md [C8176][C8178]，research-analysis 见 C:/Users/12254/.codex/skills/research-analysis/SKILL.md [C8177][C8179]，核对纪律 v4 [C27][C1800]。仅补首稿技能引注，原稿及首拒保留。下文本目录仍为上级 29n [C8150][C8151][C7918][C7919][C7920][C8173][C8174][C8175]。 '+old[3].split('。 ',1)[1]
    eq('preserved scope',new[3].endswith(old[3].split('。 ',1)[1]),True)
    eq('original body and claims changed lines',[i+1 for i,(a,b) in enumerate(zip(old,new)) if a!=b],[4])
    new[-1:-1]=["C8173 | sha | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\FIELD_REASON_N.txt | b144c9cf64f9eb3cbd40c003c8f6939c745347876af76ef3049f80fc30b52d82","C8174 | sha | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\bind_skills_n.py | 7ac0d86c8bcb5ddbfff8c849234ebd9a5ff5462e5dab16a31eece1dae7b5f073","C8175 | sha | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\bind_skills_n.txt | 43b67b8858f678e77c5ef6810a994c4f5ba3b95fe0799e28b2d548bfe868b367","C8150 | sha | T5\\cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_SIGN_AND_ENGINE_29N.md | 201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52","C8151 | sha | T5\\cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt | 84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9","C7918 | sha | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\HANDOFF_FIELD_29N.md | 8dff326c2e7063392436c397f990d6db7e77d486bd9bc82ed298da3307cff04c","C7919 | sha | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\CLAIMS_HANDOFF_FIELD_29N.txt | f583b93255f192ff05e6e963ae0c1c01604367ce5ea66ed1bf0ea7760ce44bcf","C7920 | sha | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\records\\first_field_29n.txt | 7cd4207f26f19f070ddab52ac5c804d0718305e19d7ecaf500727ea547245a46","C8176 | line | T5\\cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv | 1 | contains \"research-core 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2\"","C8178 | line | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\bind_skills_n.txt | 57 | contains \"C:/Users/12254/.codex/skills/research-core/SKILL.md observed 2c40ce9e8df2a7f6ea437966bb872462db6b0bcca6a79527168d98c9852230e2\"","C8177 | line | T5\\cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv | 2 | contains \"research-analysis c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f\"","C8179 | line | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\bind_skills_n.txt | 61 | contains \"C:/Users/12254/.codex/skills/research-analysis/SKILL.md observed c1a08d440bc3a196d2a8fc91361377f59e5af593ef616a17e4979a174955681f\""]
    eq('prior claims retained',new[4:len(old)-1]==old[4:-1],True)
    eq('new lines',len(new)-len(old),12)
    eq('unique claims',len(set(s.split(' | ')[0] for s in new if re.match(r'^C\d+ \| ',s))),235)
    before,after='HANDOFF_FIELD_29N.md','HANDOFF_FIELD_29N_r2.md'
    with (W/'records/field_binding.diff').open('x',encoding='utf8',newline='\n') as df:
        df.writelines(difflib.unified_diff([t+'\n' for t in old],[t+'\n' for t in new],before,after,n=0))
    with (W/after).open('x',encoding='utf8',newline='\n') as fd:fd.write('\n'.join(new)+'\n')
    log('prefill',sha((W/after).read_bytes()))
    me()
    log('RESULT: PASS')
