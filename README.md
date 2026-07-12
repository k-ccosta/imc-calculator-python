# Calculadora de IMC

Programa em Python que calcula o Índice de Massa Corporal (IMC) a partir do peso e da altura informados pelo usuário e classifica o resultado nas faixas da OMS.

## Sobre

O IMC é calculado pela fórmula:

```
IMC = peso / (altura²)
```

O programa lê o peso (kg) e a altura (m), calcula o IMC e exibe a classificação correspondente.

## Faixas de classificação

| IMC             | Classificação    |
| --------------- | ---------------- |
| até 18,5        | Abaixo do peso   |
| 18,6 a 24,9     | Peso normal      |
| 25,0 a 29,9     | Sobrepeso        |
| acima de 29,9   | Obesidade        |

## Requisitos

- Python 3.x

## Como executar

```bash
python main.py
```

## Exemplo de uso

```
Digite seu peso(kg): 70
Digite sua altura(m): 1.75
IMC: 22.86 | peso normal
```

## Estrutura do projeto

```
Calculadora IMC/
└── main.py
```

## Licença

Projeto de estudo desenvolvido para fins educacionais.
