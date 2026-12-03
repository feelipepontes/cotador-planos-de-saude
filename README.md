# 🏥 Cotador de Planos de Saúde

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![IFPA](https://img.shields.io/badge/IFPA-Campus%20Belém-008000?style=for-the-badge)
![Projeto](https://img.shields.io/badge/Projeto-Código%20que%20Resolve-orange?style=for-the-badge)

## 📚 Contexto acadêmico

Projeto desenvolvido como atividade avaliativa da disciplina de Algoritmos e Programação de Computadores.

| Informação | Descrição |
|---|---|
| Instituição | Instituto Federal do Pará — Campus Belém |
| Curso | Análise e Desenvolvimento de Sistemas |
| Disciplina | Algoritmos e Programação de Computadores |
| Docente | Profª Andrea Marques |
| Semestre | 2026.2 |
| Autor | Felipe Pontes |
| Projeto | Código que Resolve |

## 📌 Sobre o projeto

O Cotador de Planos de Saúde é um programa desenvolvido em Python com o objetivo de automatizar o processo de cotação de planos de saúde, proporcionando maior agilidade no atendimento e reduzindo a necessidade de consultas e cálculos manuais.

O projeto foi desenvolvido individualmente, sendo o autor responsável pelas funções de pesquisador de campo, projetista do algoritmo, testador e comunicador.

## 🔎 Problema identificado

O processo de cotação de planos de saúde é realizado manualmente, por meio da consulta a tabelas impressas de diferentes operadoras.

Para cada solicitação, é necessário identificar os valores de acordo com:

- Faixa etária dos beneficiários;
- Operadora;
- Modalidade de acomodação;
- Tipo de coparticipação.

Quando existem múltiplos beneficiários, os valores são anotados e somados manualmente com uma calculadora.

Esse procedimento torna o atendimento demorado, aumenta o risco de erros e pode ocasionar a desistência de potenciais clientes.

## 💡 Solução desenvolvida

Foi desenvolvido um programa executado no terminal, capaz de consultar preços, calcular automaticamente os valores individuais e totais dos planos e armazenar as cotações realizadas durante a execução.

O programa utiliza menus dinâmicos, permitindo que as opções disponíveis sejam apresentadas de acordo com as características de cada operadora.

## ⚙️ Funcionalidades

### 1. Realizar cotação

- Cadastro da quantidade de beneficiários;
- Registro das idades;
- Seleção da operadora;
- Seleção da acomodação;
- Seleção do tipo de coparticipação;
- Identificação automática das faixas etárias;
- Cálculo dos valores individuais e totais;
- Realização de múltiplas cotações sem reinserir as idades.

### 2. Consultar tabelas de preços

- Seleção da operadora, acomodação e coparticipação;
- Exibição da tabela de preços selecionada;
- Consulta dos valores das dez faixas etárias.

### 3. Consultar histórico de cotações

- Armazenamento das cotações durante a execução;
- Consulta dos registros anteriores;
- Exibição dos valores individuais e totais.

### 4. Encerrar programa

- Finalização da execução pelo menu principal.

## 🛠️ Tecnologias e conceitos utilizados

O programa foi desenvolvido exclusivamente com recursos nativos do Python, respeitando os conteúdos abordados durante a disciplina.

- Variáveis e tipos de dados;
- Entrada e saída de dados;
- Operadores aritméticos, relacionais e lógicos;
- Estruturas condicionais (`if`, `elif` e `else`);
- Estruturas de repetição (`for` e `while`);
- Listas;
- Dicionários aninhados;
- Validação de entradas;
- Manipulação de strings;
- Formatação de dados com f-strings.

Não é necessária a instalação de bibliotecas externas.

## ▶️ Como executar

### Pré-requisitos

- Python 3 instalado no computador.

### Execução

1. Baixe o arquivo `cotador_planos_de_saude.py`.
2. Abra o terminal na pasta em que o arquivo foi salvo.
3. Execute o seguinte comando:

```bash
python cotador_planos_de_saude.py
```

O programa também pode ser executado em ambientes de desenvolvimento como PyCharm e Visual Studio Code.

## 🖥️ Menu principal

```text
==================================================
          COTADOR DE PLANOS DE SAÚDE
==================================================
[1] Realizar cotação
[2] Consultar tabelas de preços
[3] Consultar histórico de cotações
[0] Encerrar programa
==================================================
Escolha uma opção:
```

## 👤 Retorno da cliente

A cliente relatou que o programa proporcionou maior agilidade na realização das cotações, facilitando sua rotina de trabalho e permitindo atender mais clientes em menos tempo.

A principal dificuldade inicial foi a falta de familiaridade com a utilização do terminal.

Também foi solicitada uma alteração na funcionalidade de consulta às tabelas de preços. Inicialmente, o programa apresentava todas as tabelas de uma operadora. Após a sugestão, a funcionalidade foi modificada para apresentar apenas a tabela selecionada pelo usuário.

## 🤖 Uso de inteligência artificial

Durante o desenvolvimento do projeto, foram utilizadas duas ferramentas de inteligência artificial:

### CeciAI

Utilizada para revisar e fixar os conteúdos abordados durante a disciplina e aplicados no desenvolvimento do programa.

### ChatGPT Plus

Utilizado como assistente para discussão de ideias, organização da lógica, implementação e revisão do código, redução de redundâncias, melhoria da legibilidade e elaboração dos slides da apresentação.

O desenvolvimento teve como ponto de partida o pseudocódigo elaborado anteriormente, com a divisão do problema principal em problemas menores, permitindo a implementação e os testes progressivos das funcionalidades.

## 🚀 Melhorias futuras

- Modularização do código por meio de funções;
- Integração com planilhas Excel utilizando OpenPyXL;
- Cópia automática das cotações utilizando Pyperclip;
- Integração com o WhatsApp;
- Desenvolvimento de uma interface gráfica intuitiva;
- Implementação de um banco de dados;
- Armazenamento permanente do histórico de cotações.

## 🎓 Aprendizados

O desenvolvimento deste projeto possibilitou a aplicação prática dos conhecimentos adquiridos durante a disciplina, especialmente na manipulação de listas e dicionários, utilização de estruturas condicionais e de repetição, validação de dados e organização da lógica de programação.

Também permitiu compreender a importância dos testes e do retorno do usuário no processo de desenvolvimento de software.

## 📝 Conclusão

O projeto demonstrou como os fundamentos da programação podem ser utilizados para solucionar problemas reais, transformando uma atividade manual e repetitiva em um processo automatizado.

Mesmo utilizando apenas recursos básicos do Python, foi possível desenvolver uma solução funcional, capaz de facilitar a rotina profissional da cliente e servir como base para futuras melhorias.

## ⚠️ Observações

Este projeto possui finalidade acadêmica. Todos os nomes de operadoras e valores utilizados no programa são fictícios.

O histórico de cotações é armazenado temporariamente na memória e não é preservado após o encerramento do programa.

## 👨‍💻 Autor

**Felipe Pontes**

Estudante de Análise e Desenvolvimento de Sistemas — IFPA Campus Belém.

[GitHub](https://github.com/feelipepontes)

---

Projeto Código que Resolve — IFPA | 2026.2
