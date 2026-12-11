from pathlib import Path
w=Path(__file__).parent
s=(w/'append_access.py').read_text().replace("source=w/'records/build_native_241.txt'","source=w/'records/transfer_streamed.txt'").replace("records/access_append.json","records/access_append_stream.json").replace('native history and map preparation on 241','native history and map streamed rebuild on 241')
(w/'append_access_stream.py').write_text(s)
