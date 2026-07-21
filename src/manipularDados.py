#%%
import pandas as pd


#%%

df = pd.read_excel("../dados/dados_arbitros_2016_2026.xlsx")
df

#%%
#verificacao Dataframe

df.info()

#%%
#Deletar nulos 
df=df.dropna(subset=['Árbitro'])


#%%
df.info()

