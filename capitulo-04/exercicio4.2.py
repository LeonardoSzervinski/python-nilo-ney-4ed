# Exercício 4.2) Escreva um programa que pergunte a velocidade do carro de um usuário. Caso ultrapasse 80km/h
# exiba, uma mensagem dizendo que o usuário foi multado. Nesse caso, exiba o valor da multa, cobrando R$5 por km
# acima de 80km/h

VELOCIDADE_LIMITE = 80
VALOR_MULTA_POR_KM = 5

velocidade_carro = int(input("Informe a velocidade do carro: "))

if velocidade_carro > VELOCIDADE_LIMITE:
    multa = (velocidade_carro - VELOCIDADE_LIMITE) * VALOR_MULTA_POR_KM
    print(f"Você estava a {velocidade_carro}km/h em uma via de {VELOCIDADE_LIMITE}km/h")
    print(f"Você foi multado em R${multa:.2f}")
else:
    print("Você está dentro do limite da via!")
