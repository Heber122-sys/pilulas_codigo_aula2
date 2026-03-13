import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, '')

# ENTRADAS

capital = float(input("Capital inicial (R$): "))
aporte = float(input("Aporte mensal (R$): "))
meses = int(input("Prazo (meses): "))
cdi_anual = float(input("CDI anual (%): ")) / 100
perc_cdb = float(input("Percentual CDI CDB (%): ")) / 100
perc_lci = float(input("Percentual CDI LCI (%): ")) / 100
fii_mes = float(input("Rentabilidade mensal FII (%): ")) / 100
meta = float(input("Meta financeira (R$): "))


# CDI mensal
cdi_mensal = (1 + cdi_anual) ** (1/12) - 1


# total investido
total = capital + (aporte * meses)


# taxas
taxa_cdb = cdi_mensal * perc_cdb
taxa_lci = cdi_mensal * perc_lci


# CDB
cdb_bruto = capital * (1 + taxa_cdb) ** meses
cdb_bruto = cdb_bruto + aporte * (((1 + taxa_cdb) ** meses - 1) / taxa_cdb)

lucro = cdb_bruto - total
imposto = lucro * 0.15
cdb = cdb_bruto - imposto


# LCI/LCA
lci = capital * (1 + taxa_lci) ** meses
lci = lci + aporte * (((1 + taxa_lci) ** meses - 1) / taxa_lci)


# Poupança
taxa_poup = 0.005

poup = capital * (1 + taxa_poup) ** meses
poup = poup + aporte * (((1 + taxa_poup) ** meses - 1) / taxa_poup)


# FII
base = capital * (1 + fii_mes) ** meses
base = base + aporte * (((1 + fii_mes) ** meses - 1) / fii_mes)

fii1 = base * (1 + random.uniform(-0.03,0.03))
fii2 = base * (1 + random.uniform(-0.03,0.03))
fii3 = base * (1 + random.uniform(-0.03,0.03))
fii4 = base * (1 + random.uniform(-0.03,0.03))
fii5 = base * (1 + random.uniform(-0.03,0.03))

lista = [fii1,fii2,fii3,fii4,fii5]

media = statistics.mean(lista)
mediana = statistics.median(lista)
desvio = statistics.stdev(lista)


# datas
hoje = datetime.date.today()
resgate = hoje + datetime.timedelta(days=meses*30)


# meta
meta_ok = media >= meta


# gráficos
graf_cdb = "█" * int(cdb/1000)
graf_lci = "█" * int(lci/1000)
graf_poup = "█" * int(poup/1000)
graf_fii = "█" * int(media/1000)


# RELATÓRIO

print("\n----------------------------------")
print("PyInvest - Simulador de Investimentos")
print("----------------------------------")

print("\nData da simulação:", hoje)
print("Data estimada de resgate:", resgate)

print("\nTotal investido:", locale.currency(total, grouping=True))

print("\nRESULTADOS\n")

print("CDB:", locale.currency(cdb, grouping=True))
print(graf_cdb)

print("\nLCI/LCA:", locale.currency(lci, grouping=True))
print(graf_lci)

print("\nPoupança:", locale.currency(poup, grouping=True))
print(graf_poup)

print("\nFII (média):", locale.currency(media, grouping=True))
print(graf_fii)

print("\n--- ESTATÍSTICAS ---")

print("Média:", locale.currency(media, grouping=True))
print("Mediana:", locale.currency(mediana, grouping=True))
print("Desvio padrão:", locale.currency(desvio, grouping=True))

print("\nMeta atingida:", meta_ok)

print("----------------------------------")