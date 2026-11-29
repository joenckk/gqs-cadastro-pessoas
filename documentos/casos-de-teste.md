# Documentacao dos casos de teste

## Ambiente de execucao

- Sistema operacional: Windows
- Python: 3.14.7
- PyTest: 9.2.0
- MySQL: 8.4.13
- Versionamento de referencia: 9881d5c
- Testes automatizados: 45 aprovados
- Tempo de execucao: 0,20 segundo

## Casos de teste

| ID | Caso | Entrada ou procedimento | Resultado esperado | Resultado obtido | Status |
| --- | --- | --- | --- | --- | --- |
| CT01 | Cadastro | Pessoa com dados validos | Cadastro realizado | Conforme esperado | Aprovado |
| CT02 | Busca | Nome existente | Pessoa localizada | Conforme esperado | Aprovado |
| CT03 | Busca inexistente | Nome nao cadastrado | Nenhuma pessoa encontrada | Conforme esperado | Aprovado |
| CT04 | Alteracao | Novos dados validos | Dados atualizados | Conforme esperado | Aprovado |
| CT05 | Listagem | Pessoas cadastradas | Exibicao dos registros | Conforme esperado | Aprovado |
| CT06 | Idade invalida | Idade negativa | ValueError | Conforme esperado | Aprovado |
| CT07 | Nome invalido | Nome vazio | ValueError | Conforme esperado | Aprovado |
| CT08 | Email invalido | Email vazio | ValueError | Conforme esperado | Aprovado |
| CT09 | Alteracao isolada | Idade de 20 para 21 | Idade igual a 21 | Idade igual a 21 | Aprovado |
| CT10 | Analise etaria | Idades de 0 a 60, nos limites testados | Classificacao correta | Conforme esperado | Aprovado |
| CT11 | Analise de email | Gmail, Outlook, outro e invalido | Identificacao correta | Conforme esperado | Aprovado |
| CT12 | Commit MySQL | Operacao simulada com sucesso | Commit executado | Conforme esperado | Aprovado |
| CT13 | Rollback MySQL | Erro SQL simulado | Rollback executado | Conforme esperado | Aprovado |
| CT14 | Persistencia | Fechar e reabrir aplicacao | Registros preservados | Registros preservados | Aprovado |
| CT15 | Replicacao | Alteracao no banco principal | Dados atualizados na replica | Dados identicos | Aprovado |
| CT16 | Recriacao | Recriar container principal | Volume e dados preservados | Dados preservados | Aprovado |
| CT17 | Reconexao | Recriar servidor principal | Replica reconectada | Reconexao automatica | Aprovado |
| CT18 | Controle de qualidade | Aviso W0212 do Pylint | Commit bloqueado | Commit bloqueado | Aprovado |

## Pre-condicoes

- Ambiente virtual configurado.
- Dependencias instaladas.
- Docker em funcionamento para testes manuais MySQL.
- Banco principal e replica configurados.
- Variaveis de ambiente definidas.

## Evidencias e reproducao

    python -m pytest -v
    python -m pylint src tests
    python -m pre_commit run --all-files
    python -m radon cc src -a -s
    python -m radon mi src -s

## Resultados

Os 45 testes automatizados foram aprovados.
O Pylint apresentou nota 10.00/10.
Os dois hooks do pre-commit foram aprovados.

Os testes de commit e rollback utilizam objetos simulados.
Os testes de persistencia e replicacao foram realizados
manualmente com os bancos MySQL em containers Docker.

A replica apresentou uma desconexao temporaria durante
a recriacao do servidor principal e posteriormente
restabeleceu a conexao automaticamente, sem erros
e com atraso de zero segundos.
