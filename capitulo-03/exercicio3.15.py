# Exercício 3.15) Escreva um programa para calcular a redução do tempo de vida de um fumante. Pergunte a quanti-
# dade de cigarros fumados por dia e quantos anos ele já fumou. Considere que um fumante perde 10 minutos de vida
# a cada cigarro, e calculete quantos dias de vida um fumante perderá. Exiba o total em dias.

PERDE_10_MIN_VIDA = 10
MINUTOS_POR_DIA = 1440

cigarros_fumados_por_dia = int(input("Cigarros fumado(s): "))
anos_fumando = int(input("Ano(s) fumando: "))
minutos_para_dia = PERDE_10_MIN_VIDA * MINUTOS_POR_DIA

perdi_dias_de_vida = cigarros_fumados_por_dia * (anos_fumando * 365) * PERDE_10_MIN_VIDA / MINUTOS_POR_DIA

print(f"Você perdeu {perdi_dias_de_vida:.1f} dia(s) de vida.")

