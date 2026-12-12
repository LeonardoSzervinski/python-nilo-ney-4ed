# Exercício 4.16) Corrija o programa a seguir:

# média = input("Digite sua média: ")

# if média < 4:
    # print("Infelizmente você reprovou")
# if média < 7:
    # print("Você ficou de recuperação")
# if média > 7:
    # print("Você passou de ano")

media = float(input("Digite sua média: "))

if media < 4:
    print("Infelizmente você reprovou")
elif media < 7:
    print("Você ficou de recuperação")
else:
    print("Você passou de ano")


# Erros do original:
# 1) faltava converter o input para número (comparar string com número dá erro)
# 2) sem elif, médias abaixo de 4 mostravam duas mensagens
# 3) com > 7, a média 7 não recebia nenhuma mensagem
