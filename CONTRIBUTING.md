# Orientacoes de contribuicao

## Objetivo

Estabelecer os padroes de desenvolvimento, qualidade e colaboracao do projeto Cadastro de Pessoas.

## Fluxo de contribuicao

1. Realizar um fork quando necessario.
2. Clonar o repositorio.
3. Criar uma branch para a atividade.
4. Implementar as alteracoes.
5. Executar as ferramentas de qualidade.
6. Registrar as alteracoes com commits.
7. Enviar a branch ao GitHub.
8. Abrir um Pull Request.
9. Realizar a revisao de codigo.
10. Integrar as alteracoes aprovadas.

## Padroes de branches

- feature/: novas funcionalidades.
- refactor/: refatoracoes.
- fix/: correcoes.
- test/: testes automatizados.
- docs/: documentacao.
- chore/: configuracoes e manutencao.

## Padroes de commits

Utilizar mensagens claras no formato tipo: descricao.

Exemplos:

- feat: implementa cadastro de pessoas
- refactor: separa responsabilidades do sistema
- chore: configura pylint e pre-commit
- test: adiciona testes automatizados com pytest
- docs: atualiza documentacao do projeto
- feat: implementa persistencia com dao
- chore: configura mysql com docker compose

Cada commit deve representar uma alteracao real.

As datas e a autoria devem corresponder ao trabalho efetivamente realizado.

## Padroes de codigo

- Utilizar nomes descritivos.
- Utilizar snake_case em funcoes e variaveis.
- Utilizar PascalCase em classes.
- Documentar classes, funcoes e modulos.
- Respeitar o limite de 100 caracteres por linha.
- Separar responsabilidades.
- Evitar duplicacao de codigo.
- Manter baixa complexidade ciclomatica.
- Utilizar consultas SQL parametrizadas.

## Ferramentas de qualidade

Antes de registrar uma contribuicao, execute:

```powershell
python -m pylint src tests
python -m pytest -v
python -m radon cc src -a -s
python -m radon mi src -s
python -m pre_commit run --all-files
```

O Pylint deve apresentar nota 10.00/10.

Todos os testes automatizados devem ser aprovados.

Os resultados do RADON devem ser analisados.

## Revisao de codigo

Verificar:

- Atendimento aos requisitos.
- Funcionamento das funcionalidades.
- Organizacao do codigo.
- Separacao de responsabilidades.
- Testes automatizados.
- Resultados das ferramentas de qualidade.
- Tratamento de dados invalidos.
- Ausencia de credenciais no repositorio.
- Atualizacao da documentacao.

## Seguranca

Nao versionar senhas, arquivos .env, ambientes virtuais ou backups privados.

## Integracao

O Pull Request deve descrever as alteracoes e apresentar os resultados das verificacoes de qualidade.

A integracao deve ocorrer apos revisao e aprovacao.


## Preparacao do ambiente de desenvolvimento

Antes de iniciar uma contribuicao, consulte o README.md.

No Windows, execute:

    python -m venv .venv
    Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
    .\.venv\Scripts\Activate.ps1
    python -m pip install -r requirements.txt
    python -m pre_commit install

Para executar a aplicacao em memoria:

    $env:USAR_MYSQL = "0"
    python -m src.main

Para utilizar o MySQL, siga as instrucoes de configuracao
do Docker e das variaveis de ambiente no README.md.

Os casos de teste devem ser registrados em
documentos/casos-de-teste.md.

O acesso a metodos protegidos nos testes de transacao
e intencional e restrito ao arquivo de testes correspondente.
As verificacoes gerais do Pylint permanecem ativas.
