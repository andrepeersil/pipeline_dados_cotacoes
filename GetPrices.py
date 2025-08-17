from GetBitcoin import GetBitcoin
from GetCommodites import GetCommodites
import pandas as pd
from time import sleep

df = pd.DataFrame(columns = ['horario_coleta','ativo', 'moeda', 'preco'])
try:
    df.to_csv('cotacoes.csv', mode="x")
except:
    pass

while True:
    comodites_price = GetCommodites()
    bitcoin_price = GetBitcoin()

    df = pd.concat([comodites_price,bitcoin_price])
    df.to_csv('cotacoes.csv', header=False, mode="a")

    sleep(10)



