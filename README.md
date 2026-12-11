# Sistema de Ouvidoria

Aplicação de ouvidoria em Python para registrar e gerenciar reclamações, com os dados salvos em um banco MySQL. Projeto do 2º estágio da disciplina de Python.

## Funcionalidades

1. Listar reclamações
2. Adicionar reclamação
3. Pesquisar reclamação por palavra
4. Remover reclamação (pelo ID)
5. Ver a quantidade de reclamações
6. Substituir o texto de uma reclamação
7. Sair

## Conceitos usados

Variáveis, listas, `if`, `for`, `while`, tuplas (menu e linhas do banco), funções e banco de dados MySQL.

## Estrutura

| Arquivo | Descrição |
|---|---|
| `Projeto-Ouvidoria Fase 2.py` | Programa principal (menu e funcionalidades) |
| `operacoesbd.py` | Módulo do professor Abella com as funções de conexão e de operações no MySQL |

Os dois arquivos precisam ficar na **mesma pasta**.

## Requisitos

- Python 
- MySQL Server em execução
- Biblioteca `mysql-connector-python`:

```
pip install mysql-connector-python
```

## Como executar

1. Abra o `Projeto-Ouvidoria Fase 2.py` e troque `senha` pela senha do seu MySQL (e o `usuario`, se não for `root`).
2. Rode o programa:

```
python Projeto-Ouvidoria Fase 2.py
```

Na primeira execução, o programa cria automaticamente o banco `ouvidoria` e a tabela `reclamacoes`.

## Banco de dados

Tabela `reclamacoes`:

| Coluna | Tipo | Descrição |
|---|---|---|
| `id` | INT, chave primária, auto incremento | Identificador da reclamação |
| `texto` | VARCHAR(500) | Texto da reclamação |
| `data_criacao` | DATETIME | Data e hora do registro (automática) |

## Autor

Cauã Leal, Sistemas de Informação, UniFacisa.
