#Precisamos de Estado, Região, Data, Programa, Quantidade, Status e Item
#'C:\\Users\\enzo.braz\\Documents\\AULA 01- ENZO GARCIA BRAZ ROCHA\\TRABALHO FINAL\\Scripts-Python\\Limpeza\\atividade_DistribuicaoCloroquinaOseltamivir_(TRABALHO_FINAL).csv')



import pandas as pd
import polars as pl
from pathlib import Path
# Caminho dinâmico para a pasta 'dados' e o arquivo 'tabela.csv'

##df = pl.read_csv("C:\\Users\\enzo.braz\\Documents\\AULA 01- ENZO GARCIA BRAZ ROCHA\\TRABALHO FINAL\\Scripts-Python\\Limpeza\\atividade_DistribuicaoCloroquinaOseltamivir_(TRABALHO_FINAL).csv", encoding="cp1252"
df = pd.read_csv(
    "Scripts-Python/Limpeza/atividade_DistribuicaoCloroquinaOseltamivir_(TRABALHO_FINAL).csv",
    encoding="cp1252",
    sep=";",        # Caso as colunas sejam separadas por ponto e vírgula
    decimal=",",    # Caso os números decimais usem vírgula (ex: 10,50)
)
