# Avaliação de IA em relatórios gerenciais

Recorte de evidências do TG II de Rafael Reiter Valério, Gestão Empresarial, Fatec Tatuapé, 2026.

[Portfólio profissional](https://rafael-reiter-ia-portfolio.rafaelreiter.chatgpt.site) · [TCC completo — nota 10](https://rafael-reiter-ia-portfolio.rafaelreiter.chatgpt.site/assets/Rafael-Reiter-TCC-IA-GereBem.pdf)

## Questão
Um modelo local consegue redigir relatórios com evidências fiéis ao resumo determinístico fornecido?

O piloto utilizou Qwen3-0.6B com llama.cpp em CPU, 10 cenários inteiramente sintéticos e três rodadas por cenário. As 30 saídas foram JSON válido; nenhuma satisfez simultaneamente caminhos e valores do critério primário. Isso não mede a precisão geral do modelo nem demonstra ganho de produtividade.

## Conteúdo e reprodução
`entradas-sinteticas.json`: payloads e referências dos 10 cenários. `saidas.json`: relatórios e avaliações preservados das 30 execuções. `analisar.py`: recontagem auditável dos registros (Python 3, sem dependências).

Execute `python analisar.py`. O script reproduz a **análise dos registros preservados**, não a geração pelo modelo. As avaliações originais são preservadas; o script não implementa um novo juiz e não reclassifica as saídas. A versão completa do protocolo e as limitações estão no artigo acadêmico. Caminhos locais, consultas SQL e o código comercial do GereBem foram excluídos deste recorte.

## Decisão de engenharia
Separar cálculos determinísticos da narrativa, exigir referência verificável para cada evidência e revisão humana quando os critérios não forem atendidos. JSON válido sozinho não comprova fidelidade.

Autoria do estudo: Rafael Reiter Valério. Dados integralmente sintéticos. Material disponibilizado para avaliação técnica e acadêmica; nenhuma licença do software comercial é concedida.
