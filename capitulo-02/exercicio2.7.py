# Exercício 2.7) Usando as propriedades da divisão e da multiplicação, tente entender
# como estes resultado são iguais:
PESO_TESTES = 20
PESO_TRABALHOS = 30
PESO_PROVAS = 50

nota_testes = 6
nota_trabalhos = 8
nota_prova = 7

divisor = PESO_TESTES + PESO_TRABALHOS + PESO_PROVAS

media_ponderada = ((PESO_TESTES * nota_testes) + (PESO_TRABALHOS * nota_trabalhos) + (PESO_PROVAS * nota_prova)) / divisor

print(f"Sua média ponderada é : {media_ponderada:.1f}")

# Poderiamos fazer essa operação, convertendo as constantes para decimal:
# TESTES = 20 / 100 = 0.20
# TRABALHOS = 30 / 100 = 0.30
# PROVA = 50 / 100 = 0.50
# Depois multiplicávamos pelas respectivas notas, somando uns aos outros 
# e por fim dividíamos por 1 (soma de 0.20 + 0.30 + 0.50 = 1)

