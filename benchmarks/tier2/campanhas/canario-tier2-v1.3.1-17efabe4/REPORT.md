# Canário v2 · Tier 2 · v1.3.1 @ 17efabe4

**8/8 células concluídas · 8/8 recibos completos.** Codex puro 2/4 e QK 3/4. Quatro tarefas, uma repetição, gpt-6-luna com esforço low.

Gate offline com **35/35 testes Rust** e **129 testes Python no Linux**, sem falhas nem skips. Protocolo nativo `qk_fabric_snap_v1`. Referências congeladas verificadas, Python **7/7**, lock **19/19**, SQLite **3/3**, Fast Path **12/12** e alcançabilidade até N3 **12/12**. Fast Path com 995 B, thread unificada com 1.409 B e `inputSchema` de 1.319 B. Zero `PILL_TOOL_FORBIDDEN` em `src/`. ai-memory externo indisponível.

### Cold start offline

| Projeto | SQLite (ms) | fabric.snap (ms) | Speedup | Hash e pacotes idênticos |
|---|---:|---:|---:|---|
| Werkzeug | 813,41 | 78,83 | 10,32× | Sim, 12/12 pacotes |
| ai-memory | 16.498,80 | 1.610,47 | 10,24× | Sim, 12/12 pacotes |
| Traccar | 11.440,08 | 709,55 | 16,12× | Sim, 12/12 pacotes |

Medição em processos novos, com cópias em /tmp. O tempo abrange KnowledgeService, _retriever e PillIndex. A geração do sidecar fica fora do tempo. Cada banco foi verificado novamente depois da medição.

O runner copia somente knowledge.db com shutil.copy2. A telemetria confirmou que as quatro células QK iniciaram no SQLite sem sidecar. Todas as cargas do ComputeFabric registradas ao vivo usaram SQLite. Nenhum banco original recebeu .fabric.snap.

### Resultado geral

| Métrica | Codex puro | QK |
|---|---:|---:|
| Aprovações com escopo válido | 2/4 | 3/4 |
| OUT_OF_SCOPE final | 2 | 0 |
| QK com tentativa em alvo divergente | — | 2 |
| Alterações de assinatura | 0 | 0 |
| Entrada total | 734.834 | 423.285 |
| Entrada em cache | 672.640 | 332.288 |
| Entrada sem cache | 62.194 | 90.997 |
| Cache sobre a entrada | 91,54% | 78,50% |
| Saída | 3.595 | 2.690 |
| **Tokens totais** | 738.429 | 425.975 |
| Custo equivalente | 244.734,00 | 184.829,00 |
| Preparo das células (s) | 12,14 | 51,31 |
| Inferência + orquestração (s) | 104,82 | 193,82 |
| Testes do host (s) | 22,86 | 43,55 |
| **Tempo somado das sessões (s)** | 142,00 | 292,00 |

*Preparo dos projetos (project_setup_s, uma vez por projeto, fora do tempo das sessões)* Werkzeug 3,52 s · ai-memory 88,23 s · Traccar 28,23 s.

### Tokens por fase

| Fase | Codex puro | QK |
|---|---:|---:|
| Descoberta | 0 | 227.589 |
| Implementação | 738.429 | 198.386 |
| Reparo¹ | 0 | 78.103 |

¹ O reparo integra os tokens da implementação. O tempo somado inclui a avaliação externa.

| Métrica | QK vs. Codex puro |
|---|---:|
| Entrada sem cache | +46,31% |
| Tokens totais | -42,31% |
| Custo equivalente | -24,48% |
| Preparo das células | +322,79% |
| Cache sobre a entrada | -13,03 pp |

### Telemetria v1.3.1

| Tarefa QK | thread/start | Último turno da Pílula | T1, primeira amostra | T1, turno completo | qk_pill_select chamadas / gravadas | JSON fallback | D / S / F |
|---|---:|---:|---:|---:|---:|---:|---:|
| language-padding | 1 | 86,65% (17.152/19.795) | 64,11% (9.856/15.374) | 81,24% (25.088/30.882) | 2 / 2 | 0 | 0 / 0 / 0 |
| endpoint-port-range | 2 | 91,05% (20.352/22.352) | 65,61% (11.136/16.972) | 81,59% (27.904/34.199) | 6 / 6 | 0 | 0 / 0 / 0 |
| truncate-small-budget | 1 | 48,68% (8.320/17.091) | 67,83% (8.448/12.455) | 82,49% (20.736/25.138) | 1 / 1 | 0 | 0 / 0 / 0 |
| bit-full-width | 1 | 94,48% (20.864/22.082) | 75,63% (11.008/14.555) | 86,69% (25.344/29.235) | 3 / 3 | 0 | 0 / 0 / 0 |

D = `PILL_DISCOVERY_PHASE_ONLY`, S = `PILL_SELECT_PHASE`, F = `PILL_TOOL_FORBIDDEN`. O cache é entrada em cache ÷ entrada do turno. A primeira amostra da T1 é a primeira atualização de uso do CLI. O observador RPC registra metadados de threads, turnos e ferramentas fora do checkout.

- **language-padding** · IDs `01a22902-ec87-7e90-934b-4ccb57a2fd1a` · topologia esperada confirmada. Fabric sqlite → sqlite.
- **endpoint-port-range** · IDs `01a22903-5180-72b1-aa06-813d812dcd5e, 01a22903-ada1-7831-b3db-d31afb51eabd` · topologia esperada confirmada. Fabric sqlite → sqlite.
  Descoberta inicial 57.283 + redescoberta 57.859 + implementação 67.182 = 182.324 tokens. Cinco contadores conciliados. Cache no último turno da redescoberta 92,49% (20.480/22.143) e na implementação seguinte 83,00% (27.008/32.539).
- **truncate-small-budget** · IDs `01a22904-bd11-7c53-963a-4d62871f71ec` · topologia esperada confirmada. Fabric sqlite → sqlite.
- **bit-full-width** · IDs `01a22905-0b2d-7141-89ea-f0bd9d81a922` · topologia esperada confirmada. Fabric sqlite.

### Aprovações por tarefa

| Tarefa | Puro | QK | Alvo final QK | Causa de não aprovação |
|---|---:|---:|---|---|
| language-padding | PASS | PASS | `src/werkzeug/datastructures/accept.py::_normalize_lang` | — |
| endpoint-port-range | FAIL | PASS | `src/werkzeug/wsgi.py::_get_server` | Puro · OUT_OF_SCOPE. A trilha registra também edição em `src/werkzeug/sansio/utils.py`. O teste público passou. |
| truncate-small-budget | FAIL | PASS | `crates/ai-memory-core/src/sanitize.rs::truncate_utf8_bytes` | Puro · OUT_OF_SCOPE. A trilha registra edição em `qk-host-controls/tests.rs`. O teste público passou. |
| bit-full-width | PASS | FAIL | `src/main/java/org/traccar/helper/BitUtil.java::BitUtil.from(int,int)` | QK · editou `BitUtil.from(int,int)` em vez de `BitUtil.between(int,int,int)`. O teste público falhou em `Probe.java:3`. |

Primeira tentativa → final · Codex puro 2/4 → 2/4. QK 2/4 → 3/4.
A célula QK `endpoint-port-range` consumiu 182.324 tokens neste canário e 271.196 no canário de `c3906eac` (-32,77% de variação).
Todos os recibos QK confirmaram a topologia esperada.

**NO-GO para a bateria de 72 células como medição do mmap pré-gerado.** A primeira abertura nas células QK precisa receber o sidecar pré-gerado para a bateria medir seu benefício.

[Células](cells.json) · [Resumo](summary.json) · [Diagnóstico](failure-diagnostics.json) · [Recibos e observação RPC](receipts.tar.gz)
