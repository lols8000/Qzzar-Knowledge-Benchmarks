# Evidências do benchmark QK v2 · Tier 2

Recorte com as três campanhas oficiais mais recentes (v1.2.1, v1.3.1, v1.3.2) e dois canários de transição (v1.3 e v1.3.1). Todas usam gpt-6-luna com esforço low. Os manifestos de campanha especificam as células, repetições, braços, revisão do motor, runner, projetos e hashes de snapshots. Os identificadores e revisões upstream estão em `protocolo/repositorios.json`.

## Arquivos por campanha

- `cells.json`, `summary.json`, `campaign-manifest.json`, `failure-diagnostics.json` e `REPORT.md` são cópias byte a byte. Também foram incluídos os manifestos Fabric, gates e telemetria quando presentes.
- `report-verification.json` foi gerado na preparação do pacote. Registra escopo, checagens, hashes dos originais, contagens e agregados. A verificação não reroda inferência, testes ou oráculos.
- `recibos-revisados.jsonl` deriva dos recibos arquivados célula a célula. Contém estados, contadores, tentativas, turnos de descoberta, telemetria RPC disponível e SHA-256 do recibo bruto e da trilha. A seleção de campos exclui prompts completos, candidatos, texto de eventos e identificadores de threads ou chamadas. Os arquivos brutos permanecem nos diretórios locais de campanha.
- `SHA256SUMS` verifica o conteúdo distribuído. `verificar_relatorios.py` recomputa os agregados sem depender do QK ou de API.

Após extrair, execute na raiz do pacote:

```sh
sha256sum -c SHA256SUMS
python3 verificar_relatorios.py .
```

## Protocolo e avaliadores

`protocolo/v2/` contém os 12 casos congelados, os enunciados Tier 2, os controles, os manifestos e os fontes usados pela suíte. O avaliador externo é `runner.grade`, que valida a lista de arquivos alterados, a fronteira do corpo e a assinatura com `bench.scope_valid` e chama `bench.native_test` para as asserções públicas e ocultas. A avaliação Python usa `expansion_support.python_oracle` e a avaliação Java/Rust compila o candidato com o teste. Consulte o README original do protocolo para os pré-requisitos de execução. O pacote inclui o código dos avaliadores e o verificador de relatórios, mas não instala o ambiente de execução. A revisão de cada clone upstream e as licenças estão no pacote. A licença dos arquivos do harness deve ser confirmada com seu titular antes de publicação externa.

Para a reprodução do avaliador, use os checkouts congelados e o layout de toolchains descrito no README original. Em um ambiente configurado, chame `runner.grade(case, baseline_bytes, candidate_bytes, changed_paths)`, com `changed_paths` obtido do diff total da célula. O caminho e o símbolo autorizados vêm do caso congelado.

Os casos incluem os oráculos antes ocultos. Ao publicar esses arquivos, registre que os 12 casos passam a ser públicos e deixe de tratá-los como cegos em avaliações futuras. Os bancos SQLite e exports de memória não acompanham o pacote. Seus hashes e caminhos históricos constam dos manifestos. O suite.lock preserva o hash do runner original. O hash do runner efetivamente utilizado em cada campanha está no manifesto de campanha. O pacote traz o runner com propagação Fabric e o backup anterior, sem substituir o pin histórico.

## Interpretação

As campanhas oficiais têm 12 tarefas × 3 repetições × 2 braços cada. Os canários têm 4 tarefas × 1 repetição × 2 braços. Use as campanhas oficiais para a comparação de placar. O único recibo incompleto pertence à v1.2.1, em `language-padding-open_symptom-r1-qk`. A comparação de tokens daquela campanha usa 35 pares completos. Custo equivalente é uma unidade ponderada do protocolo. Tempos de sessão são somas por célula.

`protocolo/congelamento-verificacao.json` registra as conferências dos arquivos SQLite e Fabric ainda disponíveis no workspace, por campanha. O lock histórico da base v1 também foi verificado e incluído. O novo `protocolo/v2/avaliar_candidato.py` oferece uma entrada de linha de comando para o avaliador congelado. Use `python3 avaliar_candidato.py TASK ARQUIVO_CANDIDATO --changed CAMINHO` no checkout configurado do harness. Repita `--changed` para cada caminho do diff. Esse comando avalia o candidato fornecido e não inicia agentes.
