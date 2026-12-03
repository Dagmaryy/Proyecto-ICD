import pandas as pd
import os

def generar_top_global():
    base_json = 'data/final/JSON/'
    base_csv = 'data/final/CSV/'
    
    archivos = {
        'Eléctricas': 'motos_electricas_300_enriquecido.json',
        'Combustión': 'motos_combustion_300_enriquecido.json',
        'Bicicletas': 'bicis_300_enriquecido.json',
        'Patinetes': 'patinetes_300_enriquecido.json'
    }
    
    dfs = []
    for tipo, arch in archivos.items():
        df = pd.read_json(os.path.join(base_json, arch))
        df['tipo_vehiculo'] = tipo
        dfs.append(df[['marca', 'tipo_vehiculo']])

    df_total = pd.concat(dfs, ignore_index=True)
    # Normalizar la marca antes de contar: la misma marca aparecía partida por
    # capitalización ('CHALLENGER'/'Challenger', 'KATZU'/'Katzu', 'HALCÓN'/'Halcón').
    # Se agrupa por minúsculas (sin tocar los acentos: 'Halcon' y 'Halcón' son
    # marcas distintas) y se muestra en formato título cuando había variantes.
    df_total = df_total.dropna(subset=['marca']).copy()
    df_total['marca'] = df_total['marca'].astype(str).str.strip()
    df_total['marca_key'] = df_total['marca'].str.lower()
    canon = {}
    for key, grp in df_total.groupby('marca_key'):
        variantes = grp['marca'].unique()
        canon[key] = variantes[0] if len(variantes) == 1 else key.capitalize()
    df_total['marca'] = df_total['marca_key'].map(canon)
    marcas_globales = df_total.groupby('marca').size().reset_index(name='total_anuncios')
    top_global = marcas_globales.sort_values(by=['total_anuncios', 'marca'], ascending=[False, True]).head(15)
    
    top_global.to_csv(os.path.join(base_csv, '8_top_marcas_global.csv'), index=False, encoding='utf-8-sig')
    print("✅ CSV del Top 15 global guardado.")

if __name__ == "__main__":
    generar_top_global()
