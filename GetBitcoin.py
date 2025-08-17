import requests
from datetime import datetime
import pandas as pd

url = 'https://api.coinbase.com/v2/prices/spot'

#Coleta último valor da PBitcoin
def GetBitcoin():
    response = requests.get(url)
    data = response.json()

    preco = float(data['data']['amount'])
    ativo = data['data']['base']
    currency = data['data']['currency'] 
    horario = datetime.now()

    df = pd.DataFrame([{
        'ativo' : ativo,
        'preco' : preco,
        'moeda' : currency,
        'horario_coleta' : horario
    }])
    df = df[['horario_coleta','ativo', 'moeda', 'preco']]
    return df