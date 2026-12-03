# Scripts del proyecto

Trazabilidad de los scripts de análisis. Todos se ejecutan desde la raíz del proyecto con el venv activado.

## Extracción y limpieza

| Script | Qué hace | Entrada | Salida |
|---|---|---|---|
| `src/scrapers/revolico.py` | Scraper base de Revolico | HTML en `data/raw/web/revolico/` | JSONs en `data/processed/` |
| `src/scrapers/moto_electrica.py` | Scraper de motos eléctricas | Listados HTML | `motos_electricas_300.json` |
| `src/scrapers/moto_combustion.py` | Scraper de motos de combustión | Listados HTML | `motos_combustion_300.json` |
| `src/scrapers/bici.py` | Scraper de bicicletas | Listados HTML | `bicis_300.json` |
| `src/scrapers/patinete.py` | Scraper de patinetes | Listados HTML | `patinetes_300.json` |
| `src/scripts/enriquecer_masivo.py` | Enriquecimiento con regex sobre campos nulos | JSONs de 300 | `*_enriquecido.json` |

## Análisis de anuncios

| Script | Qué hace | Salida |
|---|---|---|
| `src/analysis/generar_csvs.py` | Genera los CSV 1 y 2 (precios por tipo, mapa por municipio) | `data/final/CSV/1_barras_precio_tipo.csv`, `data/final/CSV/2_mapa_municipios.csv` |
| `src/analysis/generar_datos_mapa.py` | Agrega los 1,200 anuncios por municipio | `data/final/CSV/datos_mapa_habana.csv` |
| `src/analysis/clustering.py` | K-Means de motos eléctricas | `clustering_motos.json` |
| `src/analysis/clustering_combustion.py` | K-Means de motos de combustión | stats en consola |
| `src/analysis/clustering_multiple.py` | K-Means global de las 4 categorías | stats en consola |
| `src/analysis/validar_clustering.py` | Silhouette y ANOVA de los clústeres | stats en consola |
| `src/analysis/analisis_vendedores.py` | Índice de Gini y concentración de vendedores | stats en consola |
| `src/analysis/analisis_cilindradas.py` | Distribución de cilindradas | stats en consola |
| `src/analysis/analisis_papeles.py` | Cobertura de papeles y garantías | stats en consola |
| `src/analysis/analisis_tecnico_verticales.py` | Costo por vatio y por km | stats en consola |
| `src/analysis/analisis_avanzado.py` | Análisis general de la oferta | stats en consola |
| `src/analysis/marcas_apiladas.py` | Crosstab de marcas por categoría (CSV 11) | `data/final/CSV/11_marcas_apiladas.csv` |
| `src/analysis/top_marcas_global.py` | Top 15 global de marcas (CSV 8) | `data/final/CSV/8_top_marcas_global.csv` |
| `src/analysis/top_marcas_por_categoria.py` | Top 5 por categoría con empates (CSV 9) | `data/final/CSV/9_top_marcas_por_categoria.csv` |
| `src/analysis/entrenar_modelo_electricas.py` | Random Forest de precio (eléctricas) | stats en consola |
| `src/analysis/grafico_dispersion.py` | Dispersión precio vs autonomía (eléctricas) | `reports/plots/12_dispersion.html` |
| `src/analysis/analisis_entrevistas.py` | Análisis de las 30 entrevistas | stats en consola |
| `src/analysis/auditoria_datos.py` | Auditoría de calidad de los datos | stats en consola |

> Nota: los scripts de marcas (`marcas_apiladas.py`, `top_marcas_global.py`,
> `top_marcas_por_categoria.py`) y `entrenar_modelo_electricas.py` normalizan
> la marca sin acentos (NFD + minúsculas); la grafía mostrada mantiene el
> acento en formato título (ej. `Halcón`).

## Análisis de entrevistas

| Script | Qué hace | Salida |
|---|---|---|
> Nota: `normalizar_entrevistas.py` está en cuarentena y no se versiona por su riesgo de corromper datos del pipeline.
| `src/analysis/tabulacion_entrevistas.py` | Tabula los 11 campos del JSON y exporta CSVs | `data/final/CSV/entrevistas_*.csv` |

## Generación de gráficos

| Script | Qué hace | Salida |
|---|---|---|
| `src/analysis/graficos_finales.py` | Genera los 10 gráficos del informe en HTML interactivo | `reports/plots/*.html` y `*.png` |

## Procedencia de los CSV de `data/final/CSV/`

Verificado el 2026-12-02 re-ejecutando las agregaciones sobre los 4 JSON
enriquecidos de `data/final/JSON/` (300 anuncios por categoría). Salvo que se
indique lo contrario, los archivos se escriben con pandas `to_csv`
(`utf-8-sig`, saltos `\n`).

| CSV | Contenido | Entradas | Generador en el repo | ¿Reproduce byte a byte? |
|---|---|---|---|---|
| `1_barras_precio_tipo.csv` | Mediana, media y n de precio por tipo | 4 JSON | `generar_csvs.py` | Sí |
| `2_mapa_municipios.csv` | Mediana y n de precio por municipio | 4 JSON | `generar_csvs.py` | Sí |
| `3_dona_transporte.csv` | Conteo por tipo × transporte incluido | 4 JSON | Ninguno | Sí (`groupby(['tipo_vehiculo', 'transporte_incluido']).size()`) |
| `4_barras_marcas.csv` | Top 10 de marcas eléctricas + empates en el corte, con mediana de precio; orden por cantidad desc. y mediana desc. | `motos_electricas_300_enriquecido.json` | Ninguno | Sí (normalización: minúsculas, grafía con `.capitalize()`) |
| `5_barras_rango_potencia.csv` | Rangos de potencia `<1000W`, `1000W-2000W`, `2000W-3000W`, `>3000W` con mediana y n | `motos_electricas_300_enriquecido.json` (`motor_w` declarado, n=235) | Ninguno | Sí (`pd.cut` con extremos 0/1000/2000/3000/∞, `right=True`) |
| `6_dona_papeles.csv` | Conteo por tipo × papeles | 4 JSON | Ninguno (lo lee `graficos_finales.py` para el gráfico de papeles) | Sí (nulos rellenados con `'No especificado'` antes de agrupar) |
| `7_top_marcas_todas.csv` | Top 5 de marcas por categoría | 4 JSON | Ninguno | Casi: todos los conteos coinciden salvo el orden de un empate (Topmaq / PORTOBELLO, 5 anuncios en bicis). Ojo: usa la marca **cruda, sin normalizar** — por eso KATZU sale 13 (no 14), MIDHA 16 (no 18) y Caroma 13 (no 17), y Halcón no aparece (partido en 8 + 6). |
| `9_top_marcas_por_categoria.csv` | Top 5 por categoría + empates en el corte | 4 JSON | `top_marcas_por_categoria.py` | Sí |
| `10_matriz_precios_marcas.csv` | Mediana de precio por marca (filas) × categoría (columnas), top 10 global | 4 JSON | Ninguno | Sí (marca **cruda**: por eso la celda Mountain/Combustión sale vacía — el único anuncio es `MOUNTAIN`, $557 — y el archivo usa saltos `\r\n` y sin BOM, estilo Excel) |
| `datos_mapa_habana.csv` | Total de anuncios y mediana por municipio (15 municipios) | 4 JSON | `generar_datos_mapa.py` | Generador documentado (no se re-ejecutó byte a byte aquí) |

> Los CSV 3, 4, 5, 7 y 10 no los escribe ningún script del repo ni los lee
> ningún script, el informe o la web: son intermedios cuya agregación está
> documentada arriba y es reproducible desde los JSON. Si se regeneran, hay
> que crear los scripts o documentar el cambio aquí.

## Cómo reproducir el pipeline completo

```bash
# 1. Activar entorno
source venv/bin/activate

# 2. Regenerar CSVs de anuncios (si es necesario)
python src/analysis/generar_csvs.py
python src/analysis/generar_datos_mapa.py
python src/analysis/top_marcas_por_categoria.py

# 3. Regenerar CSVs de entrevistas (si es necesario)
python src/analysis/tabulacion_entrevistas.py

# 4. Generar todos los gráficos
python src/analysis/graficos_finales.py

## Nota sobre regeneración de gráficos

`src/analysis/graficos_finales.py` y `src/analysis/grafico_dispersion.py` generan
HTML con UUIDs aleatorios internos de Plotly. Regenerarlos produce diffs cosméticos
en `reports/plots/*.html` aunque el gráfico sea idéntico. Los HTML commiteados son
la versión de referencia; regenerar solo si cambian los datos.
