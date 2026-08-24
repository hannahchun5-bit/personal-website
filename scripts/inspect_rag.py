import json
from pathlib import Path
p=Path(__file__).resolve().parents[1]/'rag/chunks.jsonl'
for line in p.read_text(encoding='utf-8').splitlines():
 x=json.loads(line); print(f"{x['id']}: {x['heading']}")
