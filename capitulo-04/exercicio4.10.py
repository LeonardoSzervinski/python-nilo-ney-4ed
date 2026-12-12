# Exercício 4.10) Escreva um programa que leia dos números e que pergunte qual operação você deseja realizar.
# Você deve poder calcular soma(+), subtração (-), multiplicação (*) e divisão(/). Exiba o resultado da operação
# solicitada. 
válido = True

n1 = float(input("Primeiro valor: "))
n2 = float(input("Segundo valor: "))

print()
print("Operações válidas: soma(+) | subtração (-) | multiplicação (*) | divisão (/)")
operação = input("Escolha a operação: ")

if operação == 'soma' or operação == '+':
    resultado = n1 + n2
    operação = '+'
elif operação == 'subtração' or operação == '-':
    resultado = n1 - n2
    operação = '-'
elif operação == 'multiplicação' or operação == '*' :
    resultado = n1 * n2
    operação = '*'
elif operação == 'divisão' or operação == '/':
    if n2 == 0:
        válido = False
    else: 
        resultado = n1 / n2
        operação = '/'
else:
    válido = False
if not válido:
    if (operação == 'divisão' or operação == '/') and n2 == 0:
        print("Não é possível realiza divisão por zero (0)!")
    else:
        print(f"OPERAÇÃO '{operação}' INVÁLIDA, TENTE NOVAMENTE")
else:
    print(f"Resultado de {n1:.2f} {operação} {n2:.2f} é: {resultado:.2f}")
