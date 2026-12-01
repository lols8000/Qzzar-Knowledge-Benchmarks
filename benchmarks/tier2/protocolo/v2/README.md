# Benchmark v2 do QK

A suíte pareada tem 12 tarefas, quatro por projeto. Cada tarefa tem um pedido cirúrgico e um pedido aberto, com os mesmos testes públicos, oráculos privados e limites de edição. A grade com três repetições por braço e por tier tem 144 células.

| Projeto | Linguagem | Origem local |
|---|---|---|
| ai-memory | Rust | `projects/ai-memory` |
| Traccar | Java | `projects/traccar` |
| Werkzeug | Python | `repos/werkzeug` |

O manifesto vincula as revisões, os casos, os enunciados abertos, os snapshots e os arquivos do runner. O manifesto anterior está em `expansion/prior.lock.json`. Os recibos de campanhas anteriores permanecem nos respectivos diretórios.

## Pré-verificação e avaliação

Execute `runner.py` sem argumentos para conferir os manifestos e o namespace offline. O runtime local precisa dos bindings do QK em `v1.2-pill`, das gramáticas Tree-sitter e de pytest 8 com MarkupSafe no ambiente `toolchains/python8`. Os testes Java usam o JDK local e a distribuição Gradle 8.14.3 validada por SHA-256.

O worker recebe uma cópia isolada do repositório, o pedido e o teste público. O braço puro recebe o comando a executar antes de encerrar. O host roda o teste público nos dois braços e avalia o candidato contra o oráculo privado com a mesma fronteira de corpo e assinatura. O agente não vê o diretório de casos. O bootstrap do ATM roda em namespace separado com a revisão upstream e o catálogo do QK.

Os resultados registram comandos concluídos do agente, custo equivalente e tempos de inferência com orquestração, testes do host e avaliação externa. O custo usa pesos 1 para entrada sem cache, 0,25 para leitura em cache e 4 para saída. Tokens e custo ficam ausentes quando o recibo não permite cálculo completo.

`runner.py --run CAMINHO_NOVO` inicia a campanha. Sem esse argumento há apenas pré-verificação.
