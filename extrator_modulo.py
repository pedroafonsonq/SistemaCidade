import pandas as pd
import pandas_gbq
from google.oauth2 import service_account
from datetime import datetime

# 1. Configuração e Credenciais
credenciais = service_account.Credentials.from_service_account_file('credenciais_bq.json')
projeto_gcp = credenciais.project_id
data_hoje = datetime.now().strftime("%Y-%m-%d")

# 2. CRIANDO AS PEÇAS DE LEGO (Módulos Independentes)

# Peça 1: Hospital
df_hospital = pd.DataFrame({
    'id_cidade': [1], 'data_ref': [data_hoje],
    'leitos_ativos': [150], 'ambulancias': [5]
})

# Peça 2: Escola
df_escola = pd.DataFrame({
    'id_cidade': [1], 'data_ref': [data_hoje],
    'alunos_matriculados': [1200], 'salas_aula': [30]
})

# Peça 3: Estrada
df_estrada = pd.DataFrame({
    'id_cidade': [1], 'data_ref': [data_hoje],
    'km_asfaltados': [350], 'buracos_registrados': [12]
})

# Peça 4: Ponte
df_ponte = pd.DataFrame({
    'id_cidade': [1], 'data_ref': [data_hoje],
    'capacidade_toneladas': [50], 'extensao_metros': [120]
})

# Peça 5: Casa (A peça que faltava no loop)
df_casa = pd.DataFrame({
    'id_cidade': [1], 'data_ref': [data_hoje],
    'habitantes': [4], 'energia_kwh': [150]
})

# 3. LISTA DE MÓDULOS PARA ENVIO (AQUI ESTÁ A CORREÇÃO)
modulos = [
    (df_hospital, 'hospital'),
    (df_escola, 'escola'),
    (df_estrada, 'estrada'),
    (df_ponte, 'ponte'),
    (df_casa, 'casa')
]

# 4. ENVIANDO PARA O BIGQUERY
for df, nome in modulos:
    tabela_destino = f'dataset_cidade.bronze_{nome}'
    pandas_gbq.to_gbq(df, tabela_destino, project_id=projeto_gcp, credentials=credenciais, if_exists='replace')
    print(f"✅ Módulo '{nome}' enviado com sucesso!")

print("\n🚀 TODAS AS 5 PEÇAS DE LEGO FORAM SALVAS NO BIGQUERY!")