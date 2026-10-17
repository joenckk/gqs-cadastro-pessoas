# Padrões de Contribuição do Projeto

## 1. Objetivo

Este documento define os padrões de qualidade para o desenvolvimento e a manutenção do projeto Cadastro de Pessoas, utilizado na disciplina de Gestão da Qualidade de Software.

As alterações devem preservar o funcionamento do sistema, melhorar a legibilidade do código e facilitar sua manutenção.

## 2. Padrões de nomenclatura

- Classes devem utilizar `PascalCase`, como `CadastroPessoas` e `Pessoa`.
- Funções, métodos, variáveis e parâmetros devem utilizar `snake_case`, como `buscar_por_nome` e `novo_email`.
- Constantes devem utilizar letras maiúsculas e separação por sublinhado, como `IDADE_MINIMA`.
- Os nomes devem ser claros e representar a finalidade dos elementos.

## 3. Organização e legibilidade

- Cada função ou método deve possuir uma responsabilidade clara.
- O código deve utilizar indentação consistente de quatro espaços.
- As linhas devem possuir, preferencialmente, no máximo 100 caracteres.
- Funções e métodos públicos devem possuir docstrings que expliquem sua finalidade.
- Deve-se evitar duplicação de código e manter a organização dos módulos.
- Entradas inválidas devem ser tratadas adequadamente.

## 4. Análise estática com Pylint

O Pylint é utilizado para verificar problemas de qualidade, nomenclatura, legibilidade e possíveis erros no código.

Para executar a análise no projeto, utilize:

```cmd
.venv\Scripts\python.exe -m pylint --rcfile=.pylintrc src
```

Os problemas identificados devem ser analisados e corrigidos sempre que necessário. Avisos não devem ser desativados apenas para obter uma pontuação maior; qualquer exceção deve possuir justificativa técnica.

A meta é obter uma avaliação de 10,00/10 sem ocultar problemas relevantes.

## 5. Testes e verificação

Antes de registrar alterações, devem ser executados os testes automatizados:

```cmd
.venv\Scripts\python.exe -m pytest -q
```

Também devem ser executadas as verificações configuradas no pre-commit:

```cmd
.venv\Scripts\pre-commit.exe run --all-files
```

O programa deve continuar funcionando após as alterações.

## 6. Organização dos commits

Os commits devem ser pequenos, objetivos e relacionados a uma única finalidade.

São utilizados os seguintes prefixos:

- `chore:` para configurações e tarefas de manutenção;
- `refactor:` para melhorias na organização interna do código sem alterar seu comportamento esperado;
- `test:` para testes automatizados;
- `docs:` para documentação;
- `fix:` para correções de defeitos.

Exemplos:

```text
chore: define padrões de qualidade do projeto
refactor: adequa código aos padrões definidos pelo pylint
test: adiciona testes automatizados
docs: atualiza orientacoes de contribuicao
```

Antes de cada commit, deve-se conferir o estado do repositório e revisar as alterações:

```cmd
git status
git diff
```

## 7. Processo de contribuição

1. Verificar o estado atual do repositório.
2. Realizar alterações pequenas e relacionadas ao objetivo definido.
3. Executar o Pylint e os testes automatizados.
4. Corrigir os problemas encontrados.
5. Revisar os arquivos modificados.
6. Registrar as alterações em commits com mensagens claras.
7. Conferir o histórico e a autoria dos commits.

Esses padrões devem ser aplicados durante o desenvolvimento para manter a consistência, a confiabilidade e a facilidade de manutenção do projeto.