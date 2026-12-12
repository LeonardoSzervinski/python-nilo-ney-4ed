minutos = int(input("Quantos minutos você utilizou este mês: "))

if minutos < 200:
    preço = minutos * 0.20
else:
    if minutos < 400:
        preço = minutos * 0.18
    else:
        preço = minutos * 0.15
print(f"Você vai pagar este mês: R${preço:.2f}")
