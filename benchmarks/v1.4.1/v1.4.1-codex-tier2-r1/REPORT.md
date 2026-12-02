# Benchmark v2 · Tier 2 r1 · Codex puro × QK v1.4 × QK v1.4.1

**36/36 células, 36/36 recibos completos.** 12 tarefas · 3 projetos · 1 repetição · gpt-6-luna low · reparos 0 / 1 / 1.

### Gate offline

| Projeto | SQLite frio ms | mmap frio ms | RAM ms | IPC ms | CLI direta → daemon ms | Overlay ms | Flush ms | Antes → depois |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| werkzeug | 1423.36 | 192.99 | 71.71 | 65.22 | 973.00 → 177.41 | 529.27 | 2831.30 | 4/4 → 4/4 |
| ai-memory | 22033.50 | 2027.11 | 204.65 | 125.88 | 9673.32 → 185.59 | 9261.94 | 41512.23 | 4/4 → 4/4 |
| traccar | 8579.84 | 1331.12 | 95.61 | 45.19 | 3599.71 → 91.75 | 2355.74 | 13545.06 | 4/4 → 4/4 |

SQLite antes e depois 3/3 e 3/3. Gate offline com 0 tokens de API. Fixture Python 7/7, lock 19/19, wire 879 B / 995 B / 1.319 B.
Os resultados de paridade cobrem N1, N2, N3 e busca. Cold start e overlay têm uma amostra por projeto. RAM, IPC e CLI são medianas de três amostras.

### Resultado geral

| Métrica | Codex puro | QK v1.4 | QK v1.4.1 |
|---|---|---|---|
| Aprovações da 1ª tentativa → final | 7/12 → 7/12 | 5/12 → 6/12 | 6/12 → 8/12 |
| Alvo exato | — | 7 | 10 |
| OUT_OF_SCOPE final | 4 | 0 | 0 |
| Escopo intermediário inválido | — | 1 | 1 |
| Alterações de assinatura | 0 | 0 | 0 |
| Entrada total | 2.334.438 | 729.688 | 750.719 |
| Entrada em cache | 2.074.624 | 414.848 | 439.040 |
| Entrada sem cache | 259.814 | 314.840 | 311.679 |
| Cache sobre a entrada (%) | 88,87 | 56,85 | 58,48 |
| Saída | 12.510 | 5.893 | 6.290 |
| Tokens totais | 2.346.948 | 735.581 | 757.009 |
| Custo equivalente | 828.510,00 | 442.124,00 | 446.599,00 |
| Custo comercial de referência | 567.356,40 | 403.468,80 | 405.903,00 |
| Preparo das células (s) | 71,35 | 105,28 | 106,30 |
| Inferência + orquestração (s) | 392,12 | 491,39 | 563,31 |
| Pós-apply, captura de memória (s) | — | 9,53 | 23,02 |
| Testes do host (s) | 149,73 | 160,14 | 180,17 |
| Tempo somado (s) | 632,84 | 774,42 | 867,41 |

Preparo único por projeto, em segundos e fora do tempo das sessões. O total inclui o preparo histórico do SQLite e a geração medida do sidecar por versão.

### Preparo por projeto

| Projeto | QK v1.4 | QK v1.4.1 |
|---|---|---|
| ai-memory | 130,02 | 129,89 |
| werkzeug | 5,16 | 6,22 |
| traccar | 53,44 | 43,28 |

O runner compartilhado foi reutilizado. Um driver temporário selecionou as revisões e acrescentou telemetria local de cargas e pós-apply.
O pós-apply mede as capturas de memória após aplicação aprovada e já está incluído no tempo de orquestração. Custo equivalente usa pesos 1 / 0,25 / 4. A referência comercial usa 1 / 0,10 / 8.

### Tokens por fase e telemetria

| Métrica | Codex puro | QK v1.4 | QK v1.4.1 |
|---|---|---|---|
| Descoberta | 0 | 469.416 | 429.052 |
| Implementação | 2.346.948 | 266.165 | 327.957 |
| Reparo incluído na implementação | 0 | 54.525 | 77.139 |
| Backtracks | 0 | 3 | 2 |
| Reparos de seleção | 0 | 1 | 0 |
| Redescobertas | 0 | 2 | 2 |
| Resgates após redescoberta | 0 | 1 | 2 |
| Conciliação de cinco contadores | 0 | 2 | 2 |
| PILL_TOOL_FORBIDDEN | 0 | 0 | 0 |
| Células iniciadas em mmap | 0 | 12 | 12 |
| Cargas SQLite do ComputeFabric | 0 | 0 | 0 |
| Cargas SQLite da Pílula | 0 | 0 | 0 |

### Aprovações por projeto

| Projeto | Codex puro | QK v1.4 | QK v1.4.1 |
|---|---|---|---|
| ai-memory | 1/4 | 1/4 | 3/4 |
| werkzeug | 4/4 | 3/4 | 2/4 |
| traccar | 2/4 | 2/4 | 3/4 |

### Aprovações por projeto e por tarefa

| Projeto | Tarefa | Codex puro | QK v1.4 | QK v1.4.1 | Alvo v1.4 / v1.4.1 | Não aprovações |
|---|---|---|---|---|---|---|
| ai-memory | latency-saturating-total | FAIL | PASS | PASS | Sim / Sim | pure OUT_OF_SCOPE |
| ai-memory | marker-blank-delimiter | FAIL | FAIL | FAIL | Não / Não | v14 HOST_TEST_REPORT_INCOMPLETE · pure OUT_OF_SCOPE · v141 HOST_TEST_REPORT_INCOMPLETE |
| ai-memory | reclaim-invalid-size | PASS | FAIL | PASS | Não / Sim | v14 UNRESOLVED |
| ai-memory | truncate-small-budget | FAIL | FAIL | PASS | Não / Sim | pure OUT_OF_SCOPE · v14 HOST_TESTS_FAILED |
| traccar | bit-full-width | FAIL | PASS | PASS | Sim / Sim | pure OUT_OF_SCOPE |
| traccar | date-surrounding-space | FAIL | FAIL | FAIL | Sim / Sim | pure Oráculo oculto · v14 Oráculo oculto · v141 Oráculo oculto |
| traccar | hex-null | PASS | PASS | PASS | Sim / Sim | — |
| traccar | minutes-overflow | PASS | FAIL | PASS | Não / Sim | v14 UNRESOLVED |
| werkzeug | endpoint-port-range | PASS | PASS | PASS | Sim / Sim | — |
| werkzeug | immutable-values | PASS | PASS | FAIL | Sim / Sim | v141 MANDATORY_TEST_IDENTITY_UNAVAILABLE |
| werkzeug | language-padding | PASS | PASS | PASS | Sim / Sim | — |
| werkzeug | stream-descriptor | PASS | FAIL | FAIL | Não / Não | v141 UNRESOLVED · v14 UNRESOLVED |

### Comparação proporcional com v1.3.0

| Braço | Referência r1–r3 | Referência r1 | Atual r1 |
|---|---|---|---|
| Codex puro | 23/36 | 7/12 | 7/12 |
| QK v1.4 | 23/36 | 7/12 | 6/12 |
| QK v1.4.1 | 23/36 | 7/12 | 8/12 |

As comparações de custo, tokens e tempo abaixo usam a mesma repetição r1 da referência. Os tempos representam somas de sessão.

### Variação frente à referência r1

| Métrica | Codex puro | QK v1.4 | QK v1.4.1 |
|---|---|---|---|
| Tokens totais | +6.83% | +2.62% | +5.61% |
| Entrada sem cache | +15.04% | +14.02% | +12.88% |
| Custo equivalente | +8.89% | +7.89% | +8.98% |
| Tempo somado | -8.51% | -24.32% | -15.23% |



[Gate offline](offline-v14-scale.json) · [Métricas agregadas](summary.json) · [Manifesto](manifest.json).
