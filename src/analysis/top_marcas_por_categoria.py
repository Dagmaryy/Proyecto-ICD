"""
Genera 9_top_marcas_por_categoria.csv (Top 5 de marcas por tipo de vehículo,
incluyendo empates en el corte).

NUEVO (2026-12-02): este CSV no tenía script generador en el repo (la
auditoría final lo señaló como R1). La regla reconstruida a partir del CSV
actual es: por categoría, top 5 por cantidad incluyendo todos los empates
en el valor de corte, ordenado por cantidad descendente y marca ascendente.
Comprobado: con la normalización vieja (solo minúsculas) reproduce el CSV
actual byte a byte.

La normalización es insensible a acentos (NFD + quitar diacríticos +
minúsculas): 'Halcon'/'Halcón' se cuentan como una sola marca (32 global,
19 en combustión), no como dos.
"""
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


def generar_top_por_categoria():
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

    df_total = pd.concat(dfs, ignore_index=True).dropna(subset=['marca'])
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

    conteo = df_total.groupby(['tipo_vehiculo', 'marca']).size().reset_index(name='cantidad')

    # Top 5 por categoría, incluyendo empates en el valor de corte
    filas = []
    for tipo, g in conteo.groupby('tipo_vehiculo'):
        g = g.sort_values(by=['cantidad', 'marca'], ascending=[False, True])
        corte = g.iloc[4]['cantidad']
        filas.append(g[g['cantidad'] >= corte])
    top = pd.concat(filas).sort_values(
        by=['tipo_vehiculo', 'cantidad', 'marca'], ascending=[True, False, True])

    top.to_csv(os.path.join(base_csv, '9_top_marcas_por_categoria.csv'),
               index=False, encoding='utf-8-sig')
    print("✅ CSV del Top 5 de marcas por categoría guardado.")


if __name__ == "__main__":
    generar_top_por_categoria()
