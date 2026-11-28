# Contribuindo com o projeto

Este projeto é desenvolvido na disciplina de **Gestão da Qualidade de Software**, da UTFPR.

As contribuições devem ser realizadas de forma incremental, com testes, análise de qualidade e registro das alterações no GitHub.

## 1. Preparação do ambiente

Clone o repositório:

```powershell
git clone https://github.com/joenckk/gqs-cadastro-pessoas.git
cd gqs-cadastro-pessoas
```

Crie e ative o ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Se o PowerShell bloquear a ativação, execute:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

Configure os hooks automáticos:

```powershell
pre-commit install
```

## 2. Atualização do repositório

Antes de começar uma alteração, atualize a branch utilizada na atividade GCS-01:

```powershell
git switch base-gcs-01
git pull origin base-gcs-01
git status
```

Verifique se existem alterações locais antes de iniciar o trabalho.

## 3. Criação de branches

Cada alteração deve ser desenvolvida em uma branch própria.

Exemplo:

```powershell
git switch -c feature/minha-alteracao
```

Para mudanças de documentação:

```powershell
git switch -c docs/minha-documentacao
```

Evite desenvolver diretamente na branch `base-gcs-01`.

## 4. Execução da aplicação

A aplicação utiliza MySQL com Docker Compose e uma arquitetura baseada em repositórios para separar as regras de negócio da persistência dos dados.

Antes de iniciar os serviços, configure o arquivo `infra/.env` com a variável:

```env
MYSQL_ROOT_PASSWORD=sua_senha
```

Substitua `sua_senha` pela senha definida para o ambiente MySQL.

O arquivo `.env` não deve ser versionado.

Inicie os serviços:

```powershell
docker compose -f infra/compose.yaml up -d
```

Confira se os contêineres estão saudáveis:

```powershell
docker compose -f infra/compose.yaml ps
```

Configure a senha do MySQL na sessão atual do PowerShell:

```powershell
$env:MYSQL_PASSWORD = Read-Host "Digite a senha do MySQL"
```

Execute o programa:

```powershell
python src/main.py
```

Não inclua senhas em arquivos versionados, commits ou Pull Requests.

## 5. Testes automatizados

Antes de registrar uma alteração, execute:

```powershell
python -m pytest -v
```

Os testes verificam as operações de cadastro, busca, alteração, listagem e persistência da alteração.

Também são verificadas situações como buscas por pessoas inexistentes e tentativas de alteração de registros inexistentes.

Caso algum teste falhe, investigue e corrija o problema antes de solicitar o merge.

## 6. Qualidade do código

### 6.1. Padrões de nomenclatura

O projeto adota os seguintes padrões de desenvolvimento:

- Classes devem utilizar `PascalCase`, como `CadastroPessoas` e `Pessoa`.
- Novas funções, métodos, variáveis e parâmetros devem utilizar `snake_case`, como `buscar_por_nome` e `novo_email`.
- Constantes devem utilizar letras maiúsculas separadas por sublinhado, como `IDADE_MINIMA`.
- Os nomes devem ser claros e representar a finalidade dos elementos.
- Métodos existentes devem manter a compatibilidade com as demais partes do sistema.

### 6.2. Organização e legibilidade

- Cada função ou método deve possuir uma responsabilidade clara.
- O código deve utilizar indentação consistente de quatro espaços.
- As linhas devem possuir, preferencialmente, até 100 caracteres.
- Funções e métodos públicos devem possuir docstrings que expliquem sua finalidade.
- Deve-se evitar a duplicação de código.
- Entradas inválidas devem ser tratadas adequadamente.
- Os módulos devem possuir responsabilidades bem definidas.
- As regras de negócio devem permanecer separadas da persistência dos dados.

As alterações devem preservar o funcionamento do sistema, melhorar a legibilidade do código e facilitar sua manutenção.

### 6.3. Análise estática com Pylint

O Pylint é utilizado para verificar problemas de qualidade, nomenclatura, legibilidade e possíveis erros no código.

Execute a análise estática:

```powershell
python -m pylint src tests
```

Os problemas identificados devem ser analisados e corrigidos sempre que necessário.

Avisos não devem ser desativados apenas para obter uma pontuação maior. Qualquer exceção deve possuir justificativa técnica.

A meta é obter uma avaliação de 10,00/10 sem ocultar problemas relevantes.

### 6.4. Análise de complexidade com Radon

O Radon é utilizado para analisar a complexidade ciclomática do código e identificar funções ou métodos que podem apresentar dificuldades de manutenção.

Execute:

```powershell
python -m radon cc src -a -s
```

Os resultados devem ser analisados para identificar oportunidades de simplificação e melhoria da estrutura do código.

### 6.5. Verificações automáticas com pre-commit

Também é possível executar os hooks manualmente:

```powershell
python -m pre_commit run --all-files
```

Os hooks configurados executam verificações de qualidade e testes automatizados durante os commits.

O programa deve continuar funcionando após as alterações.

## 7. Commits

Os commits devem ser pequenos, objetivos e relacionados a uma única finalidade.

Confira as modificações:

```powershell
git status
git diff
git diff --check
```

Adicione somente os arquivos relacionados à alteração:

```powershell
git add caminho/do/arquivo
```

Crie um commit com uma mensagem objetiva:

```powershell
git commit -m "docs: atualiza documentacao do projeto"
```

Exemplos de prefixos:

- `feat:` — nova funcionalidade.
- `fix:` — correção de defeitos.
- `test:` — testes automatizados.
- `refactor:` — reorganização do código sem alterar seu comportamento esperado.
- `docs:` — documentação.
- `chore:` — configurações e tarefas de manutenção.

Exemplos de mensagens:

```text
chore: define padrões de qualidade do projeto
refactor: adequa código aos padrões definidos pelo pylint
test: adiciona testes automatizados
docs: atualiza orientacoes de contribuicao
feat: implementa persistencia de pessoas com MySQL
```

Não utilize `git add .` sem conferir os arquivos, para evitar incluir arquivos temporários ou dados sensíveis.

Os commits devem representar alterações reais realizadas durante o desenvolvimento, preservando sua autoria e seu histórico.

## 8. Pull Requests e revisão

Depois de criar o commit, envie sua branch:

```powershell
git push -u origin nome-da-branch
```

No GitHub, abra um Pull Request para a branch `base-gcs-01` deste repositório.

Na descrição do Pull Request, informe:

- O objetivo da alteração.
- Os arquivos ou funcionalidades modificados.
- Os testes realizados.
- Os resultados do Pytest e do Pylint.

Confira os arquivos alterados e possíveis conflitos antes de realizar o merge.

Em contribuições entre estudantes, o autor e o revisor devem estar identificados no histórico do GitHub.

## 9. Arquivos que não devem ser enviados

Não adicione ao Git:

- Senhas e arquivos com credenciais.
- Arquivos `.env` contendo informações sensíveis.
- Ambientes virtuais, como `.venv/`.
- Arquivos temporários e cópias de segurança.
- Backups locais do banco de dados, como `backups/`.
- Diretórios `__pycache__/`.
- Arquivos `.pyc`.

Consulte o `.gitignore` e confira o resultado de `git status` antes de cada commit.

## 10. Histórico e evidências

Para consultar os commits:

```powershell
git log --oneline
```

Para consultar um commit específico:

```powershell
git show HASH_DO_COMMIT
```

Para consultar o histórico com datas, autores e mensagens:

```powershell
git log --all --format="%h | %ad | %an | %s" --date=short
```

Os Pull Requests, os commits e os resultados das verificações podem ser utilizados como evidências no diário técnico da atividade.

## 11. Processo de contribuição

Antes de finalizar uma contribuição:

1. Verificar o estado atual do repositório.
2. Criar uma branch para a atividade.
3. Realizar alterações pequenas e relacionadas ao objetivo definido.
4. Executar o Pylint, o Radon e os testes automatizados.
5. Corrigir os problemas encontrados.
6. Executar as verificações do pre-commit.
7. Revisar os arquivos modificados.
8. Registrar as alterações em commits com mensagens claras.
9. Enviar as alterações ao GitHub.
10. Realizar a revisão e integração por meio de Pull Request.
11. Conferir o histórico e a autoria dos commits.

Esses padrões devem ser aplicados durante o desenvolvimento para manter a consistência, a confiabilidade e a facilidade de manutenção do projeto.

## Autoria

**Isabella Vieira Joenck**

Gestão da Qualidade de Software — UTFPR

Repositório: https://github.com/joenckk/gqs-cadastro-pessoas