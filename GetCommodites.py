import yfinance as yf
from datetime import datetime
import pandas as pd

#Coleta último valor da Prata, Ouro e Petróleo
def GetCommodites() -> pd.DataFrame:

    dfs = []
    tickers = ['GC=F','SI=F','CL=F']

    for ticker in tickers:
        dat = yf.Ticker(ticker=ticker)
        df = dat.history(period='1d', interval = '1m')[['Close']].tail(1)
        df = df.rename(columns={"Close" : "preco"})
        df["ativo"] = ticker
        df["moeda"] = "USD"
        df["horario_coleta"] = datetime.now()

        dfs.append(df)
    

    df =  pd.concat(dfs, ignore_index=True)   
    df = df[["horario_coleta","ativo", "moeda", "preco"]]
    return df


print(GetCommodites())