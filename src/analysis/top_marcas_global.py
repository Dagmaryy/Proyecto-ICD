import pandas as pd
import os
import unicodedata


def _sin_acentos(s):
    """Quita los diacríticos (NFD + eliminar marcas combinantes)."""
    s = unicodedata.normalize('NFD', str(s))
    return ''.join(c for c in s if unicodedata.category(c) != 'Mn')


def _marca_key(m):
    """Clave de agrupación: sin acentos, sin espacios extra, en minúsculas."""
    return _sin_acentos(str(m).strip()).lower()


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
    # capitalización ('CHALLENGER'/'Challenger', 'KATZU'/'Katzu') y por acentos
    # ('Halcon'/'Halcón' se contaban por separado: 18 + 14 en vez de 32).
    # Se agrupa por la clave sin acentos y en minúsculas; la grafía que se
    # muestra es la única variante si solo hay una, y si hay varias se prefiere
    # la variante con acento más frecuente en formato título ('Halcón'), o la
    # clave capitalizada cuando ninguna variante lleva acento ('Challenger').
    df_total = df_total.dropna(subset=['marca']).copy()
    df_total['marca'] = df_total['marca'].astype(str).str.strip()
    df_total['marca_key'] = df_total['marca'].map(_marca_key)
    canon = {}
    for key, grp in df_total.groupby('marca_key'):
        variantes = grp['marca'].unique()
        if len(variantes) == 1:
            canon[key] = variantes[0]
        else:
            con_acento = [v for v in variantes if _sin_acentos(v) != v]
            if con_acento:
                mejor = max(con_acento, key=lambda v: grp['marca'].eq(v).sum())
                canon[key] = mejor.capitalize()
            else:
                canon[key] = key.capitalize()
    df_total['marca'] = df_total['marca_key'].map(canon)
    marcas_globales = df_total.groupby('marca').size().reset_index(name='total_anuncios')
    top_global = marcas_globales.sort_values(by=['total_anuncios', 'marca'], ascending=[False, True]).head(15)

    top_global.to_csv(os.path.join(base_csv, '8_top_marcas_global.csv'), index=False, encoding='utf-8-sig')
    print("✅ CSV del Top 15 global guardado.")

if __name__ == "__main__":
    generar_top_global()
