# Exercício 3.12) Escreva um programa que calcule o tempo de uma viagem de carro.
# Pergunte a distância a percorrer e a velocidade média esperada para a viagem.

distancia_km = int(input("Distância em KM: "))
velocidade_media = int(input("Velocidade média: "))


tempo_viagem = distancia_km / velocidade_media
minutos_viagem = tempo_viagem % 1 * 60

print(f"O tempo para realizar a viagem é de {int(tempo_viagem)}hora(s) e {minutos_viagem:.0f}minuto(s)")


