# Exercício 4.4) Escreva um programa que pergunte o salário do funcionário e calcule o valor do aumento.
# Para salários superiores a R$1.250, calcule um aumento de 10%. Para os inferiores ou iguais, de 15%

salário = float(input("Digite seu salário R$: "))

if salário > 1_250:
    salário = salário + salário * 10 / 100
if salário <= 1_250:
    salário = salário + salário * 15 / 100

print(f"Seu salário reajustado R$: {salário:.2f}")
