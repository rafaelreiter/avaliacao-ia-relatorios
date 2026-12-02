from pathlib import Path
import json
from collections import Counter

rows=json.loads(Path(__file__).with_name("saidas.json").read_text(encoding="utf-8"))
counts=Counter(r["cenario"] for r in rows)
assert len(rows)==30 and len(counts)==10 and set(counts.values())=={3}, "Registros incompletos"
valid=sum(r["avaliacao"]["json_valido"] for r in rows)
strict=sum(bool(r["avaliacao"]["cobertura_completa"] and r["avaliacao"]["valores_estruturados_corretos"]) for r in rows)
print(json.dumps({"cenarios":len(counts),"saidas":len(rows),"json_valido":valid,"criterio_primario_atendido":strict},ensure_ascii=False,indent=2))
assert valid==30 and strict==0, "Resultado divergente do registro do piloto"
