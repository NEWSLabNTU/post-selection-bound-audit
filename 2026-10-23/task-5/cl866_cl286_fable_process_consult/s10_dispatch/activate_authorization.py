"""Materialize the reviewed local authority only after the user forwards S10.
No network, process launch, renewal, candidate edit or old-approval write.
"""
from pathlib import Path
import argparse,datetime,hashlib,json
R=Path(__file__).resolve().parent
def sha(b):return hashlib.sha256(b).hexdigest()
def activated_bytes(template):
    if template['approved'] is not False:raise ValueError('template is not pending')
    value=dict(template,approved=True)
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode('utf8')
def within(value,now):
    if not datetime.datetime.fromisoformat(value['not_before_utc'])<=now<datetime.datetime.fromisoformat(value['expires_at_utc']):raise ValueError('original window closed')
def main():
    p=argparse.ArgumentParser();p.add_argument('--user-forwarded',action='store_true');p.add_argument('--template-sha',required=True);p.add_argument('--activated-sha',required=True);p.add_argument('--dispatch-sha',required=True);a=p.parse_args()
    if not a.user_forwarded:raise ValueError('user forwarding required, preparation is not approval')
    dispatch=R/'SUPPLEMENT_CL849_S10_ATTENDED_F4_CONTINUATION.md'
    receipt=R/'CLAIMS_SUPPLEMENT_CL849_S10_ATTENDED_F4_CONTINUATION.txt'
    if sha(dispatch.read_bytes())!=a.dispatch_sha:raise ValueError('dispatch identity')
    text=receipt.read_text(encoding='utf8')
    if not text.rstrip().endswith('RESULT: PASS') or 'draft sha256 after fill: '+a.dispatch_sha not in text:raise ValueError('dispatch receipt')
    raw=(R/'AUTHORIZATION_S10_PENDING.json').read_bytes()
    if sha(raw)!=a.template_sha:raise ValueError('pending template identity')
    value=json.loads(raw);within(value,datetime.datetime.now(datetime.timezone.utc))
    body=activated_bytes(value)
    if sha(body)!=a.activated_sha:raise ValueError('activation bytes differ from independently supplied digest')
    target=R/'AUTHORIZATION_S10_ACTIVE.json'
    with target.open('xb') as f:f.write(body)
    if sha(target.read_bytes())!=a.activated_sha:raise ValueError('written authority identity')
    print(json.dumps(dict(path=str(target),sha256=a.activated_sha,remote_commands=0)))
if __name__=='__main__':main()
