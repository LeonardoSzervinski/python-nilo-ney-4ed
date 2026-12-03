# Exercício 3.8) Escreva um programa que leia um valor em metros e o exiba convertido em milímetros


MILIMETROS = 1000
metros = float(input("Metros: "))

print(f"O valor de {metros:.1f}m convertido para milímetros fica {metros * MILIMETROS:.1f}mm")
