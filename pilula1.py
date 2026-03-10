import math
#leituras
assinantes = int(input('digite a quantidade de assinantes:'))
mensalidade = float(input('digite o valor da mensalidade:'))
taxa = float(input('digite a taxa de crescimento mensal %:'))/100
meses = int(input('digite a quantidade de meses da projeção:'))
#processamneto
assinantes_finais = assinantes * math.pow((1 + taxa), meses)
receitas_final = assinantes_finais * mensalidade
#saida
print(f'Assinantes estimados: {assinantes_finais:.0f}')
print(f'Receitas estimadas: R$ {receitas_final:.2f}')