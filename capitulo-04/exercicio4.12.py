# Exercício 4.12) Escreva um programa que calcule o preço a pagar pelo fornecimento de energia
# elétrica. Pergunte a quantidade de kWh consumida e o tipo de instalação:
# R para residências, I para indústrias e C para comércios. Calcule o preço a pagar de acordo com
# a tabela a seguir 

# Tabela
# Preçø por tipo e faixa de consumo
# tipo        | Faixa (kWh)   | Preço |
# Residencial | Até 500       | R$0,40|
# Residencial | Acima de 500  | R$0,65|
# Comercial   | Até 1000      | R$0,55|
# Comercial   | Acima de 1000 | R$0,60|
# Industrial  | Até 5000      | R$0,55|
# Industrial  | Acima de 5000 | R$0,60|

kwh_consumidos = int(input("kWh consumidos: "))

print("\nSelecione os tipos de instalações R - Residência | I - Indústria | C - Comércio")
tipo_instalação = input("Tipo de instalação: ")

válido = True
    
if tipo_instalação == 'R' or tipo_instalação == 'r':
    if kwh_consumidos <= 500:
        preço = 0.40
    else:
        preço = 0.65
elif tipo_instalação == 'I' or tipo_instalação == 'i':
    if kwh_consumidos <= 5_000:
        preço = 0.55
    else:
        preço = 0.60
elif tipo_instalação == 'C' or tipo_instalação == 'c':
    if kwh_consumidos <= 1_000:
        preço = 0.55
    else:
        preço = 0.60
else:
    válido = False

if not válido:
    print(f"\nERROR: Tipo de instalação '{tipo_instalação}' desconhecida.")
    if kwh_consumidos < 0:
        print("\nERROR: A quantidade de kWh deve ser superior a 0 (zero)")
elif kwh_consumidos >= 0:
    preço_total = kwh_consumidos * preço
    print(f"\nPreço total a pagar R$:{preço_total:.2f}")
else:
    print("\nERROR: A quantidade de kWh deve ser superior ou igual a 0 (zero)")
