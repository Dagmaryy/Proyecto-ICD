import pandas as pd
import os

def generar_datos_apilados():
    base = 'data/final/JSON/'
    archivos = {
        'Eléctricas': 'motos_electricas_300_enriquecido.json',
        'Combustión': 'motos_combustion_300_enriquecido.json',
        'Bicicletas': 'bicis_300_enriquecido.json',
        'Patinetes': 'patinetes_300_enriquecido.json'
    }
    dfs = []
    for tipo, arch in archivos.items():
        df = pd.read_json(os.path.join(base, arch))
        df['tipo_vehiculo'] = tipo
        dfs.append(df[['marca', 'tipo_vehiculo']])

    df_total = pd.concat(dfs, ignore_index=True).dropna(subset=['marca'])

    # Normalizar la marca antes de contar: la misma marca aparecía partida por
    # capitalización ('CHALLENGER'/'Challenger', 'KATZU'/'Katzu', 'HALCÓN'/'Halcón').
    # Se agrupa por minúsculas (sin tocar los acentos: 'Halcon' y 'Halcón' son
    # marcas distintas) y se muestra en formato título cuando había variantes.
    df_total['marca'] = df_total['marca'].astype(str).str.strip()
    df_total['marca_key'] = df_total['marca'].str.lower()
    canon = {}
    for key, grp in df_total.groupby('marca_key'):
        variantes = grp['marca'].unique()
        canon[key] = variantes[0] if len(variantes) == 1 else key.capitalize()
    df_total['marca'] = df_total['marca_key'].map(canon)

    # Crosstab (Matriz de marcas por categoría)
    tabla = pd.crosstab(df_total['marca'], df_total['tipo_vehiculo'])
    tabla['Total'] = tabla.sum(axis=1)
    tabla = tabla.sort_values(by=['Total', 'marca'], ascending=[False, True]).head(15).reset_index()

    ruta_salida = 'data/final/CSV/11_marcas_apiladas.csv'
    tabla.to_csv(ruta_salida, index=False, encoding='utf-8-sig')
    print("✅ CSV para el gráfico de barras apiladas guardado.")

if __name__ == "__main__":
    generar_datos_apilados()
