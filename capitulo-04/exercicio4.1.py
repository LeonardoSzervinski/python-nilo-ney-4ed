# Exercício 4.1) Analise o programa 4.1 e responda o que acontece se o primeiro e o segundo valor forem iguais.
# Explique.

# Nenhum dos blocos do if será executado, pois as duas condições usam o operador
# relacional (>), que só retorna True quando um valor é estritamente maior que o outro.
# Como os valores são iguais, as duas condições retornam False e o programa não exibe
# nenhuma mensagem. Para tratar esse caso, seria preciso usar o operador (==) ou (>=).
