# Qzzar-Knowledge — Central pública de evidências

[English](README.md) · [Dados](data/) · [Registros originais Tier 2](benchmarks/tier2/INDEX.md) · [Metodologia](METHODOLOGY.md) · [Limitações](LIMITATIONS.md)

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
