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
rent_fii = float(input("Rentabilidade mensal esperada do FII (%): ")) / 100
meta = float(input("Meta financeira (R$): "))

# -----------------------------
# CDI MENSAL (COMPOSTO)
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
# IMPOSTO CDB (15% sobre lucro)
# -----------------------------

lucro_cdb = cdb_bruto - total_investido
imposto = lucro_cdb * 0.15
cdb = cdb_bruto - imposto

# -----------------------------
# FII - SIMULAÇÃO ESTATÍSTICA
# -----------------------------

fii1 = (capital * (1 + taxa_fii) ** meses + aporte * (((1 + taxa_fii) ** meses - 1) / taxa_fii)) * (1 + random.uniform(-0.03, 0.03))
fii2 = (capital * (1 + taxa_fii) ** meses + aporte * (((1 + taxa_fii) ** meses - 1) / taxa_fii)) * (1 + random.uniform(-0.03, 0.03))
fii3 = (capital * (1 + taxa_fii) ** meses + aporte * (((1 + taxa_fii) ** meses - 1) / taxa_fii)) * (1 + random.uniform(-0.03, 0.03))
fii4 = (capital * (1 + taxa_fii) ** meses + aporte * (((1 + taxa_fii) ** meses - 1) / taxa_fii)) * (1 + random.uniform(-0.03, 0.03))
fii5 = (capital * (1 + taxa_fii) ** meses + aporte * (((1 + taxa_fii) ** meses - 1) / taxa_fii)) * (1 + random.uniform(-0.03, 0.03))

fii_lista = [fii1, fii2, fii3, fii4, fii5]

fii_media = statistics.mean(fii_lista)
fii_mediana = statistics.median(fii_lista)
fii_desvio = statistics.stdev(fii_lista)

# -----------------------------
# DATA DE RESGATE
# -----------------------------

hoje = datetime.date.today()
dias = meses * 30
resgate = hoje + datetime.timedelta(days=dias)

# -----------------------------
# RELATÓRIO
# -----------------------------

print("\n===============================")
print("SIMULADOR DE INVESTIMENTOS")
print("===============================")

print("\nCapital inicial:", locale.currency(capital, grouping=True))
print("Aporte mensal:", locale.currency(aporte, grouping=True))
print("Total investido:", locale.currency(total_investido, grouping=True))

print("\nData atual:", hoje)
print("Data estimada de resgate:", resgate)

print("\nRESULTADOS")
print("CDB:", locale.currency(cdb, grouping=True))
print("LCI/LCA:", locale.currency(lci, grouping=True))
print("Poupança:", locale.currency(poupanca, grouping=True))
print("FII (média estatística):", locale.currency(fii_media, grouping=True))

print("\nESTATÍSTICA FII")
print("Média:", locale.currency(fii_media, grouping=True))
print("Mediana:", locale.currency(fii_mediana, grouping=True))
print("Desvio padrão:", locale.currency(fii_desvio, grouping=True))

print("\nMeta financeira:", locale.currency(meta, grouping=True))

print("\n===============================")