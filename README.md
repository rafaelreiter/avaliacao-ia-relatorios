# Como verificar um relatório gerado por IA?

Um resumo financeiro pode passar na validação do JSON e ainda induzir uma decisão errada. No cenário **C08**, as entradas caíram de 1.000 para 600. Na segunda rodada, o modelo escreveu **40%** sem indicar a queda. O comparativo de referência registra **−40%**.

Este repositório reúne os registros sintéticos do meu TCC de Gestão Empresarial na Faculdade de Tecnologia de São Paulo, em 2026. Usei o Qwen3-0.6B localmente com llama.cpp em CPU.

[Artigo completo](https://rafael-reiter-ia-portfolio.rafaelreiter.chatgpt.site/assets/Rafael-Reiter-TCC-IA-GereBem.pdf) · [Portfólio](https://rafael-reiter-ia-portfolio.rafaelreiter.chatgpt.site)

## Reproduzir a análise

Execute na raiz do repositório com Python 3.10 ou superior. A análise usa a biblioteca padrão, sem rede, chave de API ou instalação do modelo.

```bash
python analisar.py
python analisar.py --cenario C08
python analisar.py --cenario C08 --rodada 2
python -m unittest -v
```

O primeiro comando reconta as avaliações preservadas. O segundo limita a contagem a um cenário. O terceiro mostra entrada, referência, relatório e avaliação lado a lado no mesmo documento JSON. Para inspecionar o exemplo, compare `entrada.comparativo.variacao_pct` com `relatorio.resumo`.

O programa verifica se cada par de cenário e rodada ocorre uma única vez e se os indicadores da avaliação são booleanos. A validação ocorre antes do filtro. A execução reproduz a contagem, sem gerar novas respostas ou reclassificar as originais.

## Resultado do piloto

| Verificação | Resultado |
| --- | ---: |
| Cenários sintéticos | 10 |
| Rodadas por cenário | 3 |
| Respostas com JSON válido | 30/30 |
| Respostas com todos os caminhos e valores corretos simultaneamente | 0/30 |

O critério primário exige `cobertura_completa` e `valores_estruturados_corretos` na **mesma resposta**. A omissão do sinal no texto é uma observação qualitativa adicional. O resultado depende do modelo, do esquema e dos cenários deste piloto. Não permite estimar a precisão geral do modelo.

## Decisões de engenharia

1. Calcular totais e variações na aplicação e repassar os valores consolidados ao modelo.
2. Verificar se cada evidência aponta para o campo correto e preserva o valor de referência.
3. Conferir o sentido da variação no texto e encaminhar divergências para revisão humana.

| Arquivo | Papel na análise |
| --- | --- |
| [entradas-sinteticas.json](entradas-sinteticas.json) | Dados e referências por cenário |
| [saidas.json](saidas.json) | Relatórios e avaliações originais |
| [analisar.py](analisar.py) | Validação da amostra, recontagem e inspeção |
| [test_analisar.py](test_analisar.py) | Testes de duplicidade, omissão, tipos e critério conjunto |
| [proveniencia.json](proveniencia.json) | Origem dos registros |

**Rafael Reiter Valério** · Material para avaliação técnica e acadêmica. Todos os dados são sintéticos. O código comercial do GereBem permanece privado.
