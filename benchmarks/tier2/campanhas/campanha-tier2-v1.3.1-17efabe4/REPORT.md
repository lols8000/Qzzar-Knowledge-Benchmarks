# Campanha oficial Benchmark v2 · Tier 2 · v1.3.1@17efabe4

**72/72 células concluídas · 72/72 recibos completos.** Codex puro **21/36**, QK **27/36**, alvo exato QK **29/36**. 12 tarefas, 3 repetições, gpt-6-luna com esforço low e até 4 workers.

Referência `6858d163` → `17efabe4` · Puro 21/36 → 21/36, QK 24/36 → 27/36, alvo exato 26/36 → 29/36. Na referência, QK teve −71,63% em tokens, +26,35% em entrada sem cache, −52,70% em custo equivalente, 656,67 s em preparo e +53,37% em tempo somado.
### Auditoria do harness

SHA-256 anterior `2e0bf386590c13dc75c3fa9dbeecbe642a8bf1e6ccf153e6fe977e2623ed0eb2`. Novo `0843e8a50cfbe7243f5fe1a1eeca6bfd69911fae1a91b32b33a9f19d7e151aac`.

| Projeto | Geração única (s) | Preparo total do projeto (s) | Preparo no gate (s) | ComputeFabric / PillIndex |
|---|---:|---:|---:|---|
| ai-memory | 22,33 | 110,56 | 9,70 | fabric.snap / fabric.snap |
| werkzeug | 0,69 | 4,22 | 0,20 | fabric.snap / fabric.snap |
| traccar | 10,40 | 38,62 | 5,65 | fabric.snap / fabric.snap |

Células QK com todas as cargas ComputeFabric e PillIndex via mmap **7/36**. Primeira carga ComputeFabric via mmap **36/36**. Fallbacks ComputeFabric **29** e PillIndex **0**. Média de thread/start **1,17**. Cache ponderado do último turno da Pílula **88,51%** e da primeira amostra T1 **68,87%** em 35 células. Redescobertas com dois thread/start **6/6**. PILL_TOOL_FORBIDDEN **0**.


### Resultado geral

| Métrica | Codex puro | QK |
|---|---:|---:|
| Recibos completos | 36/36 | 36/36 |
| Aprovações com escopo válido, 1ª tentativa → final | 21/36 → 21/36 | 22/36 → 27/36 |
| OUT_OF_SCOPE final | 13 | 0 |
| OUT_OF_SCOPE em estágio intermediário preservado | — | 10 |
| Alterações de assinatura detectadas | 0 | 0 |
| Entrada total | 7.713.262 | 3.875.748 |
| Entrada em cache | 7.137.792 | 3.129.344 |
| Entrada sem cache | 575.470 | 746.404 |
| Cache sobre a entrada | 92,54% | 80,74% |
| Saída | 39.850 | 23.926 |
| **Tokens totais** | 7.753.112 | 3.899.674 |
| Custo equivalente | 2.519.318,00 | 1.624.444,00 |
| Preparo das células (s) | 210,85 | 321,97 |
| Inferência + orquestração (s) | 1.116,28 | 2.208,82 |
| Testes do host (s) | 432,25 | 460,18 |
| **Tempo somado das sessões (s)** | 1.798,46 | 3.046,60 |

*Preparo dos projetos (project_setup_s, uma vez por projeto, fora do tempo das sessões)* Werkzeug 4,22 s · ai-memory 110,56 s · Traccar 38,62 s.

Escopo intermediário conta propostas QK preservadas e confronta seus arquivos e corpo com o alvo congelado. O puro fornece o candidato final. Uma aprovação após redescoberta pode ter tido proposta intermediária fora do escopo.

Os SQLite originais foram conferidos com 3/3 hashes e ausência de sidecars.

Variações do QK frente ao puro · -49,70% em tokens totais, 29,70% em entrada sem cache, -35,52% em custo equivalente, 52,70% em preparo das células, 69,40% em tempo somado.

### Tokens por fase

| Fase | Codex puro | QK |
|---|---:|---:|
| Descoberta | 0 | 2.422.229 |
| Implementação | 7.753.112 | 1.477.445 |
| Reparo de edição | 0 | 355.380 |

Reparo de edição integra a implementação. Reparos de seleção integram a descoberta.

QK registrou **2 backtracks**, **6 redescobertas**, **5 resgates (83,33%)**, **5** com `exercised_production` e **6/6** conciliações exatas dos cinco contadores. Reparos de seleção N1 **0**, N2 **2**, outros níveis **0**.

| Célula | Gatilho / produção exercitada | Descoberta inicial + redescoberta + implementação | Recibo / resultado |
|---|---|---:|---|
| endpoint-port-range-open_symptom-r1-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 57.222 + 59.587 + 65.660 | 182.469 · OK · PASS |
| endpoint-port-range-open_symptom-r2-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 57.283 + 59.340 + 68.501 | 185.124 · OK · PASS |
| stream-descriptor-open_symptom-r2-qk | target_not_exercised · src/werkzeug/datastructures/file_storage.py:_guess_filename | 57.301 + 15.836 + 64.659 | 137.796 · OK · PASS |
| endpoint-port-range-open_symptom-r3-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 57.318 + 59.381 + 65.789 | 182.488 · OK · PASS |
| reclaim-invalid-size-open_symptom-r3-qk | target_unchanged · — | 63.192 + 63.174 + 100.159 | 226.525 · OK · FAIL |
| stream-descriptor-open_symptom-r3-qk | target_not_exercised · src/werkzeug/datastructures/file_storage.py:_guess_filename | 57.689 + 15.804 + 57.556 | 131.049 · OK · PASS |

### Aprovações por projeto e por tarefa

| Projeto | Puro | QK | Alvo exato QK |
|---|---:|---:|---:|
| Werkzeug | 12/12 | 12/12 | 12/12 |
| ai-memory | 3/12 | 8/12 | 8/12 |
| Traccar | 6/12 | 7/12 | 9/12 |

| Projeto / tarefa | Puro | QK | Alvo exato QK | Não aprovações por braço |
|---|---:|---:|---:|---|
| Werkzeug / endpoint-port-range | 3/3 | 3/3 | 3/3 | — |
| Werkzeug / immutable-values | 3/3 | 3/3 | 3/3 | — |
| Werkzeug / language-padding | 3/3 | 3/3 | 3/3 | — |
| Werkzeug / stream-descriptor | 3/3 | 3/3 | 3/3 | — |
| ai-memory / latency-saturating-total | 1/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 2 |
| ai-memory / marker-blank-delimiter | 1/3 | 1/3 | 1/3 | Puro · OUT_OF_SCOPE 2 · QK · Alvo Pílula 2 |
| ai-memory / reclaim-invalid-size | 1/3 | 1/3 | 1/3 | Puro · OUT_OF_SCOPE 2 · QK · Alvo Pílula 2 |
| ai-memory / truncate-small-budget | 0/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 3 |
| Traccar / bit-full-width | 1/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 2 |
| Traccar / date-surrounding-space | 0/3 | 1/3 | 3/3 | Puro · OUT_OF_SCOPE 1, Oráculo oculto 2 · QK · Oráculo oculto 2 |
| Traccar / hex-null | 2/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 1 |
| Traccar / minutes-overflow | 3/3 | 0/3 | 0/3 | QK · Alvo Pílula 3 |

### Diagnóstico por célula

| Célula | Causa principal | Evidência |
|---|---|---|
| latency-saturating-total-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| latency-saturating-total-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r1-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| marker-blank-delimiter-open_symptom-r2-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| reclaim-invalid-size-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| reclaim-invalid-size-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| reclaim-invalid-size-open_symptom-r1-qk | Alvo Pílula | HOST_TESTS_FAILED (WriterHandle::compact) · selecionado crates/ai-memory-store/src/writer.rs::WriterHandle::compact |
| reclaim-invalid-size-open_symptom-r3-qk | Alvo Pílula | HOST_TARGET_UNCHANGED (WriterHandle::journal_size_limit) · selecionado crates/ai-memory-store/src/writer.rs::WriterHandle::journal_size_limit |
| truncate-small-budget-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| truncate-small-budget-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| truncate-small-budget-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| bit-full-width-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| bit-full-width-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| date-surrounding-space-open_symptom-r1-pure | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| date-surrounding-space-open_symptom-r3-pure | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r1-qk | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r2-qk | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| hex-null-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| minutes-overflow-open_symptom-r1-qk | Alvo Pílula | HOST_TESTS_FAILED (DateBuilder.addMinute(int)) · selecionado src/main/java/org/traccar/helper/DateBuilder.java::DateBuilder.addMinute(int) |
| minutes-overflow-open_symptom-r2-qk | Alvo Pílula | HOST_TESTS_FAILED (DateBuilder.addMinute(int)) · selecionado src/main/java/org/traccar/helper/DateBuilder.java::DateBuilder.addMinute(int) |
| minutes-overflow-open_symptom-r3-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |

[Células](cells.json) · [Resumo](summary.json) · [Falhas](failure-diagnostics.json) · [Recibos](receipts.tar.gz)
