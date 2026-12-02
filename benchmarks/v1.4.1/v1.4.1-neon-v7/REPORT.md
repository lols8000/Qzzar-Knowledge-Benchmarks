# Comparação completa — Neon puro × QK v1.4 (resident RAM) × QK v1.4.1 (daemon IPC)

Campanha exclusiva `campanha-suite-completa-9tarefas-v7-v14-vs-v141`: 9 tarefas × 3 repetições × 3 participantes. Modelo `gemini-4-neon-low`, esforço `low`, neon-puro: zero correções automáticas; v1.4: até 1 reparo condicional em cache; v1.4.1: até 1 reparo condicional em cache, ai-memory externo: não. Os resultados de campanhas anteriores não integram estes totais.

Commits fixados no manifesto:
- QK v1.4 (resident RAM): `3fc43acc7ecffc7acb31765dc47dec4495e36d98` (ref `origin/v1.4`, `max_corrections=1`).
- QK v1.4.1 (daemon IPC): `21b55eaf7ce54f6f287ac4e4e37d7236161afacb` (ref `origin/v1.4.1`, `max_corrections=1`).

Nota de `thinking_tokens`: observado em 81 recibo(s) completo(s); `thinking_tokens` já estava embutido em `output_tokens` pelo CLI (`input_tokens + output_tokens == total_tokens`).

## Todas as 81 tentativas

| Métrica | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| Tentativas | 27 | 27 | 27 |
| Aprovadas com escopo | 22 | 27 | 27 |
| Exemplos externos aprovados | 27 | 27 | 27 |
| Escopo inválido | 5 | 0 | 0 |
| Assinatura alterada | 0 | 0 | 0 |
| Aplicadas com falha externa | 0 | 0 | 0 |
| Recibos completos | 27 | 27 | 27 |
| Recibos incompletos | 0 | 0 | 0 |
| Entrada | 3.715.380 | 1.377.380 | 1.334.990 |
| Entrada cacheada | 3.008.470 | 895.337 | 826.307 |
| Entrada sem cache | 706.910 | 482.043 | 508.683 |
| Saída | 63.835 | 46.070 | 43.415 |
| Total tokens | 3.779.215 | 1.423.450 | 1.378.405 |
| Tempo somado (s) | 1.588,05 | 1.093,62 | 1.121,39 |

## Subtotal somente dos recibos completos — quantidades diferentes

| Métrica | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| Tentativas | 27 | 27 | 27 |
| Aprovadas com escopo | 22 | 27 | 27 |
| Exemplos externos aprovados | 27 | 27 | 27 |
| Escopo inválido | 5 | 0 | 0 |
| Assinatura alterada | 0 | 0 | 0 |
| Aplicadas com falha externa | 0 | 0 | 0 |
| Recibos completos | 27 | 27 | 27 |
| Recibos incompletos | 0 | 0 | 0 |
| Entrada | 3.715.380 | 1.377.380 | 1.334.990 |
| Entrada cacheada | 3.008.470 | 895.337 | 826.307 |
| Entrada sem cache | 706.910 | 482.043 | 508.683 |
| Saída | 63.835 | 46.070 | 43.415 |
| Total tokens | 3.779.215 | 1.423.450 | 1.378.405 |
| Tempo somado (s) | 1.588,05 | 1.093,62 | 1.121,39 |

Este subtotal mostra consumo efetivamente informado. Não é o custo total de braços com recibos incompletos e não deve ser usado como comparação de conjuntos iguais.

## Mesmo recorte com inferência e contabilidade completa nos participantes

| Métrica | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| Tentativas | 27 | 27 | 27 |
| Aprovadas com escopo | 22 | 27 | 27 |
| Exemplos externos aprovados | 27 | 27 | 27 |
| Escopo inválido | 5 | 0 | 0 |
| Assinatura alterada | 0 | 0 | 0 |
| Aplicadas com falha externa | 0 | 0 | 0 |
| Recibos completos | 27 | 27 | 27 |
| Recibos incompletos | 0 | 0 | 0 |
| Entrada | 3.715.380 | 1.377.380 | 1.334.990 |
| Entrada cacheada | 3.008.470 | 895.337 | 826.307 |
| Entrada sem cache | 706.910 | 482.043 | 508.683 |
| Saída | 63.835 | 46.070 | 43.415 |
| Total tokens | 3.779.215 | 1.423.450 | 1.378.405 |
| Tempo somado (s) | 1.588,05 | 1.093,62 | 1.121,39 |

## Projetos fora QzzarCore — 27 por participante (autopsexec, qproxy, qzzarsend)

| Métrica | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| Tentativas | 27 | 27 | 27 |
| Aprovadas com escopo | 22 | 27 | 27 |
| Exemplos externos aprovados | 27 | 27 | 27 |
| Escopo inválido | 5 | 0 | 0 |
| Assinatura alterada | 0 | 0 | 0 |
| Aplicadas com falha externa | 0 | 0 | 0 |
| Recibos completos | 27 | 27 | 27 |
| Recibos incompletos | 0 | 0 | 0 |
| Entrada | 3.715.380 | 1.377.380 | 1.334.990 |
| Entrada cacheada | 3.008.470 | 895.337 | 826.307 |
| Entrada sem cache | 706.910 | 482.043 | 508.683 |
| Saída | 63.835 | 46.070 | 43.415 |
| Total tokens | 3.779.215 | 1.423.450 | 1.378.405 |
| Tempo somado (s) | 1.588,05 | 1.093,62 | 1.121,39 |

## Ambos QK com inferência — puro incluído nos mesmos pares

| Métrica | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| Tentativas | 27 | 27 | 27 |
| Aprovadas com escopo | 22 | 27 | 27 |
| Exemplos externos aprovados | 27 | 27 | 27 |
| Escopo inválido | 5 | 0 | 0 |
| Assinatura alterada | 0 | 0 | 0 |
| Aplicadas com falha externa | 0 | 0 | 0 |
| Recibos completos | 27 | 27 | 27 |
| Recibos incompletos | 0 | 0 | 0 |
| Entrada | 3.715.380 | 1.377.380 | 1.334.990 |
| Entrada cacheada | 3.008.470 | 895.337 | 826.307 |
| Entrada sem cache | 706.910 | 482.043 | 508.683 |
| Saída | 63.835 | 46.070 | 43.415 |
| Total tokens | 3.779.215 | 1.423.450 | 1.378.405 |
| Tempo somado (s) | 1.588,05 | 1.093,62 | 1.121,39 |

## Ambos QK aprovados — puro incluído nos mesmos pares

| Métrica | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| Tentativas | 27 | 27 | 27 |
| Aprovadas com escopo | 22 | 27 | 27 |
| Exemplos externos aprovados | 27 | 27 | 27 |
| Escopo inválido | 5 | 0 | 0 |
| Assinatura alterada | 0 | 0 | 0 |
| Aplicadas com falha externa | 0 | 0 | 0 |
| Recibos completos | 27 | 27 | 27 |
| Recibos incompletos | 0 | 0 | 0 |
| Entrada | 3.715.380 | 1.377.380 | 1.334.990 |
| Entrada cacheada | 3.008.470 | 895.337 | 826.307 |
| Entrada sem cache | 706.910 | 482.043 | 508.683 |
| Saída | 63.835 | 46.070 | 43.415 |
| Total tokens | 3.779.215 | 1.423.450 | 1.378.405 |
| Tempo somado (s) | 1.588,05 | 1.093,62 | 1.121,39 |

## Casos originais (9 tarefas)

| Métrica | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| Tentativas | 27 | 27 | 27 |
| Aprovadas com escopo | 22 | 27 | 27 |
| Exemplos externos aprovados | 27 | 27 | 27 |
| Escopo inválido | 5 | 0 | 0 |
| Assinatura alterada | 0 | 0 | 0 |
| Aplicadas com falha externa | 0 | 0 | 0 |
| Recibos completos | 27 | 27 | 27 |
| Recibos incompletos | 0 | 0 | 0 |
| Entrada | 3.715.380 | 1.377.380 | 1.334.990 |
| Entrada cacheada | 3.008.470 | 895.337 | 826.307 |
| Entrada sem cache | 706.910 | 482.043 | 508.683 |
| Saída | 63.835 | 46.070 | 43.415 |
| Total tokens | 3.779.215 | 1.423.450 | 1.378.405 |
| Tempo somado (s) | 1.588,05 | 1.093,62 | 1.121,39 |

## Por projeto

| Projeto/tarefa | Participante | Aprovados/tentativas | Exemplos | Entrada | Cache | Sem cache | Saída | Total | Segundos | Recibos completos |
|---|---|---|---|---|---|---|---|---|---|---|
| qproxy | Neon puro | 6/6 | 6 | 514.202 | 400.536 | 113.666 | 7.538 | 521.740 | 208,79 | 6/6 |
| qproxy | QK v1.4 (resident RAM) | 6/6 | 6 | 182.516 | 115.888 | 66.628 | 5.149 | 187.665 | 151,15 | 6/6 |
| qproxy | QK v1.4.1 (daemon IPC) | 6/6 | 6 | 182.345 | 107.823 | 74.522 | 5.080 | 187.425 | 141,48 | 6/6 |
| qzzarsend | Neon puro | 6/6 | 6 | 458.053 | 337.127 | 120.926 | 14.929 | 472.982 | 273,59 | 6/6 |
| qzzarsend | QK v1.4 (resident RAM) | 6/6 | 6 | 246.078 | 174.004 | 72.074 | 17.203 | 263.281 | 244,97 | 6/6 |
| qzzarsend | QK v1.4.1 (daemon IPC) | 6/6 | 6 | 204.217 | 128.294 | 75.923 | 15.287 | 219.504 | 216,90 | 6/6 |
| autopsexec | Neon puro | 10/15 | 15 | 2.743.125 | 2.270.807 | 472.318 | 41.368 | 2.784.493 | 1.105,68 | 15/15 |
| autopsexec | QK v1.4 (resident RAM) | 15/15 | 15 | 948.786 | 605.445 | 343.341 | 23.718 | 972.504 | 697,49 | 15/15 |
| autopsexec | QK v1.4.1 (daemon IPC) | 15/15 | 15 | 948.428 | 590.190 | 358.238 | 23.048 | 971.476 | 763,00 | 15/15 |

## Por tarefa

| Projeto/tarefa | Participante | Aprovados/tentativas | Exemplos | Entrada | Cache | Sem cache | Saída | Total | Segundos | Recibos completos |
|---|---|---|---|---|---|---|---|---|---|---|
| ascii_rule_hosts | Neon puro | 3/3 | 3 | 274.934 | 223.201 | 51.733 | 3.539 | 278.473 | 103,82 | 3/3 |
| ascii_rule_hosts | QK v1.4 (resident RAM) | 3/3 | 3 | 91.723 | 61.659 | 30.064 | 2.976 | 94.699 | 77,64 | 3/3 |
| ascii_rule_hosts | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 91.514 | 53.590 | 37.924 | 2.804 | 94.318 | 79,29 | 3/3 |
| malformed_header_line | Neon puro | 3/3 | 3 | 239.268 | 177.335 | 61.933 | 3.999 | 243.267 | 104,97 | 3/3 |
| malformed_header_line | QK v1.4 (resident RAM) | 3/3 | 3 | 90.793 | 54.229 | 36.564 | 2.173 | 92.966 | 73,52 | 3/3 |
| malformed_header_line | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 90.831 | 54.233 | 36.598 | 2.276 | 93.107 | 62,19 | 3/3 |
| quick_reply_malformed_entry | Neon puro | 3/3 | 3 | 214.019 | 160.366 | 53.653 | 4.104 | 218.123 | 97,08 | 3/3 |
| quick_reply_malformed_entry | QK v1.4 (resident RAM) | 3/3 | 3 | 94.487 | 63.804 | 30.683 | 2.819 | 97.306 | 67,89 | 3/3 |
| quick_reply_malformed_entry | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 94.387 | 63.472 | 30.915 | 2.735 | 97.122 | 75,60 | 3/3 |
| view_once_text | Neon puro | 3/3 | 3 | 244.034 | 176.761 | 67.273 | 10.825 | 254.859 | 176,50 | 3/3 |
| view_once_text | QK v1.4 (resident RAM) | 3/3 | 3 | 151.591 | 110.200 | 41.391 | 14.384 | 165.975 | 177,08 | 3/3 |
| view_once_text | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 109.830 | 64.822 | 45.008 | 12.552 | 122.382 | 141,30 | 3/3 |
| inf_anchor | Neon puro | 0/3 | 3 | 690.214 | 575.798 | 114.416 | 9.272 | 699.486 | 279,70 | 3/3 |
| inf_anchor | QK v1.4 (resident RAM) | 3/3 | 3 | 131.513 | 73.347 | 58.166 | 3.144 | 134.657 | 130,13 | 3/3 |
| inf_anchor | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 131.440 | 72.929 | 58.511 | 3.036 | 134.476 | 155,35 | 3/3 |
| literal_quotes | Neon puro | 1/3 | 3 | 630.254 | 533.165 | 97.089 | 6.943 | 637.197 | 224,48 | 3/3 |
| literal_quotes | QK v1.4 (resident RAM) | 3/3 | 3 | 129.128 | 62.760 | 66.368 | 1.885 | 131.013 | 134,59 | 3/3 |
| literal_quotes | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 129.194 | 73.316 | 55.878 | 1.913 | 131.107 | 130,29 | 3/3 |
| retry_schedule | Neon puro | 3/3 | 3 | 666.699 | 560.349 | 106.350 | 12.978 | 679.677 | 259,46 | 3/3 |
| retry_schedule | QK v1.4 (resident RAM) | 3/3 | 3 | 140.955 | 73.291 | 67.664 | 4.979 | 145.934 | 116,60 | 3/3 |
| retry_schedule | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 140.568 | 69.531 | 71.037 | 4.630 | 145.198 | 114,22 | 3/3 |
| dns_empty_labels | Neon puro | 3/3 | 3 | 417.204 | 334.238 | 82.966 | 7.483 | 424.687 | 219,79 | 3/3 |
| dns_empty_labels | QK v1.4 (resident RAM) | 3/3 | 3 | 279.028 | 201.423 | 77.605 | 7.688 | 286.716 | 167,46 | 3/3 |
| dns_empty_labels | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 278.837 | 187.465 | 91.372 | 7.538 | 286.375 | 185,64 | 3/3 |
| integer_nonfinite | Neon puro | 3/3 | 3 | 338.754 | 267.257 | 71.497 | 4.692 | 343.446 | 122,25 | 3/3 |
| integer_nonfinite | QK v1.4 (resident RAM) | 3/3 | 3 | 268.162 | 194.624 | 73.538 | 6.022 | 274.184 | 148,72 | 3/3 |
| integer_nonfinite | QK v1.4.1 (daemon IPC) | 3/3 | 3 | 268.389 | 186.949 | 81.440 | 5.931 | 274.320 | 177,50 | 3/3 |

## Consumo conhecido por projeto — somente recibos completos

| Projeto/tarefa | Participante | Recibos completos/total | Entrada | Cache | Sem cache | Saída | Total conhecido |
|---|---|---|---|---|---|---|---|
| qproxy | Neon puro | 6/6 | 514.202 | 400.536 | 113.666 | 7.538 | 521.740 |
| qproxy | QK v1.4 (resident RAM) | 6/6 | 182.516 | 115.888 | 66.628 | 5.149 | 187.665 |
| qproxy | QK v1.4.1 (daemon IPC) | 6/6 | 182.345 | 107.823 | 74.522 | 5.080 | 187.425 |
| qzzarsend | Neon puro | 6/6 | 458.053 | 337.127 | 120.926 | 14.929 | 472.982 |
| qzzarsend | QK v1.4 (resident RAM) | 6/6 | 246.078 | 174.004 | 72.074 | 17.203 | 263.281 |
| qzzarsend | QK v1.4.1 (daemon IPC) | 6/6 | 204.217 | 128.294 | 75.923 | 15.287 | 219.504 |
| autopsexec | Neon puro | 15/15 | 2.743.125 | 2.270.807 | 472.318 | 41.368 | 2.784.493 |
| autopsexec | QK v1.4 (resident RAM) | 15/15 | 948.786 | 605.445 | 343.341 | 23.718 | 972.504 |
| autopsexec | QK v1.4.1 (daemon IPC) | 15/15 | 948.428 | 590.190 | 358.238 | 23.048 | 971.476 |

## Consumo conhecido por tarefa — somente recibos completos

| Projeto/tarefa | Participante | Recibos completos/total | Entrada | Cache | Sem cache | Saída | Total conhecido |
|---|---|---|---|---|---|---|---|
| ascii_rule_hosts | Neon puro | 3/3 | 274.934 | 223.201 | 51.733 | 3.539 | 278.473 |
| ascii_rule_hosts | QK v1.4 (resident RAM) | 3/3 | 91.723 | 61.659 | 30.064 | 2.976 | 94.699 |
| ascii_rule_hosts | QK v1.4.1 (daemon IPC) | 3/3 | 91.514 | 53.590 | 37.924 | 2.804 | 94.318 |
| malformed_header_line | Neon puro | 3/3 | 239.268 | 177.335 | 61.933 | 3.999 | 243.267 |
| malformed_header_line | QK v1.4 (resident RAM) | 3/3 | 90.793 | 54.229 | 36.564 | 2.173 | 92.966 |
| malformed_header_line | QK v1.4.1 (daemon IPC) | 3/3 | 90.831 | 54.233 | 36.598 | 2.276 | 93.107 |
| quick_reply_malformed_entry | Neon puro | 3/3 | 214.019 | 160.366 | 53.653 | 4.104 | 218.123 |
| quick_reply_malformed_entry | QK v1.4 (resident RAM) | 3/3 | 94.487 | 63.804 | 30.683 | 2.819 | 97.306 |
| quick_reply_malformed_entry | QK v1.4.1 (daemon IPC) | 3/3 | 94.387 | 63.472 | 30.915 | 2.735 | 97.122 |
| view_once_text | Neon puro | 3/3 | 244.034 | 176.761 | 67.273 | 10.825 | 254.859 |
| view_once_text | QK v1.4 (resident RAM) | 3/3 | 151.591 | 110.200 | 41.391 | 14.384 | 165.975 |
| view_once_text | QK v1.4.1 (daemon IPC) | 3/3 | 109.830 | 64.822 | 45.008 | 12.552 | 122.382 |
| inf_anchor | Neon puro | 3/3 | 690.214 | 575.798 | 114.416 | 9.272 | 699.486 |
| inf_anchor | QK v1.4 (resident RAM) | 3/3 | 131.513 | 73.347 | 58.166 | 3.144 | 134.657 |
| inf_anchor | QK v1.4.1 (daemon IPC) | 3/3 | 131.440 | 72.929 | 58.511 | 3.036 | 134.476 |
| literal_quotes | Neon puro | 3/3 | 630.254 | 533.165 | 97.089 | 6.943 | 637.197 |
| literal_quotes | QK v1.4 (resident RAM) | 3/3 | 129.128 | 62.760 | 66.368 | 1.885 | 131.013 |
| literal_quotes | QK v1.4.1 (daemon IPC) | 3/3 | 129.194 | 73.316 | 55.878 | 1.913 | 131.107 |
| retry_schedule | Neon puro | 3/3 | 666.699 | 560.349 | 106.350 | 12.978 | 679.677 |
| retry_schedule | QK v1.4 (resident RAM) | 3/3 | 140.955 | 73.291 | 67.664 | 4.979 | 145.934 |
| retry_schedule | QK v1.4.1 (daemon IPC) | 3/3 | 140.568 | 69.531 | 71.037 | 4.630 | 145.198 |
| dns_empty_labels | Neon puro | 3/3 | 417.204 | 334.238 | 82.966 | 7.483 | 424.687 |
| dns_empty_labels | QK v1.4 (resident RAM) | 3/3 | 279.028 | 201.423 | 77.605 | 7.688 | 286.716 |
| dns_empty_labels | QK v1.4.1 (daemon IPC) | 3/3 | 278.837 | 187.465 | 91.372 | 7.538 | 286.375 |
| integer_nonfinite | Neon puro | 3/3 | 338.754 | 267.257 | 71.497 | 4.692 | 343.446 |
| integer_nonfinite | QK v1.4 (resident RAM) | 3/3 | 268.162 | 194.624 | 73.538 | 6.022 | 274.184 |
| integer_nonfinite | QK v1.4.1 (daemon IPC) | 3/3 | 268.389 | 186.949 | 81.440 | 5.931 | 274.320 |

## Estados

| Estado | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| PASS | 22 | 27 | 27 |
| PROPOSAL_REJECTED | 5 | 0 | 0 |

## Estados do host

| Estado | Neon puro | QK v1.4 (resident RAM) | QK v1.4.1 (daemon IPC) |
|---|---|---|---|
| APPLIED | 0 | 27 | 27 |
| None | 27 | 0 | 0 |

## Resumo de reparos em cache por braço

| Participante | Política | Acionamentos (Turno 2+) | Resgates (PASS) | Taxa de resgate | Entrada reparos | Entrada cacheada | % Cache hit | Entrada sem cache | Saída reparos |
|---|---|---|---|---|---|---|---|---|---|
| Neon puro | zero correções automáticas | 0 | 0 | — | 0 | 0 | — | 0 | 0 |
| QK v1.4 (resident RAM) | até 1 reparo condicional em cache | 7 | 7 | 100,00% | 326.467 | 287.155 | 87,96% | 39.312 | 9.439 |
| QK v1.4.1 (daemon IPC) | até 1 reparo condicional em cache | 6 | 6 | 100,00% | 283.334 | 236.365 | 83,42% | 46.969 | 6.159 |

## Leitura e limites

Aprovação exige entrega, testes do host, exemplos externos e escopo válido. Uma proposta retida que passa nos exemplos continua sem aprovação. Repetições não são tarefas independentes. O tempo é a soma das sessões, não o tempo de relógio da campanha. O cache não foi controlado e tokens não representam preço financeiro.

Os subtotais conhecidos não substituem custos ausentes. O relatório padrão e os arquivos `cells.json`, `summary.json`, `failure-diagnostics.json`, `task-results.csv` e `report-verification.json` preservam a auditoria por célula. Os repositórios de teste e artefatos permanecem locais e fora do Git do QK.
