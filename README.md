# Cadastro de Pessoas

## Sobre o projeto

Sistema desenvolvido para a disciplina de Gestao da Qualidade de Software (GQS), aplicando conceitos de refatoracao, qualidade de codigo, testes automatizados, orientacao a objetos, controle de versao e persistencia de dados.

## Codigo-base

Repositorio original do professor:
https://github.com/julianolamb/gqs-cadastro-pessoas

Commit inicial utilizado: 240d9b1.

O projeto foi reconstruido incrementalmente a partir do codigo-base fornecido pelo professor.

## Funcionalidades

1. Cadastrar pessoa.
2. Consultar pessoa.
3. Alterar pessoa.
4. Listar pessoas.
5. Avaliar cadastro.
6. Sair.

A avaliacao identifica a faixa etaria, o provedor de e-mail e a situacao do contato.

## Tecnologias

- Python
- Git e GitHub
- Pylint
- RADON
- PyTest
- Pre-commit
- Orientacao a objetos
- Padrao DAO
- MySQL
- Docker Compose

## Estrutura do projeto

- src/: codigo-fonte da aplicacao.
- tests/: testes automatizados.
- infra/: configuracao do MySQL e Docker Compose.
- requirements.txt: dependencias.
- .pylintrc: padroes de qualidade.
- .pre-commit-config.yaml: verificacoes automatizadas.
- CONTRIBUTING.md: orientacoes de contribuicao.

## Configuracao do ambiente

Requisitos: Python 3.14, Git e Docker Desktop.

```powershell
python -m venv .venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m pre_commit install
```

## Configuracao do MySQL

```powershell
if (-not (Test-Path infra/.env)) { Copy-Item infra/.env.example infra/.env }
notepad infra/.env
```

Defina uma senha privada para MYSQL_ROOT_PASSWORD.

```powershell
docker compose --env-file infra/.env -f infra/compose.yaml up -d
docker compose --env-file infra/.env -f infra/compose.yaml ps
```

O servidor principal utiliza a porta 3309 e a replica utiliza a porta 3310.

Os dados sao armazenados em volumes persistentes.

## Replicacao MySQL

Acesse o servidor principal:

```powershell
docker exec -it cadastro-final-principal-1 mysql -uroot -p
```

Informe a senha do MySQL.

Execute:

```sql
CREATE USER 'repl'@'%' IDENTIFIED BY 'SENHA_REPLICACAO';
GRANT REPLICATION SLAVE ON *.* TO 'repl'@'%';
FLUSH PRIVILEGES;
SHOW BINARY LOG STATUS;
exit;
```

Substitua SENHA_REPLICACAO por uma senha privada.

Acesse a replica:

```powershell
docker exec -it cadastro-final-replica-1 mysql -uroot -p
```

Execute:

```sql
CHANGE REPLICATION SOURCE TO
    SOURCE_HOST = 'principal',
    SOURCE_PORT = 3306,
    SOURCE_USER = 'repl',
    SOURCE_PASSWORD = 'SENHA_REPLICACAO',
    SOURCE_AUTO_POSITION = 1,
    GET_SOURCE_PUBLIC_KEY = 1;

START REPLICA;
SHOW REPLICA STATUS\G
```

Utilize a mesma senha definida para o usuario de replicacao.

## Executar a aplicacao

```powershell
$env:USAR_MYSQL = "1"
$env:MYSQL_HOST = "127.0.0.1"
$env:MYSQL_PORT = "3309"
$env:MYSQL_USER = "root"
$env:MYSQL_PASSWORD = Read-Host "Digite a senha do MySQL"
```

Informe a senha e depois execute:

```powershell
python -m src.main
```

## Arquitetura

- Pessoa: representa e valida os dados.
- CadastroPessoas: gerencia as operacoes do cadastro.
- RepositorioPessoas: define o contrato de armazenamento.
- RepositorioPessoasMemoria: implementa armazenamento em memoria.
- RepositorioPessoasMySQL: implementa persistencia em MySQL.
- Main: controla a interface do sistema.

O padrao DAO separa as regras da aplicacao da tecnologia de armazenamento.

## Ferramentas de qualidade

```powershell
python -m pylint src tests
python -m pytest -v
python -m radon cc src -a -s
python -m radon mi src -s
python -m pre_commit run --all-files
```

## Resultados obtidos

| Indicador | Resultado |
|---|---|
| Pylint | 10.00/10 |
| PyTest | 45 testes aprovados |
| RADON | A |
| Complexidade media | 2.0 |
| Blocos analisados | 43 |
| Manutenibilidade | A em todos os modulos |
| Pre-commit | Aprovado |

## Validacao da persistencia

Os dados cadastrados e alterados permaneceram armazenados apos o encerramento e a reabertura da aplicacao.

## Validacao da replicacao

| Indicador | Resultado |
|---|---|
| Replica_IO_Running | Yes |
| Replica_SQL_Running | Yes |
| Seconds_Behind_Source | 0 |
| Last_IO_Errno | 0 |
| Last_SQL_Errno | 0 |
| Auto_Position | 1 |

Os registros do banco principal foram consultados com sucesso na replica.

## Seguranca

As credenciais sao configuradas localmente por variaveis de ambiente.

O arquivo .env nao deve ser versionado.

A infraestrutura destina-se ao ambiente didatico local e nao representa uma configuracao de producao.

## Contribuicoes

Consulte CONTRIBUTING.md para conhecer os padroes de desenvolvimento e colaboracao.

## Historico de desenvolvimento

Este repositorio preserva as atividades realizadas durante
o semestre e integra a versao final reconstruida do projeto.

A integracao manteve os commits originais, suas datas,
autorias e evidencias de colaboracao.

### Colaboracao

- Pull Request #1: separacao do armazenamento de pessoas.
  https://github.com/joenckk/gqs-cadastro-pessoas/pull/1

- Pull Request #6: ampliacao dos testes automatizados.
  https://github.com/joenckk/gqs-cadastro-pessoas/pull/6

As contribuicoes foram revisadas, aprovadas e integradas.

### Repositorio da reconstrucao

https://github.com/joenckk/gqs-cadastro-pessoas-final

A reconstrucao foi realizada em 28/11/2026, sem alterar
retroativamente as datas dos commits anteriores.


## Resultados atualizados de qualidade

| Indicador | Resultado |
| --- | --- |
| Pylint | 10.00/10 |
| PyTest | 45 testes aprovados |
| RADON - complexidade media | A (2.0) |
| RADON - blocos analisados | 43 |
| RADON - manutenibilidade | Todos os modulos classificados como A |
| Pre-commit | Pylint e PyTest aprovados |

### Melhorias adicionais

- Testes unitarios especificos da classe Pessoa.
- Exibicao dos dados atuais antes da alteracao.
- Selecao entre repositorio em memoria e MySQL.
- Tratamento de rollback nas transacoes MySQL.
- Comparacao historica das metricas de qualidade.

### Execucao em memoria

    $env:USAR_MYSQL = "0"
    python -m src.main

### Execucao com MySQL

    $env:USAR_MYSQL = "1"
    python -m src.main

A execucao com MySQL exige a configuracao das
variaveis de ambiente e do banco de dados.

As metricas historicas estao disponiveis em
documentos/metricas-radon.txt.


## Documentacao tecnica

- [Checklist de inspecao](documentos/checklist-inspecao.md)
- [Casos de teste](documentos/casos-de-teste.md)
- [Metricas historicas](documentos/metricas-radon.txt)
- [Comparacao da funcionalidade de analise](documentos/metricas-analise.txt)

## Validacao da infraestrutura

O container principal foi recriado com preservacao
do volume e dos registros cadastrados.

A aplicacao continuou funcionando apos a recriacao.
A replica restabeleceu automaticamente sua conexao,
apresentando atraso de zero segundos e ausencia de erros.

Os testes automatizados de commit e rollback utilizam
objetos simulados, enquanto a persistencia e a replicacao
foram verificadas manualmente no MySQL.
