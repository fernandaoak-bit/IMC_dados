# Calculadora de IMC com Banco de Dados

Aplicação de terminal em Python que calcula o IMC, classifica o resultado
e guarda cada cálculo em um banco de dados SQLite.

## Funcionalidades
- Calcular novo IMC (nome, peso e altura)
- Ver o histórico de cálculos
- Buscar cálculos por nome

## Como rodar
1. Tenha o Python 3 instalado.
2. Na pasta do projeto, execute:

       python main.py

O arquivo do banco (`imc.db`) é criado automaticamente na primeira execução.

## Arquivos
- `main.py`: menu e fluxo do programa
- `banco.py`: conexão e consultas ao SQLite
- `imc.py`: cálculo e classificação do IMC