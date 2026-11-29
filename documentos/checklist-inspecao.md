# CHECKLIST DE INSPEÇÃO

Este formulário tem como objetivo padronizar o registro da inspeção, facilitando a identificação, descrição e acompanhamento dos achados observados. Preencha as informações de forma objetiva, completa e legível, garantindo que cada item avaliado possa ser compreendido e tratado adequadamente.

## A. Clareza e legibilidade

- [x] **A1** – Os nomes das variáveis deixam claro o seu significado?
- [x] **A2** – É possível compreender o que cada trecho faz sem executar o programa?
- [x] **A3** – Textos e valores literais aparecem repetidos ao longo do código?

## B. Duplicação

- [x] **B1** – Existe código repetido em pontos diferentes do programa?
- [x] **B2** – A mesma regra está implementada em mais de um lugar?
- [x] **B3** – A busca de uma pessoa aparece repetida?
- [x] **B4** – A impressão dos dados de uma pessoa aparece repetida?

## C. Estrutura e complexidade

- [x] **C1** – Há blocos muito extensos ou difíceis de acompanhar?
- [x] **C2** – É possível identificar rapidamente onde começa e termina cada responsabilidade?
- [x] **C3** – Menu, leitura de dados, regras e exibição estão misturados no mesmo trecho?

## D. Entrada e validação de dados

- [x] **D1** – Entradas inválidas podem causar comportamento inesperado?
- [x] **D2** – Existe verificação de faixa ou de plausibilidade para a idade?
- [x] **D3** – Campos obrigatórios podem ser gravados vazios?

## E. Consistência dos dados

- [x] **E1** – Os dados de uma mesma pessoa estão espalhados em variáveis que podem se desencontrar?
- [x] **E2** – Existe regra clara para identificar unicamente uma pessoa?
- [x] **E3** – Há política definida para nomes duplicados?

## F. Manutenibilidade e evolução

- [x] **F1** – Acrescentar um novo atributo à pessoa exigiria alterar muitos pontos do código?
- [x] **F2** – Uma nova operação faria o bloco principal crescer significativamente?
- [x] **F3** – Alterar a interface com o usuário exigiria alterar a lógica do sistema?

## G. Comportamento e possíveis defeitos

- [x] **G1** – O comportamento para uma pessoa inexistente é adequado e informativo?
- [x] **G2** – Operações equivalentes tratam os mesmos dados de maneira coerente entre si?

---

## Identificacao da inspecao

- Data da revisao retrospectiva: 28/11/2026.
- Codigo original do professor: commit 240d9b1.
- Codigo-base importado: commit 496a508.
- Versao utilizada na comparacao final: af56edd.
- Arquivo inspecionado: Cadastro.py.
- Tecnica: inspecao estatica e comparacao com a versao refatorada.
- Total de itens avaliados: 21.
- Total de achados: 14.
- Achados tratados: 12.
- Achados parcialmente tratados: 2.

As marcacoes do checklist indicam itens avaliados,
nao necessariamente requisitos atendidos.

Esta inspecao foi registrada retrospectivamente,
sem alterar datas ou autorias dos commits anteriores.

## Registro de achados

| ID | Local | Categoria | Achado | Evidencia | Consequencia / Risco | Sugestao |
|---|---|---|---|---|---|---|
| I01 | Cadastro.py | Legibilidade | Nomes pouco descritivos | Variaveis n, i, e, b e op | Dificuldade de compreensao | Utilizar nomes descritivos |
| I02 | Cadastro.py - cadastro | Estrutura | Limite fixo de tres pessoas | Condicao qtd == 3 | Restricao de capacidade | Utilizar colecao dinamica |
| I03 | Cadastro.py - consulta e listagem | Duplicacao | Exibicao repetida | Repeticao dos comandos print | Manutencao em varios pontos | Centralizar exibicao |
| I04 | Cadastro.py - consulta e alteracao | Duplicacao | Busca repetida | Comparacoes com nome1, nome2 e nome3 | Repeticao de regras | Centralizar busca no repositorio |
| I05 | Cadastro.py - bloco principal | Complexidade | Responsabilidades misturadas | Menu, entrada, regras e exibicao no while | Baixa modularidade | Separar funcoes e classes |
| I06 | Cadastro.py - entradas | Validacao | Conversao numerica sem tratamento | int(input()) | Encerramento por ValueError | Tratar entradas invalidas |
| I07 | Cadastro.py - cadastro e alteracao | Validacao | Aceitacao de idade negativa | Ausencia de verificacao da idade | Dados inconsistentes | Validar idade na classe Pessoa |
| I08 | Cadastro.py - cadastro | Validacao | Campos obrigatorios vazios | Nome e email sem verificacao | Cadastro incompleto | Validar campos obrigatorios |
| I09 | Cadastro.py - variaveis globais | Consistencia | Dados separados | nome1, idade1 e email1 | Risco de inconsistencias | Encapsular dados em Pessoa |
| I10 | Cadastro.py - busca | Consistencia | Ausencia de identificador unico | Busca realizada pelo nome | Ambiguidade de registros | Utilizar identificadores unicos |
| I11 | Cadastro.py - cadastro | Consistencia | Nomes duplicados sem politica explicita | Ausencia de verificacao de duplicidade | Alteracao ambigua | Definir politica de identificacao |
| I12 | Cadastro.py - consulta | Comportamento | Classificacao etaria inconsistente | Apenas nome1 apresenta situacao etaria | Resultados diferentes para consultas equivalentes | Centralizar avaliacao |
| I13 | Cadastro.py - alteracao | Comportamento | Tratamento diferente de email vazio | Apenas email1 possui verificacao e != vazio | Regras inconsistentes | Unificar validacao |
| I14 | Cadastro.py - alteracao | Comportamento | Alteracao de posicoes nao cadastradas | Comparacao com nomes vazios sem verificar qtd | Alteracao de registro inexistente | Verificar existencia antes de alterar |

## Acompanhamento dos achados

| ID | Tratamento implementado | Situacao |
|---|---|---|
| I01 | Nomes descritivos e padroes Pylint | Tratado |
| I02 | Lista dinamica e armazenamento MySQL | Tratado |
| I03 | Funcao exibir_pessoa | Tratado |
| I04 | Metodos buscar dos repositorios | Tratado |
| I05 | Separacao entre interface, entidade e repositorios | Tratado |
| I06 | Menu textual e tratamento de ValueError | Tratado |
| I07 | Validacao em Pessoa.__post_init__ | Tratado |
| I08 | Validacao de nome e email obrigatorios | Tratado |
| I09 | Classe Pessoa | Tratado |
| I10 | Chave primaria no MySQL, mas busca ainda por nome | Parcial |
| I11 | Primeiro registro correspondente, sem impedir duplicidade | Parcial |
| I12 | Metodo Pessoa.avaliar e funcao exibir_pessoa | Tratado |
| I13 | Validacao centralizada na classe Pessoa | Tratado |
| I14 | Verificacao da existencia antes da alteracao | Tratado |

## Limitacoes remanescentes

O MySQL possui identificador numerico como chave primaria.
Entretanto, a interface utiliza o nome nas buscas e alteracoes.

Os repositorios selecionam o primeiro registro correspondente.
Ao alterar uma pessoa para um nome ja existente, a nova consulta
realizada pela interface pode exibir outro registro.

A validacao de idade impede valores negativos, mas nao define
um limite maximo de idade.

A validacao de email obrigatorio nao representa uma verificacao
completa do formato de endereco eletronico.

## Conclusao

A inspecao identificou problemas de legibilidade, duplicacao,
complexidade, validacao, consistencia e comportamento.

A evolucao do projeto introduziu modularizacao, orientacao
a objetos, DAO, testes automatizados e persistencia MySQL.

Dos 14 achados registrados, 12 foram tratados e dois
permanecem parcialmente tratados.

Os resultados foram registrados com base na comparacao
do codigo original com a versao atual do projeto.
