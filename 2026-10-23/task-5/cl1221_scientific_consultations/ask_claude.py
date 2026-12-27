"""Send only two named, pinned research-method questions to Anthropic. No attachments or tools."""
from pathlib import Path
from hashlib import sha256
import sys, anthropic
from datetime import datetime
R=Path(__file__).resolve().parent
MODEL='claude-fable-5-2'
PIN={"A":["QUESTION_CL1221_A.md","5423b3a30242d1f17fe882b29d90b0ae2b74ecdcc2d7cb2839a0176f74f9df62"],"B":["QUESTION_CL1221_B_r2.md","964d7347a07694fcd42cb1b6957e01f7fe4314edb41c1acc164d9bfd19905ba5"]}
def main(key):
    name,digest=PIN[key]
    prompt=(R/name).read_bytes()
    assert sha256(prompt).hexdigest()==digest
    out=R/('RAW_CL1221_'+key+'.md')
    assert not out.exists()
    client=anthropic.Anthropic(base_url="https://api.anthropic.com",max_retries=0,timeout=240)
    start=datetime.now().astimezone().isoformat()
    try:
        msg=client.messages.create(model=MODEL,max_tokens=6500,messages=[dict(role="user",content=prompt.decode("utf8"))])
    except Exception as e:
        print(key,type(e).__name__,getattr(e,'status_code',None),getattr(e,'type',None))
        raise SystemExit(1)
    blocks=[b.text for b in msg.content if b.type=='text']
    assert len(blocks)==1
    answer=blocks[0].encode('utf-8')
    with out.open('xb') as f: f.write(answer)
    print(key,start,datetime.now().astimezone().isoformat(),msg.model,msg.stop_reason,digest,sha256(answer).hexdigest(),len(answer))
if __name__=="__main__":main(sys.argv[1])
