# Calculadora de IMC

Programa em Python que calcula o Índice de Massa Corporal (IMC) a partir do peso e da altura informados pelo usuário, valida as entradas e apresenta a classificação correspondente.

## Sobre

O IMC é calculado pela fórmula:

```
IMC = peso / (altura²)
```

O programa solicita o peso (kg) e a altura (m) do usuário, validando cada entrada antes de prosseguir. Após o cálculo, o resultado é classificado em uma das quatro faixas abaixo:

| IMC            | Classificação  |
| -------------- | -------------- |
| menor que 18,5 | Abaixo do peso |
| 18,5 a 24,9    | Peso normal    |
| 25,0 a 29,9    | Sobrepeso      |
| 30,0 ou mais   | Obesidade      |

## Funcionalidades

- Cálculo do IMC a partir do peso e da altura informados pelo usuário.
- Classificação automática do resultado nas faixas da OMS.
- Validação de entrada: rejeita valores não numéricos e solicita nova digitação.
- Validação de valor: rejeita peso ou altura menores ou iguais a zero.
- Repetição automática da pergunta até que um valor válido seja informado.

## Requisitos

Você precisa ter o [Python 3](https://www.python.org/downloads/) instalado.

## Como executar

1. Clone este repositório:
   ```bash
   git clone https://github.com/k-ccosta/imc-calculator-python.git
   ```
2. Acesse a pasta do projeto:
   ```bash
   cd imc-calculator-python
   ```
3. Execute o programa:
   ```bash
   python main.py
   ```

## Exemplo de uso

```
Digite seu peso (kg): 70
Digite sua altura (m): 1.75
IMC: 22.86 | peso normal
```

Exemplo com entrada inválida:

```
Digite seu peso (kg): -5
Erro: Informe um valor maior que zero
Digite seu peso (kg): abc
Erro: Informe um valor número válido
Digite seu peso (kg): 70
```

## Estrutura do projeto

```
imc-calculator-python/
└── main.py
```

## Tecnologias utilizadas

- Python 3

## Aprendizados

Neste projeto foram praticados os seguintes conceitos:

- Entrada de dados com `input()` e conversão de tipos.
- Tratamento de exceções com `try` / `except` para validar entradas numéricas.
- Laços de repetição (`while`) para revalidação de dados até obter um valor correto.
- Operações aritméticas básicas.
- Formatação de textos com f-strings.
- Estruturas condicionais (`if` / `elif` / `else`).

## Licença

Projeto de estudo desenvolvido para fins educacionais.
