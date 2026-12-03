# Exercício 3.10) Faça um programa que calcule o aumento de um salário. Ele deve solicitar o valor do salário
# e a porcentagem do aumento. Exiba o valor do aumento e do novo salário.

salario = float(input("Informe seu salário R$:"))
porcentagem_aumento = int(input("Porcentagem de aumento %: "))

aumento_salario = salario * porcentagem_aumento / 100
salario_reajustado = salario + aumento_salario

print(f"Seu salário teve um aumento de R${aumento_salario:.2f} e foi reajustado no total para R${salario_reajustado:.2f}")
