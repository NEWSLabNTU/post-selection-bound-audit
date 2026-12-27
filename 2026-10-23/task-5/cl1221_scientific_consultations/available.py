import anthropic
try:
    cli=anthropic.Anthropic(max_retries=0,timeout=20.0)
    models=cli.models.list(limit=60)
    for m in models.data[:25]:
        print(m.id,m.display_name,str(m.created_at)[:10])
except Exception as e:
    print(type(e).__name__,getattr(e,'status_code',None))
    raise SystemExit(1)
