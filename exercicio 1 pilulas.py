
import math
import random
import datetime
import statistics
import locale

locale.setlocale(locale.LC_ALL, 'pt_BR.UTF-8')

# -------------------------------
# CONFIGURAÇÃO DO INVESTIMENTO
# -------------------------------

capital_inicial = 10000
taxa_cdb = 0.13
taxa_lci = 0.115
taxa_poupanca = 0.07
taxa_fii_media = 0.12
risco_fii = 0.05

anos = 10

data_inicio = datetime.date.today()
data_final = data_inicio.replace(year=data_inicio.year + anos)

# -------------------------------
# JUROS COMPOSTOS
# -------------------------------

cdb = capital_inicial * math.pow((1 + taxa_cdb), anos)
lci = capital_inicial * math.pow((1 + taxa_lci), anos)
poupanca = capital_inicial * math.pow((1 + taxa_poupanca), anos)

# -------------------------------
# SIMULAÇÃO DE RISCO (FII)
# -------------------------------

retorno_fii = taxa_fii_media + random.uniform(-risco_fii, risco_fii)
fii = capital_inicial * math.pow((1 + retorno_fii), anos)

# -------------------------------
# LISTA DE RESULTADOS
# -------------------------------

valores = [cdb, lci, poupanca, fii]

# -------------------------------
# INDICADORES ESTATÍSTICOS
# -------------------------------

media = statistics.mean(valores)
mediana = statistics.median(valores)
desvio = statistics.stdev(valores)

# -------------------------------
# FORMATAÇÃO BRASILEIRA
# -------------------------------

cdb_fmt = locale.currency(cdb, grouping=True)
lci_fmt = locale.currency(lci, grouping=True)
poupanca_fmt = locale.currency(poupanca, grouping=True)
fii_fmt = locale.currency(fii, grouping=True)

media_fmt = locale.currency(media, grouping=True)
mediana_fmt = locale.currency(mediana, grouping=True)
desvio_fmt = locale.currency(desvio, grouping=True)

# -------------------------------
# RELATÓRIO
# -------------------------------

relatorio = f"""
========================================
SIMULADOR DE INVESTIMENTOS
========================================

Capital inicial: {locale.currency(capital_inicial, grouping=True)}

Período da simulação
Início: {data_inicio}
Final : {data_final}
Horizonte: {anos} anos

----------------------------------------
RESULTADOS
----------------------------------------

CDB       : {cdb_fmt}
LCI / LCA : {lci_fmt}
Poupança  : {poupanca_fmt}
FII (risco simulado) : {fii_fmt}

----------------------------------------
INDICADORES ESTATÍSTICOS
----------------------------------------

Valor médio     : {media_fmt}
Mediana         : {mediana_fmt}
Desvio padrão   : {desvio_fmt}

----------------------------------------
Observação:
FII possui simulação de volatilidade
utilizando distribuição aleatória.
----------------------------------------
"""

print(relatorio)