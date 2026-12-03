# Exercício 3.14) Escreva um programa que pergunte a quantidade de km percorridos por um carro alugado pelo usuá-
# rio, assim como a quantidade de dias pelos quais o carro foi alugado. Calcule o preço a pagar, sbaendo que o car-
# ro custa R$60 por dia e R$0.15 por km rodado. 

PRECO_DIARIA = 60
PRECO_POR_KM = 0.15

km_percorridos = int(input("Km percorrido(s): "))
dias_alugados = int(input("Por quanto(s) dia(s) o carro foi alugado: "))

total_a_pagar = km_percorridos * PRECO_POR_KM + PRECO_DIARIA * dias_alugados

print(f"Total a pagar R${total_a_pagar:.2f}")

