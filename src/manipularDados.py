#%%
import pandas as pd



#%%

df = pd.read_csv("Dados Juizes_futebol_2015-2026 - Juizes_geral_2015-2026.csv",decimal=',')
df

#%%
#
df
#%%
#Deletar nulos 
df_agrupado_juizAno = df.groupby('Referee').agg(
    total_jogos=('Apps','sum'),
    media_jogos=('Apps','mean'),             
    mediana_jogos=('Apps','median'),
    desvio_padrao=('Apps','std'),
)
#%%
df_agrupado_juizAno 


#%%
df_agrupado_juizAno.sort_values(by='total_jogos', ascending=False)


#%%
#métricas consolidadas geral de 2015 até 2026 
