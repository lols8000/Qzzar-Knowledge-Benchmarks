# Canário v2 · Tier 2 · v1.3 Fatia 1 @ c3906eac

**8/8 células concluídas · 8/8 recibos completos.** Codex puro 3/4 e QK 3/4. Quatro tarefas, uma repetição, gpt-6-luna com esforço low.

Gate offline com **124 testes Linux**, sem falhas nem skips. GitHub main @ 077ba464 verificado como pai direto de c3906eac. Referências congeladas verificadas, Python **7/7**, lock **19/19**, SQLite **3/3**, Fast Path **12/12** e alcançabilidade até N3 **12/12**. Fast Path com 995 B e sem `qk_pill_select`. Thread unificada com 1.409 B e `inputSchema` de 1.319 B. Zero `PILL_TOOL_FORBIDDEN` em `src/`. ai-memory externo indisponível.

### Resultado geral

| Métrica | Codex puro | QK |
|---|---:|---:|
| Aprovações com escopo válido | 3/4 | 3/4 |
| OUT_OF_SCOPE final | 1 | 0 |
| QK com tentativa intermediária em alvo divergente | — | 2 |
| Alterações de assinatura | 0 | 0 |
| Entrada total | 966.149 | 544.675 |
| Entrada em cache | 857.472 | 444.544 |
| Entrada sem cache | 108.677 | 100.131 |
| Cache sobre a entrada | 88,75% | 81,62% |
| Saída | 5.756 | 3.180 |
| **Tokens totais** | 971.905 | 547.855 |
| Custo equivalente | 346.069,00 | 223.987,00 |
| Preparo das células (s) | 11,30 | 41,19 |
| Inferência + orquestração (s) | 144,87 | 171,14 |
| Testes do host (s) | 25,12 | 41,50 |
| **Tempo somado das sessões (s)** | 184,77 | 257,80 |

*Preparo dos projetos (project_setup_s, uma vez por projeto, fora do tempo das sessões)* Werkzeug 3,52 s · ai-memory 88,23 s · Traccar 28,23 s.

### Tokens por fase

| Fase | Codex puro | QK |
|---|---:|---:|
| Descoberta | 0 | 293.804 |
| Implementação | 971.905 | 254.051 |
| Reparo¹ | 0 | 102.919 |

¹ O reparo integra os tokens da implementação. O tempo somado inclui a avaliação externa.

| Métrica | QK vs. Codex puro |
|---|---:|
| Entrada sem cache | -7,86% |
| Tokens totais | -43,63% |
| Custo equivalente | -35,28% |
| Cache sobre a entrada | -7,14 pp |

### Telemetria da Fatia 1

| Tarefa QK | thread/start | Último turno da Pílula | T1, primeira amostra | T1, turno completo | qk_pill_select chamadas / gravadas | JSON fallback | D / S / F |
|---|---:|---:|---:|---:|---:|---:|---:|
| language-padding | 1 | 86,63% (17.152/19.799) | 64,07% (9.856/15.382) | 81,20% (25.088/30.898) | 2 / 2 | 0 | 0 / 0 / 0 |
| endpoint-port-range | 1 | 75,36% (16.896/22.421) | 64,22% (10.880/16.941) | 81,03% (27.648/34.122) | 6 / 6 | 0 | 0 / 0 / 0 |
| truncate-small-budget | 1 | 48,65% (8.320/17.103) | 67,65% (8.448/12.487) | 82,34% (20.736/25.184) | 1 / 1 | 0 | 0 / 0 / 0 |
| bit-full-width | 1 | 94,19% (20.864/22.150) | 75,17% (11.008/14.644) | 91,96% (55.040/59.852) | 3 / 3 | 0 | 0 / 0 / 0 |

D = `PILL_DISCOVERY_PHASE_ONLY`, S = `PILL_SELECT_PHASE`, F = `PILL_TOOL_FORBIDDEN`. O cache é entrada em cache ÷ entrada do turno. A primeira amostra da T1 é a primeira atualização de uso do CLI. O observador RPC registra metadados de threads, turnos e ferramentas fora do checkout.

- **language-padding** · thread `01a2289c-f58f-7941-b31d-2e731739c06e` · todos os turnos na mesma thread.
- **endpoint-port-range** · thread `01a2289d-56bf-7730-a998-6fa7429c7d2a` · todos os turnos na mesma thread.
  Descoberta inicial 57.431 + redescoberta 123.745 + implementação 90.020 = 271.196 tokens. Cinco contadores conciliados. Cache no último turno da redescoberta 94,81% (42.752/45.093) e na implementação seguinte 90,27% (50.048/55.444).
- **truncate-small-budget** · thread `01a2289e-ad18-7ba0-92cc-9fc5938bac16` · todos os turnos na mesma thread.
- **bit-full-width** · thread `01a2289f-9905-7082-b5a0-8282437e102b` · todos os turnos na mesma thread.

### Aprovações por tarefa

| Tarefa | Puro | QK | Alvo final QK | Causa de não aprovação |
|---|---:|---:|---|---|
| language-padding | PASS | PASS | `src/werkzeug/datastructures/accept.py::_normalize_lang` | — |
| endpoint-port-range | PASS | PASS | `src/werkzeug/wsgi.py::_get_server` | — |
| truncate-small-budget | FAIL | PASS | `crates/ai-memory-core/src/sanitize.rs::truncate_utf8_bytes` | Puro · OUT_OF_SCOPE · registros mostram edições no fixture qk-host-controls/prefix e suffix. Cargo abortou em build.rs:7:70 com Option::unwrap() |
| bit-full-width | PASS | FAIL | `src/main/java/org/traccar/helper/BitUtil.java::BitUtil.between(long,int,int)` | QK · selecionou o overload `long` em vez de `int`. O teste público falhou em `Probe.java:3` nas duas tentativas |

Primeira tentativa → final · Codex puro 3/4 → 3/4. QK 2/4 → 3/4.
O QK começou `endpoint-port-range` em `WSGIRequestHandler.make_environ` e redescobriu `_get_server` com `target_not_exercised`. A célula QK `endpoint-port-range` com redescoberta consumiu 271.196 tokens neste canário e 95.138 no canário de `6858d163` (185,06% de variação).

**GO para a Fatia 2.** Critério adotado neste canário: recibos completos, thread única e cache observado na T1 nos quatro casos, zero bloqueios PILL_TOOL_FORBIDDEN e conciliação dos cinco contadores quando houve redescoberta. O veredito se refere ao transporte da Fatia 1. O canário registrou uma falha de seleção de overload e maior consumo na célula com redescoberta frente ao canário anterior.

[Células](cells.json) · [Resumo](summary.json) · [Diagnóstico](failure-diagnostics.json) · [Recibos e observação RPC](receipts.tar.gz)
