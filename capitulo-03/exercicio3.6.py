# Exercício 3.6) Escreva uma expressão que será utilizada para decidir se um aluno foi ou não aprovado. Para ser
# aprovado todas as médias do aluno devem ser maiores ou iguais a 7. Considere que o aluno cursa apenas três ma-
# térias, e que a nota de cada uma está armazenada nas seguintes variáveis: matéria1, matéria2 e matéria3.

matéria1 = 7
matéria2 = 8
matéria3 = 7.75

média = 7

foi_aprovado = matéria1 >= média and matéria2 >= média and matéria3 >= média
print(foi_aprovado)
