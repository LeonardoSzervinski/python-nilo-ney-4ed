# Exercício 2.6) Modifique o Programa 2.2, de forma que ele calcule um aumento de 15%
# para um salário de R$750.

salario = 750
aumento = 15
salario = salario + (salario * aumento / 100)

print(f"Salário teve um aumento de {aumento}%")
print(f"Salário reajustado R$: {salario}")
