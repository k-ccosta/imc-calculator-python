while True:
    try:
        peso = float(input("Digite seu peso (kg): "))
        if peso <= 0:
            print("Erro: Informe um valor maior que zero")
            continue
        break
    except ValueError:
        print("Erro: Informe um valor número válido")

while True:
    try:
        altura = float(input("Digite sua altura (m): "))
        if altura <= 0:
            print("Erro: Informe um valor maior que zero")
            continue
        break
    except ValueError:
        print("Erro: Informe um valor número com ponto decimal (ex: 1.70)")

imc = peso / altura**2

if imc < 18.5:
    classificacao = "abaixo do peso"
elif imc < 25:
    classificacao = "peso normal"
elif imc < 30:
    classificacao = "sobrepeso"
else:
    classificacao = "obesidade"

print(f"IMC: {imc:.2f} | {classificacao}")