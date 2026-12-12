# Exercercício 4.15) Reescreva o programa a seguir com if-elif-else.

# hora = int(input("Digite a hora atual: "))

# if hora < 12:
    # print("Bom dia!")
# if hora >= 12 and hora <= 18:
    # print("Boa tarde!")
# if hora > 18:
    # print("Boa noite!")

hora = int (input("Digite a hora atual: "))

valido = True

if hora < 0 or hora > 23:
    valido = False

if valido:
    if hora < 12:
        print("Bom dia!")
    elif hora <= 18:
        print("Boa tarde!")
    else:
        print("Boa noite!")
else:
    print("\nErro, a hora deve estar entre 0 e 23!")
    
