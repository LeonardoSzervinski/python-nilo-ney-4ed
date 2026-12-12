# Exercício 4.6) Escreva um programa que pergunte a distância que um passageiro deseja percorrer em km. 
# Calcule o preço da passagem, cobrando R$0,50 por km para viagens de até de 200km, e R$0,45 para viagens
# mais longas.

distância_viagem = int(input("Informe a distância da viagem (km): "))
print("\n")

if distância_viagem <= 200:
    preço_passagem = distância_viagem * 0.50
else:
    preço_passagem = distância_viagem * 0.45

print(f"PASSAGEM:")
print(f"Valor total     R$:{preço_passagem:10.2f}")
