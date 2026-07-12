input_peso = float(input("Digite seu peso(kg): "))
input_altura = float(input("Digite sua altura(m): "))

imc = input_peso / (input_altura**2)

if imc <= 18.5:
    print(f"IMC: {imc:.2f} | abaixo do peso")
elif imc <= 24.9:
    print(f"IMC: {imc:.2f} | peso normal")
elif imc <= 29.9:
    print(f"IMC: {imc:.2f} | sobrepeso")
else:
    print(f"IMC: {imc:.2f} | obesidade")