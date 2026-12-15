"""Recontagem das avaliações originais. Não executa inferência."""

import argparse
from collections import Counter
import json
from pathlib import Path

BASE = Path(__file__).parent
CENARIOS = tuple(f"C{i:02d}" for i in range(1, 11))
RODADAS = (1, 2, 3)
FLAGS = ("json_valido", "cobertura_completa", "valores_estruturados_corretos")


def carregar():
    return json.loads((BASE / "saidas.json").read_text(encoding="utf-8"))


def validar(registros):
    """Exige exatamente uma execução de cada combinação de cenário e rodada."""
    esperado = Counter((c, n) for c in CENARIOS for n in RODADAS)
    encontrado = Counter()
    for r in registros:
        chave = (r["cenario"], r["rodada"])
        if type(r["rodada"]) is not int or chave not in esperado:
            raise ValueError(f"Execução desconhecida: {chave!r}")
        for campo in FLAGS:
            if not isinstance(r["avaliacao"].get(campo), bool):
                raise ValueError(f"Indicador inválido em {chave!r}: {campo}")
        encontrado[chave] += 1
    if encontrado != esperado:
        raise ValueError(f"Ausentes: {list(esperado - encontrado)}. "
                         f"Excedentes: {list(encontrado - esperado)}.")


def resumir(registros):
    avaliacoes = [r["avaliacao"] for r in registros]
    return {
        "cenarios": len({r["cenario"] for r in registros}),
        "saidas": len(registros),
        "json_valido": sum(a["json_valido"] for a in avaliacoes),
        "criterio_primario_atendido": sum(
            a["cobertura_completa"] and a["valores_estruturados_corretos"]
            for a in avaliacoes
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cenario", choices=CENARIOS)
    parser.add_argument("--rodada", type=int, choices=RODADAS)
    args = parser.parse_args()
    if args.rodada and not args.cenario:
        parser.error("--rodada requer --cenario")
    registros = carregar()
    validar(registros)
    total = resumir(registros)
    if total["json_valido"] != 30 or total["criterio_primario_atendido"] != 0:
        raise ValueError("Resultado divergente do registro do piloto.")
    resultado = total
    if args.cenario:
        grupo = [r for r in registros if r["cenario"] == args.cenario]
        resultado = resumir(grupo)
        if args.rodada:
            item = next(r for r in grupo if r["rodada"] == args.rodada)
            entradas = json.loads((BASE / "entradas-sinteticas.json").read_text(encoding="utf-8"))
            entrada = next(e for e in entradas if e["id"] == args.cenario)
            resultado = {
                "cenario": args.cenario, "rodada": args.rodada,
                "entrada": entrada["payload"], "referencia": entrada["referencia"],
                "relatorio": item["relatorio"], "avaliacao": item["avaliacao"],
            }
    print(json.dumps(resultado, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
