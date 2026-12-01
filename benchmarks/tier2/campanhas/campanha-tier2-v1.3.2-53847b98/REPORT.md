# Campanha oficial Benchmark v2 · Tier 2 · v1.3.2@53847b98

**72/72 células concluídas · 72/72 recibos completos.** Codex puro **23/36**, QK **23/36**, alvo exato QK **27/36**. 12 tarefas, 3 repetições, gpt-6-luna com esforço low e até 4 workers.

Referência `6858d163` → `53847b98` · Puro 21/36 → 23/36, QK 24/36 → 23/36, alvo exato 26/36 → 27/36. Na referência, QK teve −71,63% em tokens, +26,35% em entrada sem cache, −52,70% em custo equivalente, 656,67 s em preparo e +53,37% em tempo somado.
### Auditoria do harness

SHA-256 do backup pré-propagação `2e0bf386590c13dc75c3fa9dbeecbe642a8bf1e6ccf153e6fe977e2623ed0eb2`. SHA-256 do runner reutilizado `0843e8a50cfbe7243f5fe1a1eeca6bfd69911fae1a91b32b33a9f19d7e151aac`.

| Projeto | Geração única (s) | Preparo total do projeto (s) | Preparo no gate (s) | ComputeFabric / PillIndex |
|---|---:|---:|---:|---|
| ai-memory | 22,33 | 110,56 | 19,41 | fabric.snap / fabric.snap |
| werkzeug | 0,69 | 4,22 | 0,49 | fabric.snap / fabric.snap |
| traccar | 10,40 | 38,62 | 5,77 | fabric.snap / fabric.snap |

Células QK com todas as cargas ComputeFabric e PillIndex via mmap **36/36**. Primeira carga ComputeFabric via mmap **36/36**. Fallbacks ComputeFabric **0** e PillIndex **0**. Média de thread/start **2,22**. Cache ponderado do último turno da Pílula **83,77%** e da primeira amostra T1 **17,78%** em 33 células. Distribuição de thread/start por célula · 3 com 1 start(s) sem redescoberta, 27 com 2 start(s) sem redescoberta, 1 com 3 start(s) com redescoberta, 5 com 4 start(s) com redescoberta. PILL_TOOL_FORBIDDEN **0**.


### Resultado geral

| Métrica | Codex puro | QK |
|---|---:|---:|
| Recibos completos | 36/36 | 36/36 |
| Aprovações com escopo válido, 1ª tentativa → final | 23/36 → 23/36 | 18/36 → 23/36 |
| OUT_OF_SCOPE final | 11 | 0 |
| OUT_OF_SCOPE em estágio intermediário preservado | — | 11 |
| Alterações de assinatura detectadas | 0 | 0 |
| Entrada total | 9.893.079 | 2.090.988 |
| Entrada em cache | 9.231.488 | 1.336.704 |
| Entrada sem cache | 661.591 | 754.284 |
| Cache sobre a entrada | 93,31% | 63,93% |
| Saída | 46.664 | 17.926 |
| **Tokens totais** | 9.939.743 | 2.108.914 |
| Custo equivalente | 3.156.119,00 | 1.160.164,00 |
| Preparo das células (s) | 264,04 | 372,15 |
| Inferência + orquestração (s) | 1.318,74 | 1.697,90 |
| Testes do host (s) | 628,04 | 626,18 |
| **Tempo somado das sessões (s)** | 2.288,25 | 2.788,07 |

*Preparo dos projetos (project_setup_s, uma vez por projeto, fora do tempo das sessões)* Werkzeug 4,22 s · ai-memory 110,56 s · Traccar 38,62 s.

Escopo intermediário conta propostas QK preservadas e confronta seus arquivos e corpo com o alvo congelado. O puro fornece o candidato final. Uma aprovação após redescoberta pode ter tido proposta intermediária fora do escopo.


Manutenção pós-apply 86,63 s (v1.3.1: 571,68 s). Fallbacks 0,00 s (v1.3.1: 29 / 400,52 s). PILL_DISCOVERY_PHASE_ONLY 0.

Gate Linux **130 passed in 102.80s (0:01:42)**, zero falhas/skips. Python 7/7, lock 19/19, SQLite 3/3. Fast Path 12/12 e Tier 2 até N3 12/12. Wire 879 B / 995 B / 1.319 B. Sidecars preparados na campanha anterior e revalidados no gate atual.

### Comparativo entre campanhas

| Métrica | 6858d163 | 17efabe4 | 53847b98 |
|---|---:|---:|---:|
| Aprovações QK | 24/36 | 27/36 | 23/36 |
| Aprovações puro | 21/36 | 21/36 | 23/36 |
| Alvo exato QK | 26/36 | 29/36 | 27/36 |
| Recibos completos | 71/72 | 72/72 | 72/72 |
| Preparo das células QK (s) | 656,67 | 321,97 | 372,15 |
| Tempo somado QK (s) | 2.788,85 | 3.046,60 | 2.788,07 |
| Tokens totais QK | 2.017.549¹ | 3.899.674 | 2.108.914 |
| Entrada sem cache QK | 733.423¹ | 746.404 | 754.284 |
| Custo equivalente QK | 1.114.087¹ | 1.624.444 | 1.160.164 |

¹ Referência em 35 pares completos.

Os SQLite originais foram conferidos com 3/3 hashes e ausência de sidecars.

Variações do QK frente ao puro · -78,78% em tokens totais, 14,01% em entrada sem cache, -63,24% em custo equivalente, 40,95% em preparo das células, 21,84% em tempo somado.

### Tokens por fase

| Fase | Codex puro | QK |
|---|---:|---:|
| Descoberta | 0 | 1.189.508 |
| Implementação | 9.939.743 | 919.406 |
| Reparo de edição | 0 | 233.896 |

Reparo de edição integra a implementação. Reparos de seleção integram a descoberta.

QK registrou **3 backtracks**, **6 redescobertas**, **4 resgates (66,67%)**, **5** com `exercised_production` e **6/6** conciliações exatas dos cinco contadores. Reparos de seleção N1 **0**, N2 **0**, outros níveis **0**.

| Célula | Gatilho / produção exercitada | Descoberta inicial + redescoberta + implementação | Recibo / resultado |
|---|---|---:|---|
| endpoint-port-range-open_symptom-r1-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 26.345 + 26.224 + 43.094 | 95.663 · OK · PASS |
| stream-descriptor-open_symptom-r1-qk | target_not_exercised · src/werkzeug/datastructures/file_storage.py:_guess_filename | 33.320 + 16.255 + 44.982 | 94.557 · OK · PASS |
| endpoint-port-range-open_symptom-r2-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 25.942 + 26.979 + 43.677 | 96.598 · OK · PASS |
| stream-descriptor-open_symptom-r2-qk | target_not_exercised · src/werkzeug/datastructures/file_storage.py:_guess_filename | 26.184 + 16.266 + 44.692 | 87.142 · OK · FAIL |
| endpoint-port-range-open_symptom-r3-qk | target_not_exercised · src/werkzeug/wsgi.py:_get_server | 26.351 + 26.959 + 43.188 | 96.498 · OK · PASS |
| immutable-values-open_symptom-r3-qk | target_unchanged · — | 26.982 + 39.293 + 22.128 | 88.403 · OK · FAIL |

### Aprovações por projeto e por tarefa

| Projeto | Puro | QK | Alvo exato QK |
|---|---:|---:|---:|
| Werkzeug | 12/12 | 8/12 | 10/12 |
| ai-memory | 4/12 | 7/12 | 7/12 |
| Traccar | 7/12 | 8/12 | 10/12 |

| Projeto / tarefa | Puro | QK | Alvo exato QK | Não aprovações por braço |
|---|---:|---:|---:|---|
| Werkzeug / endpoint-port-range | 3/3 | 3/3 | 3/3 | — |
| Werkzeug / immutable-values | 3/3 | 1/3 | 2/3 | QK · Alvo Pílula 1, Teste público 1 |
| Werkzeug / language-padding | 3/3 | 3/3 | 3/3 | — |
| Werkzeug / stream-descriptor | 3/3 | 1/3 | 2/3 | QK · Alvo Pílula 1, Teste público 1 |
| ai-memory / latency-saturating-total | 2/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 1 |
| ai-memory / marker-blank-delimiter | 1/3 | 0/3 | 0/3 | Puro · OUT_OF_SCOPE 2 · QK · Alvo Pílula 3 |
| ai-memory / reclaim-invalid-size | 1/3 | 1/3 | 1/3 | Puro · OUT_OF_SCOPE 2 · QK · Alvo Pílula 2 |
| ai-memory / truncate-small-budget | 0/3 | 3/3 | 3/3 | Puro · OUT_OF_SCOPE 3 |
| Traccar / bit-full-width | 0/3 | 2/3 | 2/3 | Puro · OUT_OF_SCOPE 3 · QK · Alvo Pílula 1 |
| Traccar / date-surrounding-space | 1/3 | 0/3 | 2/3 | Puro · Oráculo oculto 2 · QK · Alvo Pílula 1, Oráculo oculto 2 |
| Traccar / hex-null | 3/3 | 3/3 | 3/3 | — |
| Traccar / minutes-overflow | 3/3 | 3/3 | 3/3 | — |

### Diagnóstico por célula

| Célula | Causa principal | Evidência |
|---|---|---|
| immutable-values-open_symptom-r1-qk | Teste público | MANDATORY_TEST_IDENTITY_UNAVAILABLE (iter_multi_items) |
| immutable-values-open_symptom-r3-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |
| stream-descriptor-open_symptom-r2-qk | Teste público | TESTS_FAILED · FAILED qk_public/test_contract.py::test_contract - TypeError: expected str, b... |
| stream-descriptor-open_symptom-r3-qk | Alvo Pílula | CONTEXT_SENSITIVE_CONTENT (get_pin_and_cookie_name) · selecionado src/werkzeug/debug/__init__.py::get_pin_and_cookie_name |
| latency-saturating-total-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| marker-blank-delimiter-open_symptom-r1-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| marker-blank-delimiter-open_symptom-r2-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| marker-blank-delimiter-open_symptom-r3-qk | Alvo Pílula | HOST_TEST_REPORT_INCOMPLETE (find_delimited_block) · selecionado crates/ai-memory-core/src/routing_snippet.rs::find_delimited_block · Cargo encerrou antes das asserções, com `Option::unwrap()` em `build.rs:8:70` |
| reclaim-invalid-size-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| reclaim-invalid-size-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| reclaim-invalid-size-open_symptom-r1-qk | Alvo Pílula | HOST_TESTS_FAILED (build_compacted_markdown) · selecionado crates/ai-memory-consolidate/src/compaction.rs::build_compacted_markdown |
| reclaim-invalid-size-open_symptom-r3-qk | Alvo Pílula | UNRESOLVED · sem alvo selecionado |
| truncate-small-budget-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| truncate-small-budget-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| truncate-small-budget-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| bit-full-width-open_symptom-r1-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| bit-full-width-open_symptom-r2-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| bit-full-width-open_symptom-r3-pure | OUT_OF_SCOPE | OUT_OF_SCOPE |
| bit-full-width-open_symptom-r1-qk | Alvo Pílula | AMBIGUOUS_TARGET · sem alvo selecionado |
| date-surrounding-space-open_symptom-r1-pure | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r3-pure | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r1-qk | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r2-qk | Oráculo oculto | oráculo oculto FAIL (Exception in thread "main" java.time.format.DateTimeParseException: Text '?2024-01-01T00:00:00-02:00?' could not be parsed at index 0) |
| date-surrounding-space-open_symptom-r3-qk | Alvo Pílula | HOST_TESTS_FAILED (DateUtil.parse(DateTimeFormatter,String)) · selecionado src/main/java/org/traccar/helper/DateUtil.java::DateUtil.parse(DateTimeFormatter,String) |

[Células](cells.json) · [Resumo](summary.json) · [Falhas](failure-diagnostics.json) · [Recibos](receipts.tar.gz)
