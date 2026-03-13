import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, '')

# -----------------------------
# ENTRADAS
# -----------------------------

capital = float(input("Capital inicial (R$): "))
aporte = float(input("Aporte mensal (R$): "))
meses = float(input("Prazo (meses): "))
cdi_anual = float(input("CDI anual (%): ")) / 100
perc_cdb = float(input("Percentual do CDI no CDB (%): ")) / 100
perc_lci = float(input("Percentual do CDI na LCI/LCA (%): ")) / 100
rent_fii = float(input("Rentabilidade mensal do FII (%): ")) / 100
meta = float(input("Meta financeira desejada (R$): "))

# -----------------------------
# CDI MENSAL
# -----------------------------

cdi_mensal = (1 + cdi_anual) ** (1/12) - 1

# -----------------------------
# TOTAL INVESTIDO
# -----------------------------

total_investido = capital + (aporte * meses)

# -----------------------------
# TAXAS
# -----------------------------

taxa_cdb = cdi_mensal * perc_cdb
taxa_lci = cdi_mensal * perc_lci
taxa_poupanca = 0.005
taxa_fii = rent_fii

# -----------------------------
# JUROS COMPOSTOS
# -----------------------------

cdb_bruto = capital * (1 + taxa_cdb) ** meses + aporte * (((1 + taxa_cdb) ** meses - 1) / taxa_cdb)

lci = capital * (1 + taxa_lci) ** meses + aporte * (((1 + taxa_lci) ** meses - 1) / taxa_lci)

poupanca = capital * (1 + taxa_poupanca) ** meses + aporte * (((1 + taxa_poupanca) ** meses - 1) / taxa_poupanca)

# -----------------------------
# IMPOSTO CDB (15%)
# -----------------------------

lucro_cdb = cdb_bruto - total_investido
imposto = lucro_cdb * 0.15
cdb = cdb_bruto - imposto

# -----------------------------
# FII - 5 SIMULAÇÕES
# -----------------------------

base_fii = capital * (1 + taxa_fii) ** meses + aporte * (((1 + taxa_fii) ** meses - 1) / taxa_fii)

fii1 = base_fii * (1 + random.uniform(-0.03, 0.03))
fii2 = base_fii * (1 + random.uniform(-0.03, 0.03))
fii3 = base_fii * (1 + random.uniform(-0.03, 0.03))
fii4 = base_fii * (1 + random.uniform(-0.03, 0.03))
fii5 = base_fii * (1 + random.uniform(-0.03, 0.03))

fii_lista = [fii1, fii2, fii3, fii4, fii5]

fii_media = statistics.mean(fii_lista)
fii_mediana = statistics.median(fii_lista)
fii_desvio = statistics.stdev(fii_lista)

# -----------------------------
# DATA DE RESGATE
# -----------------------------

data_simulacao = datetime.date.today()
dias = meses * 30
data_resgate = data_simulacao + datetime.timedelta(days=dias)

# -----------------------------
# META
# -----------------------------

meta_atingida = fii_media >= meta

# -----------------------------
# GRÁFICO ASCII
# Cada █ = R$1000
# -----------------------------

graf_cdb = "█" * int(cdb / 1000)
graf_lci = "█" * int(lci / 1000)
graf_poup = "█" * int(poupanca / 1000)
graf_fii = "█" * int(fii_media / 1000)

# -----------------------------
# RELATÓRIO
# -----------------------------

print("\n==============================")
print("RELATÓRIO DE INVESTIMENTOS")
print("==============================")

print("Data da simulação:", data_simulacao)
print("Data estimada de resgate:", data_resgate)

print("\nTotal investido:", locale.currency(total_investido, grouping=True))

print("\nVALORES FINAIS")

print("CDB:", locale.currency(cdb, grouping=True))
print("LCI/LCA:", locale.currency(lci, grouping=True))
print("Poupança:", locale.currency(poupanca, grouping=True))
print("FII (média):", locale.currency(fii_media, grouping=True))

print("\nESTATÍSTICAS FII")

print("Média:", locale.currency(fii_media, grouping=True))
print("Mediana:", locale.currency(fii_mediana, grouping=True))
print("Desvio padrão:", locale.currency(fii_desvio, grouping=True))

print("\nMeta financeira atingida:", meta_atingida)

print("\nGRÁFICO COMPARATIVO (R$1000 por bloco)\n")

print("CDB     :", graf_cdb)
print("LCI/LCA :", graf_lci)
print("Poupança:", graf_poup)
print("FII     :", graf_fii)

print("\n==============================")