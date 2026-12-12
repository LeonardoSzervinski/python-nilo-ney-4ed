# Exercício 4.11) Escreva um programa para aprovar o empréstimo bancário para compra de uma casa. O programa
# deve perguntar o valor da casa a comprar, o salário e a quantidade de anos a pagar. O valor da prestação mensal
# não pode ser superior a 30% do salário. Calcule o valor da prestação como sendo o valor da casa a comprar divido
# pelo número de meses a pagar.
valor_casa = float(input("Digite o valor da casa a comprar R$: "))
salário = float(input("Digite seu salário R$: "))
anos_pagamento = int(input("Quantidade de anos a pagar: "))

if anos_pagamento <= 0:
    print("A quantidade de anos precisa ser maior que zero(0)!")
else:
    prestação_mensal = valor_casa / (anos_pagamento * 12)
    
    if prestação_mensal> (salário * 30) / 100:
        print("Empréstimo negado")
    else:
        print("Empréstimo aprovado!")
