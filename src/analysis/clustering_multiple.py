"""Clustering global por precio y (antes) variante de combustión.

La variante de combustión con kilometraje se eliminó: el script canónico
de combustión es clustering_combustion.py (precio+cilindrada, n=272,
Silhouette 0.575). La variante con kilometraje usaba n=20 y dejaba un
clúster de 1 solo anuncio por el atípico de 240,280 km.
"""

import pandas as pd
import os
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score

def clustering_global():
    print("\n\n=== CLUSTERING GLOBAL: TODAS LAS VERTICALES (POR PRECIO) ===")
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
        df['tipo'] = tipo
        dfs.append(df[['precio_usd', 'tipo']])
        
    df_total = pd.concat(dfs, ignore_index=True).dropna(subset=['precio_usd'])
    
    X = df_total[['precio_usd']]
    X_scaled = StandardScaler().fit_transform(X)
    kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
    df_total['cluster'] = kmeans.fit_predict(X_scaled)
    
    medias = df_total.groupby('cluster')['precio_usd'].mean().sort_values()
    etiquetas = ['Gama Baja', 'Gama Media', 'Gama Alta']
    
    for i, (cluster_id, media) in enumerate(medias.items()):
        subset = df_total[df_total['cluster'] == cluster_id]
        count = len(subset)
        print(f"\n{etiquetas[i]} ({count} anuncios):")
        print(f"  Precio Promedio: ${media:.0f} USD")
        
        # Mostrar la composición exacta de este clúster
        print("  Composición:")
        composicion = subset['tipo'].value_counts()
        for t, c in composicion.items():
            print(f"    - {t}: {c}")

    # Con una sola variable (precio), K-Means equivale a cortar la distribución
    # en tres tramos; se reporta el Silhouette para no sobredimensionar el hallazgo.
    sil_global = silhouette_score(X_scaled, df_total['cluster'])
    print(f"\nSilhouette Score (Global): {sil_global:.3f}")

if __name__ == "__main__":
    # Solo el clustering global: la variante de combustión con kilometraje se
    # eliminó de este archivo; el script canónico de combustión
    # (precio+cilindrada) es src/analysis/clustering_combustion.py.
    clustering_global()
