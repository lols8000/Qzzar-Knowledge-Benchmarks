# Qzzar-Knowledge — Central pública de evidências

[English](README.md) · [Dados](data/) · [Registros originais Tier 2](benchmarks/tier2/INDEX.md) · [Metodologia](METHODOLOGY.md) · [Limitações](LIMITATIONS.md)

[Atualização v1.4.1 — relatório visual](benchmarks/v1.4.1/README.pt-BR.md)

![Resultados v1.4.1](assets/v1.4.1-agent-results.svg)

## Novos resultados — v1.4.1

| Métrica | Neon v7 | Codex Tier 2 r1 |
|---|---:|---:|
| Aprovações finais, puro → QK | 22/27 → 27/27 | 7/12 → 8/12 |
| Tokens totais | −63,53% | −67,74% |
| Entrada sem cache | −28,04% | +19,96% |
| Custo ponderado | −48,15% | −46,10% |
| Tempo somado | −29,39% | +37,07% |

![Vantagens e desvantagens](assets/v1.4.1-tradeoffs.svg)

São 117 tentativas nas duas campanhas, com recibos completos reportados, mas sem auditoria de cada recibo nesta publicação. No Neon todos os braços passaram nos exemplos externos; a diferença de aprovação é de escopo. No Codex, QK teve 6/12 aprovações iniciais vs. 7/12 do puro. Políticas de reparo diferentes; apenas uma repetição por tarefa no Codex. O custo ponderado não é preço real.

![Runtime local](assets/v1.4.1-runtime.svg)

O IPC aquecido mostrou acelerações locais de 21,8× a 189,9× sobre SQLite frio; não representam a velocidade de toda a sessão do agente. Consulte as [amostras, relatórios e limitações](benchmarks/v1.4.1/README.pt-BR.md).

## Resultados históricos

![Resultados Tier 2](assets/tier2-results.svg)

O QK é uma tecnologia proprietária de engenharia de contexto estrutural, memória persistente e governança de implementação para agentes de programação. A hipótese é reduzir processamento redundante e melhorar a qualidade do contexto mediante mecanismos verificáveis.

| Campanha | Agente puro | QK | Redução de tokens |
|---|---:|---:|---:|
| Codex / Python | 114/128 | 126/128 | 70,22% |
| Neon / Python | 21/27 | 27/27 | 35,16% |
| Multilíngue Tier 1 | 35/36 | 36/36 | 78,68% |
| Multilíngue Tier 2 v1.3.2 | 23/36 | 23/36 | 78,78% |

No Tier 2, em Werkzeug, ai-memory e Traccar, o consumo total caiu de 9.939.743 para 2.108.914 tokens. A entrada sem cache aumentou 14,01% e o tempo somado aumentou 21,84%. As violações finais de escopo reportadas passaram de 11 para zero. Igualdade na contagem de aprovações não estabelece equivalência estatística.

Resultados internos reportados pelo autor, sem reprodução independente. O histórico inclui 15 aplicações com falha externa em uma versão experimental anterior. O motor permanece privado. A nova publicação inclui 232 células (216 oficiais e 16 canários), 231 recibos revisados completos, casos congelados, manifestos, hashes e diagnósticos. Os recibos brutos, candidatos, motor e fontes do harness sem licença confirmada não estão incluídos. A versão da campanha 53847b98 foi corrigida de v1.3.0 para v1.3.2 conforme o relatório original, sem alteração das métricas. O QK passou de 18/36 na primeira tentativa a 23/36 após reparos; o puro teve 23/36 em ambas. Foram preservadas 11 propostas intermediárias QK fora de escopo, apesar de zero violações finais.

Execute `python analysis/verify.py` para verificar a aritmética dos CSVs resumidos e, em `benchmarks/tier2`, `sha256sum -c SHA256SUMS` e `python3 verificar_relatorios.py .` para verificar os registros originais. Críticas e propostas de validação independente são bem-vindas nas Issues.
