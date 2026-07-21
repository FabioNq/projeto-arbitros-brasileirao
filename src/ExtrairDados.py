#%%
import pandas as pd 
import sys
import requests
import time




#%%

#Funcao para buscar os dados e concatenar em um dataframe.
def buscaDadosArbitros(ano:int):
    ano_inicial = ano
    s = [96361,104349,122072,131709,142460,154298,162047,172507,184443,194851,210277]
    df_dados_arbitros = pd.DataFrame(columns=['Árbitro','J','A','2A','VE','ano'])
    
    for i in range(len(s)):
    
        url = f'https://www.ogol.com.br/edicao/campeonato-brasileiro-{ano}/{s[i]}/estatisticas?v=at4&o=j&sc=0&v1=a&v2=t&v3=4&pais=0&pos=0&id_equipa=0'
        headers = {'User-Agent': 'Mozilla/5.0'}

        resposta = requests.get(url, headers=headers)
        
        if(s[i] == 131709):
            ano += 1
            continue;
        else:
            df = pd.read_html(resposta.text)[0][['Árbitro',	'J','A','2A','VE']]
    
            df['ano'] = ano
    
            ano += 1    

            df_dados_arbitros = pd.concat([df_dados_arbitros,df],join='inner',ignore_index=True)
    
            time.sleep(10)
        print(ano)
    df_dados_arbitros.to_excel(f'dados_arbitros_{ano_inicial}_2026.xlsx',index=False)

    

#%%
buscaDadosArbitros(2016)


