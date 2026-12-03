# Exercício 3.11) Faça um programa que solicite o preço de uma mercadoria e o percentual de desconto.
# Exiba o valor do desconto e o preço a pagar.

preco_mercadoria = float(input("Preço da mercadoria R$"))
percentual_desconto = int(input("Percentual(%) de desconto: "))

valor_desconto = preco_mercadoria * percentual_desconto / 100

print(f"Desconto de R${valor_desconto:.2f}. Preço a pagar R${preco_mercadoria - valor_desconto:.2f}")
