# Exercicício 3.9) Escreva um programa que leia a quantidade de dias, horas, minutos e segundos do usuário.
# Calculete o total em segundos 

# 1d = 24h = 1_440m = 86_400s
HORA = 24
MINUTOS = 60
SEGUNDOS = 60

quantidade_dias = int(input("Dia(s): "))
quantidade_horas = int(input("Hora(s): "))
quantidade_minutos = int(input("Minuto(s): "))
quantidade_segundos = int(input("Segundo(s): "))

total_em_segundos = quantidade_segundos + (((quantidade_dias * HORA + quantidade_horas) * MINUTOS + quantidade_minutos) * SEGUNDOS)

print(f"{quantidade_dias}dia(s), {quantidade_horas}hora(s), {quantidade_minutos}minuto(s) e {quantidade_segundos}segundo(s) correspondem a {total_em_segundos}segundo(s) no total")
