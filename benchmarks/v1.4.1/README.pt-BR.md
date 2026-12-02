# QK v1.4.1 — atualização experimental

[English](README.md) · [Dados dos agentes](../../data/v1.4.1-agent-metrics.csv) · [Medições locais](../../data/v1.4.1-offline.csv)

**117 execuções reportadas, duas campanhas distintas e um gate offline.** Motor proprietário; resultados internos, sem reprodução independente.

![Comparação dos agentes](../../assets/v1.4.1-agent-results.svg)

| Campanha | Puro | QK v1.4 | QK v1.4.1 |
|---|---:|---:|---:|
| Neon v7, aprovações finais | 22/27 | 27/27 | 27/27 |
| Codex Tier 2 r1, aprovações finais | 7/12 | 6/12 | 8/12 |
| Codex, primeira tentativa | 7/12 | 5/12 | 6/12 |

No Neon, todos passaram nos 27 exemplos externos; as cinco perdas do puro foram por escopo. Primeiras aprovações dos braços QK estimadas por diferença dos resgates: 20/27 e 21/27, respectivamente. O puro não teve reparo automático; os braços QK tiveram até um reparo condicional. No Codex, a amostra tem uma repetição por tarefa. Não demonstra superioridade estatística.

![Economias e aumentos](../../assets/v1.4.1-tradeoffs.svg)

O QK v1.4.1 reduz tokens totais em 63,53% no Neon e 67,74% no Codex. No Neon, entrada sem cache e tempo somado caem 28,04% e 29,39%. No Codex, essas métricas sobem 19,96% e 37,07%. O custo ponderado é uma unidade normalizada (1/0,25/4), não uma fatura. O cache não foi controlado. A nova versão não acelera uniformemente as sessões frente à v1.4: tempo +2,54% no Neon e +12,01% no Codex.

![Runtime local](../../assets/v1.4.1-runtime.svg)

O runtime residente e o IPC aquecido atingiram 21,8×, 175,0× e 189,9× sobre SQLite frio nas operações locais testadas. CLI direta para daemon: 5,5×, 52,1× e 39,2×. Não é speedup de ponta a ponta. Frio/overlay: uma amostra; RAM/IPC/CLI: três amostras e mediana. Primeiras consultas IPC: 952,34 / 3.082,69 / 514,30 ms. Os hashes registrados das quatro projeções são iguais pré/pós-flush e reindexação nos três projetos; não provam equivalência geral.

Consulte os [relatórios originais, inventário e limitações](README.md#original-source-reports-and-data). O arquivo de evidências contém agregados, não todos os recibos individuais. O manifesto Neon foi sanitizado para não expor a estrutura de arquivos do motor. Nenhum benchmark foi reexecutado. O piloto Fact Survival com TokenSlim ainda é uma proposta, não um resultado.
