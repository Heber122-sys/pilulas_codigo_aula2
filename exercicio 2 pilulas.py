import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, '')

# -----------------------------
# ENTRADAS
# -----------------------------

capital_inicial = float(input("Capital inicial (R$): "))
aporte_mensal = float(input("Aporte mensal (R$): "))
meses = float(input("Prazo do investimento (meses): "))
cdi_anual = float(input("CDI anual (%): ")) / 100
perc_cdb = float(input("Percentual do CDI no CDB (%): ")) / 100
perc_lci = float(input("Percentual do CDI na LCI/LCA (%): ")) / 100
rent_fii = float(input("Rentabilidade mensal do FII (%): ")) / 100
meta = float(input("Meta financeira desejada (R$): "))

# -----------------------------
# CDI MENSAL (COMPOSTO)
# -----------------------------

cdi_mensal = (1 + cdi_anual) ** (1/12) - 1

# -----------------------------
# TOTAL INVESTIDO
# -----------------------------

total_investido = capital_inicial + (aporte_mensal * meses)

# -----------------------------
# TAXAS
# -----------------------------

taxa_cdb = cdi_mensal * perc_cdb
taxa_lci = cdi_mensal * perc_lci

# -----------------------------
# JUROS COMPOSTOS COM APORTES
# -----------------------------

montante_cdb = capital_inicial * (1 + taxa_cdb) ** meses + aporte_mensal * (((1 + taxa_cdb) ** meses - 1) / taxa_cdb)

montante_lci = capital_inicial * (1 + taxa_lci) ** meses + aporte_mensal * (((1 + taxa_lci) ** meses - 1) / taxa_lci)

taxa_poupanca = 0.005

montante_poupanca = capital_inicial * (1 + taxa_poupanca) ** meses + aporte_mensal * (((1 + taxa_poupanca) ** meses - 1) / taxa_poupanca)

# -----------------------------
# FII COM RISCO
# -----------------------------

volatilidade = random.uniform(-0.02, 0.02)
taxa_fii = rent_fii + volatilidade

montante_fii = capital_inicial * (1 + taxa_fii) ** meses + aporte_mensal * (((1 + taxa_fii) ** meses - 1) / taxa_fii)

# -----------------------------
# IMPOSTO CDB
# -----------------------------

lucro_cdb = montante_cdb - total_investido
imposto_cdb = lucro_cdb * 0.15
cdb_liquido = montante_cdb - imposto_cdb

# -----------------------------
# ESTATÍSTICAS
# -----------------------------

valores = [cdb_liquido, montante_lci, montante_poupanca, montante_fii]

media = statistics.mean(valores)
mediana = statistics.median(valores)
desvio = statistics.stdev(valores)

# -----------------------------
# DATA
# -----------------------------

inicio = datetime.date.today()
fim = inicio + datetime.timedelta(days=meses * 30)

# -----------------------------
# RELATÓRIO
# -----------------------------

relatorio = f"""
========================================
SIMULADOR DE INVESTIMENTOS
========================================

Data da simulação: {inicio}

Capital inicial: {capital_inicial}
Aporte mensal: {aporte_mensal}
Total investido: {total_investido}

Meta financeira: {meta}

----------------------------------------

RESULTADOS

CDB (líquido): {cdb_liquido}
LCI/LCA: {montante_lci}
Poupança: {montante_poupanca}
FII (simulado): {montante_fii}

----------------------------------------

ANÁLISE ESTATÍSTICA

Média: {media}
Mediana: {mediana}
Desvio padrão: {desvio}

========================================
"""

print(relatorio)