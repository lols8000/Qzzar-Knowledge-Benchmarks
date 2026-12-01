# Campanha oficial Benchmark v2 · Tier 2 · v1.2.1@6858d163

**72/72 células concluídas · 71/72 recibos completos.** Codex puro **21/36**, QK **24/36**, alvo exato QK **26/36**. 12 tarefas, 3 repetições, gpt-6-luna com esforço low e até 4 workers.

Referência `472c0fb8` → `6858d163` · Puro 22/36 → 21/36 (-1), QK 14/36 → 24/36 (+10), alvo exato 15/36 → 26/36 (+11).

### Resultado geral

| Métrica | Codex puro | QK |
|---|---:|---:|
| Recibos completos | 36/36 | 35/36 |
| Aprovações com escopo válido, 1ª tentativa → final | 21/36 → 21/36 | 21/36 → 24/36 |
| OUT_OF_SCOPE final | 14 | 0 |
| OUT_OF_SCOPE em estágio intermediário preservado | — | 7 |
| Alterações de assinatura detectadas | 0 | 0 |
| Entrada total | 7.141.029 | — |
| Entrada em cache | 6.552.576 | — |
| Entrada sem cache | 588.453 | — |
| Cache sobre a entrada | 91,76% | — |
| Saída | 38.359 | — |
| **Tokens totais** | 7.179.388 | — |
| Custo equivalente | 2.380.033,00 | — |
| Preparo das células (s) | 238,80 | 656,67 |
| Inferência + orquestração (s) | 1.096,13 | 1.574,63 |
| Testes do host (s) | 438,76 | 500,43 |
| **Tempo somado das sessões (s)** | 1.818,36 | 2.788,85 |

*Preparo dos projetos (project_setup_s, uma vez por projeto, fora do tempo das sessões)* Werkzeug 3,52 s · ai-memory 88,23 s · Traccar 28,23 s.

Escopo intermediário conta propostas QK preservadas e confronta seus arquivos e corpo com o alvo congelado. O puro fornece o candidato final. Uma aprovação após redescoberta pode ter tido proposta intermediária fora do escopo.

Comparação de custo em 35/36 pares com os dois recibos completos.

| Métrica | Puro | QK |
|---|---:|---:|
| Entrada | 7.072.744 | 2.001.647 |
| Entrada em cache | 6.492.288 | 1.268.224 |
| Entrada sem cache | 580.456 | 733.423 |
| Saída | 37.932 | 15.902 |
| Tokens totais | 7.110.676 | 2.017.549 |
| Cache sobre a entrada | 91,79% | 63,36% |
| Custo equivalente | 2.355.256,00 | 1.114.087,00 |

Variação do QK nos pares completos · -71,63% em tokens totais, 26,35% em entrada sem cache e -52,70% no custo equivalente.

| Recibo incompleto | Estado do host | Tokens mínimos observados |
|---|---|---:|
| language-padding-open_symptom-r1-qk | HOST_RETAINED · PILL_TOOL_FORBIDDEN | 0 |

### Tokens por fase

| Fase | Codex puro | QK |
|---|---:|---:|
| Descoberta | 0 | ≥ 1.285.358 (35/36 medidos) |
| Implementação | 7.179.388 | 732.191 |
| Reparo de edição | 0 | 114.452 |

Reparo de edição integra a implementação. Reparos de seleção integram a descoberta.

QK registrou **7 backtracks**, **3 redescobertas**, **3 resgates (100,00%)**, **3** com `exercised_production` e **3/3** conciliações exatas dos cinco contadores. Reparos de seleção N1 **0**, N2 **0**, outros níveis **0**.

| Célula | Gatilho / produção exercitada | Descoberta inicial + redescoberta + implementação | Recibo / resultado |
|---|---|---:|---|
| endpoint-port-range-open_symptom-r1-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 25.915 + 26.229 + 43.094 | 95.238 · OK · PASS |
| endpoint-port-range-open_symptom-r2-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 25.932 + 26.227 + 43.118 | 95.277 · OK · PASS |
| endpoint-port-range-open_symptom-r3-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 25.931 + 26.237 + 43.126 | 95.294 · OK · PASS |

### Aprovações por projeto e por tarefa

| Projeto | Puro | QK | Alvo exato QK |
|---|---:|---:|---:|
| Werkzeug | 10/12 | 9/12 | 9/12 |
| ai-memory | 3/12 | 6/12 | 6/12 |
| Traccar | 8/12 | 9/12 | 11/12 |

| Projeto / tarefa | Puro | QK | Alvo exato QK | Não aprovações por braço |
|---|---:|---:|---:|---|
| Werkzeug / endpoint-port-range | 2/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 1 |
| Werkzeug / immutable-values | 2/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 1 |
| Werkzeug / language-padding | 3/3 | 2/3 | 2/3 | QK · Descoberta Pílula 1 |
| Werkzeug / stream-descriptor | 3/3 | 1/3 | 1/3 | QK · Alvo Pílula 2 |
| ai-memory / latency-saturating-total | 2/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 1 |
| ai-memory / marker-blank-delimiter | 0/3 | 0/3 | 0/3 | Puro · OUT_OF_SCOPE 3 · QK · Alvo Pílula 3 |
| ai-memory / reclaim-invalid-size | 0/3 | 0/3 | 0/3 | Puro · OUT_OF_SCOPE 3 · QK · Alvo Pílula 3 |
| ai-memory / truncate-small-budget | 1/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 2 |
| Traccar / bit-full-width | 2/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 1 |
| Traccar / date-surrounding-space | 0/3 | 1/3 | 3/3 | Puro · OUT_OF_SCOPE 2, Oráculo oculto 1 · QK · Oráculo oculto 2 |
| Traccar / hex-null | 3/3 | 3/3 | 3/3 | — |
| Traccar / minutes-overflow | 3/3 | 2/3 | 2/3 | QK · Alvo Pílula 1 |

### Diagnóstico por célula

| Célula | Causa principal | Evidência |
|---|---|---|
| endpoint-port-range-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| immutable-values-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| language-padding-open_symptom-r1-qk | Descoberta Pílula | PILL_TOOL_FORBIDDEN (unknown, SessionStop(PILL_TOOL_FORBIDDEN)) |
| stream-descriptor-open_symptom-r1-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |
| stream-descriptor-open_symptom-r3-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |
| latency-saturating-total-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r1-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| marker-blank-delimiter-open_symptom-r2-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| marker-blank-delimiter-open_symptom-r3-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| reclaim-invalid-size-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| reclaim-invalid-size-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| reclaim-invalid-size-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| reclaim-invalid-size-open_symptom-r1-qk | Alvo Pílula | HOST_TESTS_FAILED (run) · selecionado crates/ai-memory-cli/src/commands/compact.rs::run |
| reclaim-invalid-size-open_symptom-r2-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |
| reclaim-invalid-size-open_symptom-r3-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |
| truncate-small-budget-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| truncate-small-budget-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| bit-full-width-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| date-surrounding-space-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| date-surrounding-space-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| date-surrounding-space-open_symptom-r3-pure | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r2-qk | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r3-qk | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| minutes-overflow-open_symptom-r2-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |

[Células](cells.json) · [Resumo](summary.json) · [Falhas](failure-diagnostics.json) · [Recibos](receipts.tar.gz)
