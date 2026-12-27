from datetime import datetime

entry = "  [2026-12-26 19:05:12] | WARN | source=arxiv | latency=148.7ms | msg=Rate limit approaching  "

clared_txt = entry.strip()

print(clared_txt)

date = datetime.strptime(clared_txt[1:11], "%Y-%m-%d").date()
log_level = clared_txt[24:28].lower()
latency = float(clared_txt[54:59])
message  = clared_txt[68:]

print(type(latency))
