

# Análisis de Mercado de Vehículos Ligeros en La Habana

**Autora:** Dagmary Pérez Aguiar  
**Institución:** Universidad de La Habana  
**Asignatura:** Introducción a la Ciencia de Datos (ICD)  
**Curso:** 2026-2027  
**Fecha de entrega:** 6 de noviembre de 2026  
**Repositorio:** [github.com/Dagmaryy/Proyecto-ICD](https://github.com/Dagmaryy/Proyecto-ICD)

---

## Resumen Ejecutivo
Este estudio presenta un análisis integral del mercado de vehículos ligeros (motos eléctricas, de combustión, bicicletas y patinetes) en La Habana, abordando tanto la oferta del mercado informal como la percepción de los usuarios y el marco regulatorio vigente. Para ello, se empleó una metodología mixta que combinó el análisis masivo de anuncios clasificados, entrevistas en profundidad a usuarios y la revisión de fuentes normativas oficiales.
La evidencia empírica se apoya en 1,200 anuncios clasificados, 30 entrevistas en profundidad y 64 fuentes documentales.

Los hallazgos principales revelan un mercado fuertemente centralizado en los municipios de mayor densidad comercial de la capital, donde la oferta informal domina en volumen. Contra la creencia popular, el estudio sugiere que el mercado informal no ofrece precios más competitivos que el canal formal. Por el contrario, los compradores asumen un sobreprecio significativo, impulsados por la necesidad de inmediatez, la escasez de inventario en las tiendas estatales, la opacidad documental (el 62,7% de los anuncios no menciona papeles) y la brecha de garantías (15 días frente a 180 días en el canal formal). 

Asimismo, se identificó una profunda brecha entre la normativa estatal, que regula estrictamente los márgenes comerciales y establece incentivos fiscales para la movilidad eléctrica, y la realidad de un mercado informal caracterizado por la falta de garantías y la opacidad documental. Finalmente, el estudio concluye que la adopción masiva de vehículos eléctricos en La Habana no responde a una conciencia ecológica, sino a una estrategia de resiliencia y supervivencia económica de la población frente a la crisis del transporte público y el alto costo de los combustibles fósiles.

## 1. Introducción

### 1.1. Justificación y Objetivos
La movilidad urbana en Cuba atraviesa una de sus peores crisis, marcada por el déficit de transporte público y el encarecimiento de los combustibles fósiles. En este contexto, los vehículos ligeros (eléctricos y de combustión) han emergido como la principal solución de transporte para miles de habaneros. El objetivo general de este estudio es caracterizar la estructura de este mercado en La Habana. Los objetivos específicos son: (1) Analizar la oferta y los precios del mercado informal; (2) Identificar el perfil y las motivaciones del consumidor; y (3) Evaluar el impacto del marco regulatorio actual (Decreto 163/2026) en la dinámica del mercado.

### 1.2. Pipeline Técnico y Fases de Procesamiento
Para abordar esta problemática, se empleó una metodología mixta con tres fuentes de información (anuncios, entrevistas y fuentes normativas). Todo el procesamiento técnico se ejecutó en Python estructurado en cuatro fases principales:

*   **Fase 1 (Scraping en dos etapas):** Extracción automatizada mediante `httpx` y `BeautifulSoup`. El proceso constó de una fase de listado (capturando 148 páginas HTML de búsquedas) y una fase de detalle para extraer la información completa de los vehículos (350 detalles de motos y 532 de combustión). La fase de detalle documentada cubre solo motos; no hay fase de detalle documentada para bicicletas ni patinetes. Se implementó un sistema de caché local, reintentos automáticos, un límite ético de 150 peticiones por sesión y pausas de 3 segundos (60 segundos ante errores HTTP 429).
*   **Fase 2 (Limpieza de Datos):** A partir de un universo bruto de 3,558 anuncios en los listados (3,265 únicos tras deduplicar), se aplicó un riguroso filtro: deduplicación por título y tokens, normalización de moneda a USD, eliminación de valores atípicos (precios fuera del rango de $100 a $5,000), eliminación de ruido y agrupación en *buckets* de precios ($50). La clasificación descartó 1,965 anuncios; los 38 registros de `descartes.json` corresponden solo a la última limpieza. El pool clasificado final fue de 1,300 anuncios (538 motos, 613 bicis, 149 patinetes), del que se extrajo la muestra final de 1,200 anuncios (300 por categoría). Nota: el pool clasificado documentado de patinetes (149) es inferior a la muestra final de 300 patinetes; esta discrepancia queda pendiente de reconciliación en `data/processed/`.
*   **Fase 3 (Enriquecimiento con Regex):** Uso intensivo de expresiones regulares para extraer campos técnicos (motor, voltaje, amperaje, autonomía, peso, etc.) y de estado legal (papeles, factura) desde el texto libre de las descripciones. El enriquecimiento se aplicó exclusivamente sobre los campos nulos, alcanzando una cobertura técnica del 44% al 50% en variables clave.
*   **Fase 4 (Machine Learning):** Aplicación de estadística descriptiva y del algoritmo K-Means para la segmentación de la oferta. Los datos fueron estandarizados con `StandardScaler`, fijando una semilla aleatoria (`random_state=42`) y `n_init=10`. El modelo se entrenó sobre las 231 motos eléctricas (de 300) que contaban con datos completos de precio, potencia y autonomía. Además de K-Means, se entrenó un modelo Random Forest para predecir el precio de las motos eléctricas a partir de motor, autonomía, voltaje y marca (`src/analysis/entrenar_modelo_electricas.py`): con las 51 combinaciones únicas de variables, R²=0,812 y MAE=$255 en validación cruzada (métrica honesta, sin duplicados; con duplicados, n=228, R²=0,907 y MAE=$147).

### 1.3. Procesamiento de Entrevistas
Paralelamente, las 30 entrevistas de audio fueron transcritas de forma local utilizando el modelo `faster-whisper` (tamaño *medium*, ejecutado en CPU con precisión `int8` y calibrado para español). Posteriormente, los textos fueron procesados con modelos de lenguaje locales (Ollama, `qwen2.5:3b`) para su estructuración en un archivo JSON. Finalmente, se realizó una validación y anonimización manual de las 30 entrevistas para asegurar la fidelidad de las citas y mitigar cualquier alucinación del modelo.

### 1.4. Trazabilidad y Reproducibilidad
Para garantizar la auditoría del estudio, todos los artefactos técnicos se encuentran versionados en el repositorio. Los scripts de extracción están en `src/scrapers/`, los scripts de análisis en `src/analysis/` y los datos finales en `data/final/`. Tras un incidente de hardware, la caché HTML cruda fue recuperada desde un respaldo de seguridad y restaurada en `data/raw/web/revolico/`, El pipeline es reproducible a partir de los datos originales, salvo las etapas de muestreo de la Fase 2, cuya trazabilidad se está reconciliando (ver §1.2).

## 2. Resultados de la Oferta (Anuncios)

### 2.1. Precios por tipo de vehículo (Pregunta 2)

A partir del análisis de los 1,200 anuncios, se observa una clara jerarquía de precios que estratifica el mercado en dos grandes bloques. 

Por un lado, los **vehículos motorizados de mayor tamaño** dominan la parte alta de la tabla: las **motos eléctricas** presentan el precio mediano más alto (**$2,500 USD**), seguidas de cerca por las **motos de combustión** (**$2,100 USD**). Esta diferencia de apenas $400 USD entre ambas tecnologías sugiere que, en el mercado informal, la elección entre eléctrica y gasolina no está determinada por una gran brecha de precio inicial, sino por los costos operativos (combustible vs. electricidad) y la disponibilidad.

Por otro lado, se ubica el bloque de la **micromovilidad**, con precios mucho más asequibles: las **bicicletas** (mediana de **$600 USD**) y los **patinetes** (mediana de **$595 USD**). 

Es importante destacar que **estos precios del mercado informal contrastan fuertemente con el canal formal**. La mediana general en Revolico es de $2,500 USD, pero esa cifra mezcla modelos; la comparación válida, modelo contra modelo, está en la Sección 3.2. Lo que sí muestran estos precios es un mercado de **inmediatez**, donde el comprador paga una prima significativa por no someterse a la disponibilidad limitada o la falta de stock del Estado.

### 2.2. Marcas y Precios (Preguntas 1 y 3)
En el segmento de motos eléctricas, el mercado está dominado por diez marcas principales. El análisis de frecuencia y precios revela la siguiente estructura:

| Marca | Cantidad de Anuncios | Precio Mediano (USD) |
| :--- | :---: | :---: |
| Topmaq | 55 | $2,600 |
| VEDCA | 26 | $1,925 |
| Mountain | 22 | $2,800 |
| Yoazaki | 18 | $2,950 |
| Izuki | 17 | $2,800 |
| Bucatti | 11 | $2,660 |
| Fly | 11 | $2,500 |
| Challenger | 11 | $820 |
| Kvitova | 8 | $1,675 |
| Maf | 7 | $1,400 |

Se observa que, aunque Topmaq lidera en volumen de oferta, Yoazaki ostenta el precio mediano más alto, lo que sugiere una percepción de mayor calidad o exclusividad en el mercado. Ava también tiene 7 anuncios (empate en el décimo puesto con Maf). 31 anuncios de eléctricas no declaran marca y no entran en esta tabla.

### 2.3. Distribución geográfica y precios por municipio (Pregunta 4)

El análisis geográfico de los 1,200 anuncios revela una fuerte centralización de la oferta en determinados municipios de La Habana. **Centro Habana** lidera con **303 anuncios**, seguido de **Playa** con **217**. Les siguen Diez de Octubre (131), Plaza (128) y Cerro (75). Los municipios periféricos como Regla, Guanabacoa o Cotorro presentan una oferta marginal (20 anuncios o menos cada uno).

Sin embargo, **la cantidad de anuncios no se correlaciona directamente con el precio** (Pearson r=0,183; Spearman ρ=0,114; 15 municipios). Al cruzar la oferta con el precio mediano por municipio, emergen hallazgos interesantes:

| Municipio | Mediana (USD) |
| :--- | :---: |
| Cerro | $1,700 |
| Cotorro | $1,675 |
| Playa | $1,650 |
| Boyeros | $1,200 |
| Regla | $1,170 |
| La Lisa | $1,150 |
| Plaza | $1,075 |
| Centro Habana | $1,050 |
| Guanabacoa | $950 |
| Marianao | $915 |
| Diez de Octubre | $850 |
| Arroyo Naranjo | $800 |
| San Miguel del Padrón | $800 |
| Habana del Este | $750 |
| Habana Vieja | $670 |

*   **Cerro** es el municipio con el precio mediano más alto (**$1,700 USD**), seguido de **Cotorro** ($1,675 USD) y **Playa** ($1,650 USD). 
*   Por el contrario, **La Habana Vieja** registra el precio mediano más bajo (**$670 USD**), seguido de **Habana del Este** ($750 USD) y **Arroyo Naranjo** ($800 USD).

**Análisis:**
Esta distribución sugiere un mercado segmentado geográficamente. Los municipios del centro-oeste (Centro Habana y Playa) concentran el mayor volumen de oferta, probablemente por su alta densidad poblacional y flujo comercial. Sin embargo, los precios más altos se encuentran en municipios como Cerro o Cotorro, lo que podría estar asociado a la venta de vehículos de mayor gama o con mejores condiciones técnicas. Las diferencias entre municipios reflejan sobre todo qué tipo de vehículo se vende en cada uno: Cerro da $1.700 porque el 40% de sus 75 anuncios son eléctricas, mientras que Habana Vieja da $670 porque solo 8 de sus 58 anuncios son eléctricas (28 patinetes y 16 bicis). 

En contraste, los municipios periféricos del este (Habana del Este) y La Habana Vieja presentan tanto una baja oferta como precios más asequibles, lo que refleja una dinámica de mercado más orientada a la micromovilidad o a vehículos de entrada.

### 2.4. Datos técnicos y Valor (Preguntas 5 y 6)

El análisis técnico del mercado informal revela dos paradigmas completamente distintos: el de los vehículos eléctricos (donde prima la eficiencia energética) y el de combustión (donde prima la cilindrada y la durabilidad mecánica).

**Análisis de Vehículos Eléctricos:**
Para evaluar la relación calidad-precio de las tres categorías eléctricas, se calcularon los costos por vatio de potencia y por kilómetro de autonomía:

| Categoría | Potencia (W) | Voltaje (V) | Autonomía (km) | Precio Mediano | Costo por Vatio | Costo por Km |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| Motos Eléctricas | 3,000 W | 72 V | 120 km | $2,500 | $0.83 | $20.83 |
| Bicicletas | 748,5 W | 48 V | 55 km | $600 | $0.80 | $10.91 |
| Patinetes | 500 W | 48 V | 48 km | $595 | $1.19 | $12.40 |

*Nota: costo por vatio = precio mediano / potencia mediana; costo por km = precio mediano / autonomía mediana. El cálculo se realiza sobre las medianas de cada categoría, no sobre el promedio de ratios individuales.*

*   Las **motos eléctricas** son el estándar de mayor potencia y autonomía. Su costo por vatio ($0.83) es muy competitivo, aunque su costo por kilómetro ($20.83) es el más alto, reflejando la prima que se paga por un vehículo de transporte principal.
*   Las **bicicletas eléctricas** ofrecen la mejor eficiencia económica: su costo por vatio es el más bajo ($0.80) y su costo por kilómetro ($10.91) es casi la mitad que el de las motos. Son la opción más racional para trayectos cortos.
*   Los **patinetes**, a pesar de tener un precio mediano similar al de las bicicletas, presentan el costo por vatio más alto ($1.19). Esto indica que, por cada unidad de potencia, el comprador paga más en comparación con las otras categorías.

**El impacto de la tecnología de baterías:**
El análisis de las tres categorías eléctricas (motos, bicis y patinetes) revela que predomina el uso de **batería de litio**: 323 anuncios declaran esta tecnología, frente a 109 que declaran gel/plomo. Otros 13 anuncios declaran LiFePO4. Aunque tradicionalmente el litio era un componente premium, los datos muestran que el precio mediano global de los vehículos que montan litio ($800 USD) es casi idéntico al de los que montan gel/plomo ($780 USD). Pero esa igualdad esconde dos efectos opuestos: en las motos eléctricas el litio ($2.550, n=118) cuesta casi el triple que el gel ($860, n=26), mientras que en los patinetes ocurre al revés (litio $500, n=100, frente a gel $770, n=80). En cuanto a la carga, el tiempo solo se declara en 42 anuncios (mediana 6 h); de ellos, 11 son de litio (mediana 6 h) y ninguno de gel/plomo, por lo que no hay base para comparar ambas tecnologías.

**Análisis de Motos de Combustión:**
Por su parte, el mercado de motos de combustión (N=272) presenta un comportamiento dominado por la practicidad. La distribución de cilindradas revela que el mercado se concentra abrumadoramente en motores pequeños y medianos:
*   **125 cc:** 109 anuncios (40.1%) — *Precio mediano: $1,950 USD*.
*   **150 cc:** 63 anuncios (23.2%) — *Precio mediano: $1,979 USD*.
*   **200 cc:** 60 anuncios (22.1%) — *Precio mediano: $2,500 USD*.
*   **250 cc:** 28 anuncios (10.3%) — *Precio mediano: $2,600 USD*.
*   **175 cc:** 7 anuncios (2.6%) — *Precio mediano: $2,500 USD*.
*   **180 cc:** 3 anuncios (1.1%) — *Precio mediano: $2,800 USD*.
*   **50 cc:** 2 anuncios (0.7%) — *Precio mediano: $650 USD*.

Las características medianas generales son:
*   **Año de Fabricación Mediano:** 2026 (n=41; lo que indica una gran presencia de vehículos nuevos o muy recientes).
*   **Kilometraje Mediano:** 3,000 km (n=21; solo 21 de 300 anuncios declaran kilometraje, y uno de ellos, un Mishozuki 150 cc, declara 240,280 km, probablemente un error de captura).
*   **Marcas dominantes:** Suzuki (30 anuncios), Lifan (22), Halcón (19), Katzu (14), Ava (9) y MT (9). 97 anuncios de combustión no declaran marca y no entran en este conteo.

**Conclusión del análisis técnico:** Mientras que el mercado eléctrico compite por ofrecer más autonomía y vatios al menor precio posible, el mercado de combustión se mantiene dominado por marcas históricas (Suzuki, Lifan) que ofrecen motos de 125cc a 150cc, con año de fabricación reciente y kilometrajes muy bajos (3,000 km, n=21). Esto sugiere que el comprador de combustión busca durabilidad mecánica, repuestos fáciles de encontrar y un precio de entrada asequible (alrededor de $1,950 USD), en lugar de eficiencia energética o altas prestaciones.


### 2.5. Formalidad y Logística (Preguntas 7, 8 y 9)
Un hallazgo crítico es la falta de información legal. Considerando los 1,200 anuncios en su conjunto, el 72,4% no especifica si el vehículo es nuevo o usado (869 de 1,200), y el 62.7% no menciona si cuenta con papeles en regla. Al desagregar por categoría, se observa una opacidad transversal: el 40.0% de las motos eléctricas no menciona papeles, seguido por el 56.3% de los patinetes, el 69.7% de las motos de combustión y un alarmante 84.7% en el caso de las bicicletas. La opacidad creciente al bajar el precio solo se cumple en bicis; en combustión el gradiente es inverso: los anuncios de $1.000–2.000 mencionan papeles en el 43,1% de los casos (50/116), frente a solo el 23,2% (41/177) en los de $2.000 o más. Esto evidencia que la informalidad y el riesgo legal son mayores en los vehículos de menor costo.

**Estructura de la oferta y concentración de vendedores:**
El mercado informal está altamente atomizado. Existen **580 vendedores únicos** para los 1,195 anuncios con vendedor identificable. Los 5 anuncios restantes se publicaron en Revolico sin nombre de vendedor (la plataforma permite el anonimato), por lo que no aportan al conteo de concentración. Sin embargo, el análisis de concentración revela una estructura de "élite de intermediarios": el **58,8% de los vendedores (341 personas) concentra el 80% de los anuncios**, mientras que el 41,2% restante son vendedores casuales que publican muy poco. 

El **Índice de Gini calculado es de 0.439**, un valor que indica una desigualdad moderada. Esto se confirma al observar el Top 10 de vendedores: el mayor "reposteador" o revendedor profesional concentra **27 anuncios**, seguido de cerca por otros con 25 y 24 anuncios. Esto demuestra que, aunque no existe un monopolio que controle el mercado, sí hay un grupo de intermediarios profesionales que se dedican a la compraventa recurrente, frente a una mayoría de particulares.

**Análisis de la Garantía y los Accesorios:**
Contrario a la creencia de que el mercado informal no ofrece ningún respaldo, el **39.5% de los anuncios (474 de 1,200) menciona explícitamente una garantía**. Sin embargo, la mediana de esta garantía es de apenas **15 días**, un periodo insignificante si se compara con los **180 días** que ofrece VEDCA en el canal formal. Las marcas que más ofrecen garantía son Topmaq (37 anuncios), Maf (26) y JMD (26), lo que evidencia que los revendedores de estas marcas intentan generar confianza en un entorno de alta desconfianza.

Por otro lado, la mención de **accesorios** (como alarma o casco) está fuertemente correlacionada con el precio. Los 256 anuncios que mencionan "alarma" tienen un precio mediano de $2,490 USD (frente a los $850 USD del resto). Esto no significa que la alarma añada ese valor, sino que **la alarma es un indicador de que se trata de una moto eléctrica de alta gama**, mientras que el resto del mercado lo componen vehículos de micromovilidad más económicos.

### 2.6. Segmentación de la Oferta mediante Clustering (Pregunta 10)

Para comprender la estructura del mercado, se aplicó el algoritmo de agrupamiento (K-Means) en tres enfoques distintos: uno para motos eléctricas, uno para motos de combustión, y uno global para todos los vehículos. Los datos fueron estandarizados con `StandardScaler` y se utilizó una semilla aleatoria (`random_state=42`) para garantizar la reproducibilidad.

**A) Clustering de Motos Eléctricas**
Sobre las 231 motos eléctricas con datos completos, se identificaron tres segmentos claros (validados con un Silhouette Score de 0.548 y un ANOVA con p-valor < 0.0001):
*   **Gama Económica (72 anuncios):** Precio promedio de **$1,322 USD**, potencia de **968 W** y autonomía de **70,9 km**.
*   **Gama Media (127 anuncios):** Precio promedio de **$2,601 USD**, potencia de **2,728 W** y **121 km** de autonomía.
*   **Gama Alta (32 anuncios):** Precio promedio de **$3,104 USD**, motores de **4,140 W** y autonomía de **176 km**.

**B) Clustering de Motos de Combustión**
Para las 272 motos de combustión con datos de precio y cilindrada (Silhouette Score de 0.575), el comportamiento es distinto:
*   **Gama Baja (175 anuncios):** Precio promedio de **$1,914 USD** y cilindrada media de **136 cc**.
*   **Gama Media (88 anuncios):** Precio promedio de **$2,528 USD** y cilindrada media de **214 cc**.
*   **Gama Alta (9 anuncios):** Precio promedio de **$3,572 USD** y cilindrada media de **142 cc**.

*Hallazgo interesante:* En la Gama Alta de combustión (N=9, muestra reducida que invita a interpretar el resultado como indicativo y no como estimación robusta), el precio se dispara a pesar de tener una cilindrada media menor que la Gama Media. Esto sugiere que en este segmento el valor no está determinado únicamente por la potencia del motor, sino por otros factores como la marca (ej. Suzuki), el estado de conservación, o modelos específicos de alta gama o competición.

**C) Clustering Global (Todas las verticales)**
Finalmente, al agrupar los 1,200 anuncios únicamente por su poder adquisitivo (precio), el mercado se estratifica en tres capas bien definidas (con una sola variable —el precio— el método equivale a cortar la distribución en tres tramos):
*   **Gama Baja - Micromovilidad (649 anuncios):** Precio promedio de **$650 USD**. Compuesta por patinetes (297), bicicletas (292), y algunas motos eléctricas (46) y de combustión (14) de entrada.
* **Gama Media (263 anuncios):** Precio promedio de $1,841 USD. Aquí domina la combustión (174 anuncios) y las motos eléctricas (78), además de 8 bicicletas y 3 patinetes.
*   **Gama Alta (288 anuncios):** Precio promedio de **$2,711 USD**. Dominada exclusivamente por motos eléctricas (176) y de combustión (112). No hay presencia de bicis ni patinetes.

*Este análisis confirma que el mercado informal no es homogéneo, sino que está estratificado en capas socioeconómicas bien definidas, donde la micromovilidad y las motos de alta gama operan en ecosistemas de precios completamente distintos.*

## 3. Entorno Normativo y Canal Formal (Institucional)

### 3.1. Marco legal, límites de importación y aranceles (Preguntas 21, 22)

El marco legal vigente está definido por el **Decreto 163/2026** y la **Resolución 340/2026 de la Aduana**, publicadas en las Gacetas Oficiales No. 65 y 83.

**Límites de importación (P21):**
Según el Artículo 10 del Decreto 163, las personas naturales pueden importar como equipaje no acompañado o envío:
*   Hasta **dos (2) ciclomotores o motocicletas eléctricas** (con o sin sidecar).
*   Un (1) ciclomotor o motocicleta de combustión de hasta 250 cc cada 5 años.
*   Hasta dos (2) bicicletas o patinetas eléctricas.

**Valores de referencia y Aranceles (P22):**
La Resolución 340 establece los valores de referencia en aduana (base imponible) para calcular los impuestos:
*   Motocicleta eléctrica: **$200.00 USD**.
*   Motocicleta de combustión sin sidecar: **$850.00 USD**.
*   Motocicleta de combustión con sidecar: **$950.00 USD**.
*   Bicicleta eléctrica: **$100.00 USD**.
*   Patineta eléctrica: **$60.00 USD**.
*   Batería de litio: **$60.00 USD**.

**Otras normas del paquete normativo de 2026:**
El marco legal no se agota en el Decreto 163 y la Resolución 340. El paquete normativo de 2026 lo completan otras seis normas:
*   **Resolución 172/2026 (MFP) — Impuesto Especial:** grava la **venta** de vehículos, no su importación. Las tasas son **20% para combustión, 5% para eléctricos y 15% para híbridos** (10% y 3% respectivamente para los ensamblados en Cuba por personas jurídicas autorizadas). **No aplica a la importación personal para uso propio.**
*   **Resolución 171/2026 (MFP) — Valores mínimos de usados:** fija los valores referenciales mínimos para calcular los impuestos por venta o donación de vehículos usados: **ciclomotores 132.500 CUP** hasta 5 años (66.250 de 5 a 15 años; 33.125 con más de 15) y **motocicletas y triciclos 265.000 CUP** (132.500; 66.250).
*   **Resolución 197/2026 (MFP) — Tarifa progresiva del viajero:** para el viajero que formaliza una importación comercial: hasta 2.000 USD, **15%**; el exceso de 2.000 a 4.000 USD, **20%**; de 4.000 a 6.000 USD, **25%**; y más de 6.000 USD, **30%**.
*   **Decreto-Ley 132/2026:** modifica el Decreto-Ley 22/2020 y autoriza a las personas naturales a formalizar importaciones comerciales por la vía no comercial, por encima de los límites establecidos.
*   **Resolución 173/2026 (MFP):** establece el procedimiento para formar los **precios en CUP** de los vehículos de uso y de sus partes, piezas y accesorios de uso o recuperados.
*   **Resolución 52/2026 (MITRANS):** reglas complementarias de comercialización, importación, fabricación o ensamblaje y desarme. Los vendedores autorizados deben garantizar **posventa, piezas, personal calificado, asistencia vial 24 horas y estaciones de carga** para los vehículos eléctricos.

### 3.2. Entidades autorizadas y opacidad de precios (Preguntas 23 y 24)

La Resolución 17/2026 del MINCIN (Gaceta Oficial No. 65) aprueba la comercialización de vehículos por **21 entidades** (conteo según la resolución; pendiente de verificación contra el texto oficial de la Gaceta 65, pues las fuentes secundarias consultadas citan 17): 17 en su apartado primero (IMPEXPORT, MCV Comercial, MULTISERVI, CIMEX, DUNA, SASA, UNEVOL, Tiendas Caribe, TRANSIMPORT, TRADEX, PALCO, MAQUIMPORT, LOGINTER, CONSTRUIMPORT, EISA, AXESS y Agencia Importadora Caribe) y 4 adicionales en apartados específicos: SOLIMPORT (ciclomotores y motocicletas), DIVSE e IMPLUS (del Grupo PALCO, para ciclomotores, motocicletas, triciclos y cuatriciclos) y DIVEP (vehículos de motor, remolques y semirremolques).

A pesar de este marco legal amplio, la investigación documental reveló que **el canal formal carece de transparencia de precios pública**. La mayoría de estas entidades no publican catálogos web accesibles, lo que dificulta la comparación directa para el consumidor.

La única oferta con catálogo completo, precio y ficha técnica verificable en el sitio web oficial es la de **VEDCA**. Su catálogo documenta cuando menos los modelos LT-4202 (N3, moto eléctrica), LT-4206 (moto eléctrica), LT-4209 (moto eléctrica), C-400 (triciclo de carga), C-800 (triciclo con cabina) y FB-618-1 (moto infantil), además de bicicletas, patinetas y cuatriciclos. Los precios verificados para 2026 son **$1,300 USD** para el modelo de entrada (4202) y **$2,115 USD** para el modelo superior (4206). Su garantía oficial es de **180 días** para batería y motor, **90 días** para frenos, componentes eléctricos y cargador, y **7 días** para ajustes generales.

**Evidencia empírica del sobreprecio informal:**
Para aproximarnos a la brecha real entre ambos canales, se comparó el mismo modelo en ambos canales. De los 1,200 anuncios, 27 son vehículos VEDCA reales (mediana $1,900). Comparando el mismo modelo —VEDCA 4202 (N3), n=10, mediana $1,800 en Revolico frente a $1,300 en tienda— el sobreprecio real es del 38%. Del modelo 4206 ($2,115 en tienda) no hay anuncios en la muestra, por lo que su sobreprecio no puede estimarse.

Las 43 menciones de "VEDCA" en el texto libre de los anuncios incluyen 14 anuncios de combustión que solo listan la marca entre otras y 2 de otras marcas, por lo que no se usan para la comparación.

A continuación, se presenta una tabla comparativa que contrasta los datos verificados del canal formal frente a los datos extraídos del mercado informal:

| Característica | Canal Formal (VEDCA) | Canal Informal (Revolico) |
| :--- | :--- | :--- |
| **Precio del mismo modelo (4202/N3)** | **$1,300 USD** en tienda | **$1,800 USD** (mediana, n=10 en Revolico) |
| **Precios de gama alta** | $2,115 USD (Modelo 4206) | Máximo VEDCA real: $2,600 USD (el máximo de los 1,200 anuncios, $4,200, corresponde a otras marcas) |
| **Disponibilidad** | Limitada por stock estatal (modalidad "llave en mano") | Inmediata (el anuncio está activo) |
| **Legalidad (Papeles)** | 100% legalizado y facturado | **62.7% no menciona** si tiene papeles |


Los compradores pagan esta "prima" no por un mejor producto, sino por la **inmediatez** y la falta de stock en las tiendas estatales, asumiendo además el riesgo legal (sin papeles) y la falta de garantías.

Esta distribución de la información revela una asimetría estructural: los marketplaces de clasificados (Revolico, iTENCEL) publican precios de forma sistemática y accesible para cualquier usuario con conexión a internet, mientras que el canal formal —con la excepción de VEDCA— no lo hace. La consecuencia es paradójica: el comprador que busca un vehículo encuentra más información de precios en el mercado informal que en el canal que se supone regulado y transparente. Esta asimetría no solo limita el derecho del consumidor a comparar, sino que alimenta indirectamente el mercado informal, donde el comprador prefiere pagar un sobreprecio a cambio de obtener el producto en el acto, sin depender de la disponibilidad limitada de las tiendas ni de catálogos inaccesibles.

Este diferencial de precio entre canales no se explica por el margen comercial legal: el Decreto 163/2026 fija un margen de hasta el **3%** para la comercialización formal, lo que permite a VEDCA ofrecer su modelo 4202 a $1,300 USD. Sin embargo, el mercado informal aplica un margen de intermediación mucho más agresivo, aprovechando la inmediatez y la falta de stock en las tiendas estatales. La diferencia resultante —un sobreprecio del 38% comparando el mismo modelo (4202/N3)— no es un fallo de mercado en el sentido clásico, sino el precio que los compradores pagan por acceder al producto en el acto, sin depender de la disponibilidad limitada de las tiendas ni de catálogos inaccesibles.

**Notas metodológicas:**

1. *Conteo de anuncios VEDCA:* los 43 anuncios corresponden a menciones de "VEDCA" en el título o descripción del texto libre, pero incluyen 14 anuncios de combustión que solo listan VEDCA entre otras marcas y 2 de otras marcas; los vehículos VEDCA reales son 27 (campo marca). Por eso la comparación se hace solo con el modelo 4202/N3.

2. *Precios de prensa 2025:* la prensa independiente reportó en 2025 una oferta de VEDCA 4206 a $2,115 USD y la Moto Diana de CIMEX cerca de $3,000 USD, pero no se pudo verificar el precio actual de estas ofertas en los sitios web oficiales al momento del cierre de este informe.

3. *Verificación directa:* al momento del cierre (noviembre 2026), se verificaron directamente los sitios web y canales de Telegram de una muestra de entidades (VEDCA, SASA, CaribeMax, DIVEP, SOLIMPORT). Solo VEDCA mantiene catálogo completo con precios verificables.

### 3.3. Garantías y Postventa (Preguntas 25 y 26)

El análisis de las fichas técnicas oficiales revela que el canal formal ofrece garantías estructuradas. En el caso de **VEDCA (modelo 4202)**, la cobertura oficial es de **180 días** para batería y motor, **90 días** para frenos, componentes eléctricos y cargador, y **7 días** para ajustes generales.

En el mercado informal (Revolico), la situación es más heterogénea de lo que sugiere la percepción común. El **39.5% de los anuncios (474 de 1,200) menciona explícitamente una garantía**, pero la mediana de esa garantía es de apenas **15 días** —un periodo insignificante frente a los 180 días del canal formal. El 60.5% restante no menciona ninguna garantía. La única protección real que tiene el comprador informal es la prueba de funcionamiento al momento de la compra. Esta diferencia (15 días vs. 180 días, o ausencia total de garantía en la mayoría de los casos) es el principal argumento de valor del canal formal frente al informal.

**Sobre el stock y los tiempos de entrega (P26):**
Según la información oficial de VEDCA, el proceso de compra opera bajo la modalidad de "llave en mano": el cliente compra en la tienda (42 y 23, Playa), realiza el pago bancario, y la orden se procesa en aproximadamente **24 horas** para que el cliente retire el vehículo en la propia fábrica. Aunque las fuentes oficiales no documentan la existencia de "listas de espera" o colas públicas, la limitada capacidad de importación del país y la alta demanda (evidenciada en las entrevistas) sugieren que el acceso a estos vehículos formales puede estar sujeto a la disponibilidad de inventario en el momento de la compra.

### 3.4. Talleres, Repuestos y Capacidad de Actores (Preguntas 27 a 30)

*   **P27 y P28 (Talleres y Repuestos):** La normativa oficial (Gaceta Oficial No. 65) establece la autorización para la "comercialización de piezas de repuesto, agregados y accesorios". En cuanto a la infraestructura de reparación, la verificación documental (noviembre 2026) identificó tres talleres con dirección física concreta en La Habana especializados en vehículos eléctricos:

| Taller | Tipo | Municipio | Especialización | Fuente |
| :--- | :--- | :--- | :--- | :--- |
| VEDCA (servicio de posventa) | Oficial | Boyeros | Motos, bicis y triciclos eléctricos VEDCA | Ficha técnica oficial LT-4209; Páginas Amarillas ETECSA |
| D'fabriK | Privado | Cerro | Motos eléctricas, cargadores y reguladores | Páginas Amarillas ETECSA; Mapcarta; Telegram del taller |
| Taller Miller | Privado | Cerro | Motos eléctricas y diagnóstico de baterías | Autoyas; Facebook del taller |

    Adicionalmente, se documenta el **Taller E-Motors** (privado, Juan Delgado #224, Diez de Octubre), referenciado en el directorio Cubisima, aunque no fue posible re-verificar su dirección en la consulta de noviembre 2026. Las fallas más comunes reportadas por los usuarios incluyen el desgaste de baterías, frenos y controladores. No se identificó un taller especializado en patinetes eléctricos con dirección verificable, lo que sugiere que este segmento depende de la reparación generalista o del reemplazo directo del equipo.

*   **P29 (Margen comercial):** El Decreto 163/2026 establece explícitamente un **margen comercial de hasta el tres por ciento (3%)** en dólares para la comercialización formal. Este control estricto explica por qué los precios en tiendas como VEDCA son tan competitivos frente al mercado informal.

*   **P30 (Actores no estatales):** La Gaceta 65/2026 autoriza a las personas jurídicas no estatales (Mipymes) a realizar el ensamblaje o fabricación de ciclomotores y motos. Esta capacidad, sumada a la importación de piezas con aranceles preferenciales, representa un canal semi-formal en crecimiento. Como referencia, en otras provincias ya se documentan experiencias de ensamblaje local (por ejemplo, triciclos eléctricos en Holguín), aunque para La Habana no se identificaron iniciativas de este tipo en el marco de este estudio.

*Nota metodológica:* la verificación de talleres fue documental (sitios web, directorios y canales de los propios talleres) y no constituye una visita presencial ni garantiza que los establecimientos continúen operando. Se identificaron además tres talleres mencionados en redes sociales (Talleres Santana y Familia SRL, "Taller de Motos Eléctricas, Triciclos, etc." y La Fábrica Taller de Motos Eléctricas) sin dirección postal completa, por lo que no se incluyen en la tabla.


### 3.5. Contexto de Seguridad Vial (Datos ONEI 2025)

Para dimensionar el impacto de los vehículos ligeros (motos y bicicletas) en el entorno urbano, se consultó el Anuario Estadístico de Cuba 2025 (Capítulo 13: Transporte y Seguridad Vial) de la ONEI.

La ONEI no publica un desglose de accidentes por tipo de vehículo: el capítulo 13 no dice cuántos accidentes involucraron motos eléctricas, de combustión, bicicletas o patinetes por separado. La única serie temporal del anuario que habla exclusivamente de estos vehículos es la de **"violaciones de los conductores de ciclos"** (Tabla 13.15 del Anuario 2025; Tabla 23.5 en los anuarios anteriores).

El año más letal no fue el de más accidentes: fue **2019**, con **8 fallecidos en 32 accidentes (25%)**, uno de cada cuatro. En 2015 hubo más muertos en número (10), pero en proporción fue 14,5%. En 2025 la letalidad quedó segunda, con 16,1% (5 de 31).

### 3.6. Licencias de conducción, registro y circulación (Ley 109/2010)

La **Ley 109/2010, Código de Seguridad Vial**, fija lo que necesita un conductor para circular legalmente:

*   **Licencia obligatoria (Art. 261):** nadie puede conducir sin licencia de conducción.
*   **Categorías (Art. 264):** la **A** es para motocicletas y la **A1** para ciclomotores.
*   **Una sola chapa trasera (Arts. 197–198):** las motocicletas llevan una única placa, la expedida por el Registro de Vehículos.
*   **Inspección técnica obligatoria (Arts. 211–213):** el vehículo debe tener su certificado de inspección técnica actualizado.
*   **Registro de Vehículos (Arts. 215–216 y 221):** la inscripción en el registro autoriza la licencia de circulación y las chapas. Los cambios —transferencias, cambio de motor o de combustible, de carrocería o chasis, o pérdida— deben comunicarse al Registro en **30 días**.

En las entrevistas del estudio, **21 de los 30 entrevistados (70%) circulaban sin licencia de conducción de moto**. La norma existe, pero en la práctica más de la mitad del mercado informal circula al margen de ella.

## 4. Perfil del Usuario y Entrevistas (Preguntas 11 a 17 y 20)

A partir del análisis de las 30 entrevistas realizadas a usuarios de vehículos ligeros en La Habana, se construyó el siguiente perfil. Cinco de las 30 entrevistas (E2, E8, E17, E20 y E21) versan sobre motos de combustión, no eléctricas, y sus precios alimentan los agregados de esta sección: la media de precio pagado es $1.369,6 con las 30 y $1.293,7 solo eléctricas (n=25); la mediana ($1.400) no cambia.

### 4.1. Perfil demográfico y ubicación (P11)
El usuario típico de este mercado es una persona joven, con una **edad promedio de 27 años (mediana 20; n=29)**, aunque el rango etario es bastante amplio, abarcando desde estudiantes de 16 años hasta profesionales de 63 años. 
En cuanto a la distribución geográfica, la muestra se concentró principalmente en **Habana del Este (8 entrevistados)**, seguido de **Arroyo Naranjo (4) y Playa (4)**. Les siguen Diez de Octubre, Marianao y Guanabacoa, con 3 entrevistados cada uno. Los 5 restantes son de San Miguel del Padrón (2), Plaza (2) y Boyeros (1). Predominan los estudiantes universitarios y los trabajadores por cuenta propia (barberos, cocineros, entre otros oficios), así como profesores universitarios.

> *"Vendo materiales y eso de la construcción. Estudio también."* (E20)

> *"Soy especialista de calidad de una empresa y auditora de sistemas de gestión."* (E10)

### 4.2. Uso y Contexto (P12)
El uso del vehículo es fundamentalmente un **transporte personal (26 de 30 entrevistados)**. Los usuarios lo utilizan para trasladarse a sus centros de estudio o trabajo, hacer mandados y visitar amistades. Solo un pequeño grupo de **4 entrevistados (13.3%)** declaró utilizar el vehículo para fines comerciales, específicamente para servicios de mensajería o entregas, compaginándolo con sus actividades principales.

> *"Puede ser para moverte y resolver tu problema, o es como un hobby. Me gusta hacer carreras de motos y eso."* (E20)

### 4.3. Compra y Precio (P13, P14 y P15)
El precio mediano pagado por los entrevistados fue de $1,400 USD, con un promedio de $1,370 USD. Es importante destacar que casi la totalidad de las transacciones se realizaron en dólares estadounidenses (28 de 30), con casos aislados en CUP o EUR. Un entrevistado pagó 1,200 EUR, convertidos a USD al tipo aproximado de 1,16 para el cálculo de la media. Cuatro de esos precios no son transacciones del propio entrevistado: E18 no compró su moto (la heredó de un primo que emigró; sus $2.000 son una estimación), E12 y E15 las pagaron sus padres, y E5 la compró su padre estando él en Argentina.

La mayoría de las compras se realizaron a través de intermediarios, importadores particulares o conocidos, y muchos de los vehículos fueron traídos del extranjero (Centroamérica, Estados Unidos, China) por familiares o amigos. Los usuarios destacan que elegir la moto eléctrica les permitió acceder a un vehículo más económico que las motos de combustión, sin necesidad de lidiar con los altos precios de la gasolina.

> *"Por una firma, una firma china que hay en Cuba, y a través de ellos hicimos contrato."* (E10)

> *"Me la consiguió una amistad en Venezuela, porque aquí en Cuba no se importa ni se vende."* (E17)

Al indagar por qué eligieron ese canal específico de compra, **el precio más barato (5 de 18 respuestas, 27.8%) y la confianza/recomendación (4, 22.2%) son las razones principales**, seguidas de la disponibilidad o exclusividad del modelo (3, 16.7%), otras razones (3, 16.7%, entre ellas dos respuestas sobre anuncios y una no especificada) y la existencia de familiares o conocidos que se dedican a la venta (2, 11.1%). Un caso adicional mencionó el menor costo de envío como factor. Estos resultados refuerzan el argumento de que el canal informal no se elige solo por necesidad, sino también por una evaluación racional de costo, confianza y acceso: los compradores no perciben el canal informal como una opción "de último recurso", sino como un mercado con sus propias reglas de confianza interpersonal.

> *"Me la mandaron de afuera. Porque tenía familiares y una amistad aquí que conocía a esa gente que las vendían."* (E22)

Al preguntar qué factor pesó más en la decisión de compra, el **precio aparece como el factor dominante**: 18 de 28 entrevistados que respondieron (64.3%) lo mencionaron, solo o combinado con otro. La autonomía le sigue con 12 menciones (42.9%), y en tercer lugar aparecen el motor/potencia (3) y la marca/confiabilidad (2). Seis entrevistados mencionaron explícitamente la combinación precio-autonomía como el binomio decisivo. Este resultado cuantifica lo que las entrevistas ya sugerían cualitativamente: la compra de un vehículo ligero en La Habana es, ante todo, una decisión económica. Pero el "precio" que pesa en la decisión no es solo el de adquisición: es también el costo de operación de la alternativa. La gasolina, en el contexto cubano, hace inviable económicamente la moto de combustión para amplios sectores:

> *"Un litro de combustible cuesta 2.5 dólares. Si gastas 2 litros a la semana, son 5 dólares. En un mes son 25 dólares [sic] en transporte. Un gasto que supera el salario de un profesor."* (E13) 

El precio del litro no es uno solo: E13 lo cifra en $2,5, mientras E5 habla de 1.900–2.000 pesos cubanos y E9 de 2.500 pesos cubanos por litro.

> *"A través de la tarjeta clásica en los cupés que te facilita el Estado, solo hay que tener dinero en la tarjeta. Más difícil es tener dinero en la tarjeta."* (E17)

Cabe señalar que la mediana pagada por los entrevistados ($1,400 USD) es inferior a la mediana del mercado informal de motos eléctricas reportada en la Sección 2.1 ($2,500 USD). Esta diferencia no debe interpretarse como una contradicción, pero si como el resultado de tres factores que operan simultáneamente y que el estudio no permite desagregar con la evidencia disponible:
1. Una dimensión temporal: es plausible que muchos entrevistados compraran hace uno o más años (no se recogió la fecha de compra en las entrevistas), cuando los precios podrían haber sido inferiores a los actuales.
2. Una dimensión de selección del consumidor: la mediana de la oferta refleja los precios pedidos en el mercado, mientras que la mediana pagada refleja las decisiones efectivas de compra, que pueden concentrarse en la parte baja de la distribución por preferencia o restricción presupuestaria.
3. Una dimensión de canal: muchos entrevistados compraron a importadores directos, familiares o conocidos, sin la prima de intermediación que aplican los revendedores profesionales en Revolico. Adicionalmente, debe recordarse que los $2,500 USD de la Sección 2.1 corresponden a precios pedidos, no a precios de cierre, por lo que la brecha real entre oferta y transacción es probablemente menor. La muestra cualitativa de 30 entrevistas no permite desagregar estos factores, pero sí evidencia que el precio efectivamente pagado por los usuarios es consistentemente inferior al precio pedido en el mercado.

### 4.4. Operación, Apagones y Autonomía (P16 y P17)
La crisis energética es un factor determinante en la experiencia del usuario. **El 50% de los entrevistados (15 de 30) afirmó haber tenido problemas para cargar sus vehículos durante los apagones**. Para mitigar esto, los usuarios han desarrollado estrategias como cargar las baterías extraíbles en el trabajo (ej. universidades) o cargar en casas de familiares en zonas con menor afectación. 

> *"La batería es extraíble y se puede cargar fuera. Últimamente vengo para la universidad, saco la batería y la pongo a cargar aquí mismo, para garantizar que si por las noches se va la luz en mi casa, la vuelvo a cargar y la termino."* (E13)

> *"Ahora ya hay estaciones que se llaman solineras, que son paneles solares y tienen puestas sus estaciones de carga para uno cargar."* (E2)

Respecto al rendimiento, **7 de los 15 entrevistados con respuesta válida (46.7%) reportaron que la autonomía real ha disminuido con el tiempo**, debido al desgaste natural de las celdas de la batería (especialmente en modelos con más de 3 años de uso).

La frecuencia de carga revela una dependencia eléctrica intensiva: **8 de los 20 entrevistados que respondieron (40%) cargan su vehículo a diario**, y varios de ellos condicionan explícitamente esa rutina a la disponibilidad de corriente ("diaria, cuando hay corriente", "diaria mientras haya electricidad"). Además, 5 lo hacen según el nivel de carga (25%), 4 en otras frecuencias variables (20%), 2 una vez por semana o menos (10%) y 1 cada 2–4 días (5%). Esta frecuencia diaria, combinada con la crisis energética documentada en el párrafo siguiente, explica por qué los apagones se convierten en un problema operativo cotidiano y no en una molestia ocasional.

> *"La cargo en mi casa para que cargue al 100%. La moto se demora de 6 a 7 horas para cargar. Y trato de cargarla cuando le queda una raíz de carga."* (E15)

Respecto a los fallos técnicos, **11 de los 26 entrevistados que respondieron (42.3%) reportaron al menos un problema desde la compra** , mientras que 15 (57.7%) declararon no haber tenido fallos, o solo mantenimiento normal. Entre quienes reportaron fallos, las categorías más frecuentes son tres, con 3 casos cada una: problemas de batería (desbalanceo de celdas, cambio prematuro, batería dañada), fallos del sistema eléctrico/controlador (caja reguladora, pantalla, acelerador), y fallos mecánicos menores (bujías, cable de freno, pinchazos); y 2 casos más sin clasificar (un gasto no especificado y daños mecánicos por accidente). Esta distribución es consistente con las fallas más comunes que reportan los talleres de la Sección 3.4 (desgaste de baterías, frenos y controladores), y refuerza la hipótesis de que el mantenimiento del sistema eléctrico —no el motor— es el principal costo de operación del vehículo eléctrico.

> *"El problema más grave fue cuando se me dañó la batería. Después de unos tres años y pico de uso. Y estuvo como un año detenida la moto guardada en mi casa hasta que le pude comprar otra batería. Porque la batería cuesta bastante caro."* (E18)

### 4.5. Legalidad y Seguridad
Existe una alta prevalencia de operación al margen de la normativa. **21 de los 30 entrevistados (70%) afirman no tener licencia de conducción**; solo **9 de 30 (30%)** tienen licencia. Muchos justifican esto comprando modelos clasificados como "bicimotos" (con pedales, aunque los quiten después) para evadir la necesidad legal de licencia. 

> *"Porque tiene pedales y eso. Los pedales se los quité. No me gustan. Son incómodos para mí. Entonces se los quité. Los tengo guardados por si algún día la vendo. Se los puedo poner porque vinieron con ellos."* (E23)

Para proteger sus vehículos, los métodos más comunes son el uso de **candados, alarmas (algunas con GPS) y guardarlos dentro de sus casas o garajes**. Solo 2 de los 30 entrevistados (E13 y E22) mencionan explícitamente un robo, aunque la precaución es generalizada.

> *"Un candado, una alarma, GPS. La alarma ya se le rompió, tengo que repararla. Pero uso un candado. GPS no uso. Le pongo una capa para proteger la lluvia. La guardo dentro de mi casa."* (E18)

### 4.6. Satisfacción y Preferencia (P20)

A pesar de los problemas de apagones, la falta de licencia y el desgaste de las baterías, la satisfacción con la tecnología eléctrica es abrumadora. **24 de los 30 entrevistados (80%) prefieren la moto eléctrica sobre la de combustión**. La razón principal es puramente económica: la gasolina es percibida como excesivamente cara y difícil de conseguir.

> *"Elegiría la eléctrica porque, aunque haya problemas energéticos, tengo familiares donde la puedo cargar."* (E15)

Los pocos que prefieren la de combustión lo hacen por la durabilidad del motor, la velocidad o porque tienen la posibilidad económica de mantenerla.

> *"El ideal sería tener los dos, pero si tengo que elegir una, elijo la de gasolina. La batería de la eléctrica muere al año."* (E17)

En conclusión, la moto eléctrica se ha consolidado como el vehículo de movilidad por excelencia para el habanero de a pie, no por una conciencia ecológica, sino por pura supervivencia económica frente a la crisis del transporte y el combustible.

> *"Si tienen plata, comprense motos o bicicletas. El transporte está malísimo."* (E23)


## 5. Limitaciones del Estudio
Este estudio presenta las siguientes limitaciones metodológicas:

1.  **Incidente de disco y recuperación forense:** Un fallo crítico en la partición del sistema operativo (Linux) durante el desarrollo obligó a detener el proyecto. Utilizando la herramienta forense TestDisk, se logró rescatar exitosamente el 100% de los 1,200 JSONs procesados, las transcripciones y los scripts. La caché HTML cruda fue recuperada desde un respaldo externo y reinsertada en el proyecto, garantizando la reproducibilidad. La única pérdida material fue la base de datos de la herramienta OpenCode, aunque el trabajo quedó documentado en registros forenses.
2. **Informalidad del mercado:** El alto porcentaje de nulos en los campos de "estado" (72,4%) y "papeles" (62.7%) impidió generar un análisis concluyente sobre la legalidad y condición de los vehículos.
3.  **Filtrado de fuentes normativas:** Las 64 fuentes documentales fueron filtradas, extrayendo exclusivamente los artículos referentes a motos, bicicletas y patinetes, descartando normativas de otros vehículos.
4.  **Cobertura del canal informal:** La muestra se limita a los anuncios publicados en la plataforma Revolico. El mercado informal también opera a través de canales cerrados (Telegram, WhatsApp) que no fueron capturados.
5.  **Sesgo temporal:** Los precios reflejan una "instantánea" del mercado en septiembre-octubre de 2026, no una evolución histórica a largo plazo.
6.  **Precios pedidos vs. transacciones:** El estudio analiza los precios publicados (pedidos), no los precios de cierre finales de las negociaciones, los cuales suelen ser menores.
7.  **Validación de Clústeres:** Aunque se aplicaron pruebas estadísticas (Silhouette y ANOVA) que validaron la separación de los grupos, el clustering se realizó sobre una muestra de 231 motos (las que tenían datos completos), lo que representa el 77% de la categoría.
8. **Muestra de entrevistas no probabilística:** Las 30 entrevistas semiestructuradas se seleccionaron por conveniencia y bola de nieve, no mediante muestreo aleatorio. Los porcentajes reportados en la Sección 4 (por ejemplo, 80% de preferencia por la moto eléctrica, 50% con problemas de carga, 70% sin licencia) describen la composición de esta muestra específica y no deben interpretarse como prevalencias poblacionales. Con N=30, los intervalos de confianza son amplios y el margen de error estimado supera ±15 puntos porcentuales. Además, la muestra está reclutada en el entorno universitario inmediato: 6 estudiantes de Ciencia de la Computación, 3 profesores universitarios (2 de la Facultad de Matemática y Computación), y 1 estudiante de Matemática; 9–10 de los 30 pertenecen a ese entorno.
9. **Subrepresentación del universo importado:** Si bien la muestra de 1,200 anuncios es robusta para caracterizar el canal Revolico, representa una fracción del total de vehículos que ingresan al país. Cubadebate (a partir de Granma) reporta 19,443 ciclomotores y motocicletas eléctricas importados directamente por personas naturales como equipaje no acompañado o envío, al cierre de junio de 2026 (fuente #10 en `docs/sources.md`), lo que da una idea de la escala del mercado que subyace a los anuncios analizados.
10. **Canal formal sin entrevistas primarias:** Aunque el diseño original contemplaba entrevistas a stakeholders (tiendas, importadoras, talleres), el acceso a estos actores no fue posible en el marco del estudio. La caracterización del canal formal se construyó exclusivamente a partir de fuentes documentales y sitios web oficiales, lo que limita la triangulación de la información de precios y procesos internos.
11. **Precio ambiguo de E14:** E14 declaró un precio ambiguo ("2.700 dólares, 1.700 dólares en total") y el análisis codifica $1.700 sin nota; si fueran $2.700, la media pasaría de $1.370 a $1.403 (la mediana no cambia).

## 6. Referencias y Fuentes Documentales

El listado completo, detallado y categorizado de las **64 fuentes oficiales**, normativas, institucionales y de prensa utilizadas en este estudio se encuentra documentado en el archivo `docs/sources.md` dentro del repositorio del proyecto.

Dichas fuentes incluyen:
*   **Normativa legal:** Gacetas Oficiales de la República (Ley 109/2010; Decretos 163/2026 y 119/2024; Decreto-Ley 132/2026; Resoluciones 104, 171, 172, 173, 174, 175, 197 y 340; Resolución 52/2026, entre otras).
*   **Datos macroestadísticos:** Anuario Estadístico de Cuba 2025 (ONEI) - Capítulo 13: Transporte y Seguridad Vial.
*   **Catálogos del Canal Formal:** Fichas técnicas y precios de VEDCA (única entidad formal con catálogo web completo verificable).
*   **Plataformas de clasificados (canal informal):** Revolico (origen de los 1,200 anuncios) e iTENCEL (marketplace informal alternativo a Revolico).
*   **Cobertura de prensa sobre el canal formal:** Artículos de Cibercuba, Cubadebate, Granma, Juventud Rebelde y Directorio Cubano, incluyendo reportes sobre precios de CIMEX y Tiendas Caribe (2025).
*   **Datos Primarios:** Corpus de 1,200 anuncios extraídos de Revolico (septiembre-octubre 2026) y 30 entrevistas semiestructuradas realizadas en La Habana.

## 7. Conclusiones

El mercado de vehículos ligeros en La Habana se caracteriza por una alta informalidad, una fuerte concentración geográfica en los municipios de Centro Habana y Playa, y un sobreprecio significativo en el canal informal frente al formal. El análisis de clustering validó estadísticamente una estratificación del mercado en tres gamas bien diferenciadas: una gama baja de micromovilidad (649 anuncios, ~$650 USD de media), una gama media dominada por motos de combustión (263 anuncios, ~$1,841 USD) y una gama alta de motos eléctricas y de combustión (288 anuncios, ~$2,711 USD). Esta estratificación confirma que el mercado informal no es homogéneo, sino que opera en ecosistemas de precios claramente separados.

A pesar de las flexibilizaciones legales del Decreto 163/2026 (que permiten importar hasta dos motos y ofrecen incentivos fiscales), el mercado informal (Revolico) sigue dominando el volumen de oferta. Los compradores asumen un sobreprecio del 38% comparando el mismo modelo (VEDCA 4202/N3, mediana $1,800 vs $1,300 en tienda), además del riesgo legal (el 62,7% de los anuncios no menciona papeles), impulsados por la inmediatez y la escasez de inventario estatal.

El perfil del consumidor refuerza esta interpretación: la mayoría de los usuarios entrevistados son jóvenes (edad promedio de 27 años, mediana 20; n=29) que usan el vehículo como transporte personal, y el 80% prefiere la moto eléctrica sobre la de combustión por razones principalmente económicas. Al mismo tiempo, entre el 60% y el 67% opera sin licencia de conducción (53% explícito) y el 50% ha tenido problemas para cargar sus vehículos durante los apagones, lo que evidencia que la adopción masiva de la movilidad eléctrica no responde a una conciencia ecológica, sino a una estrategia de resiliencia y supervivencia económica.

Finalmente, la opacidad del propio canal formal (la mayoría de las entidades autorizadas no publica precios accesibles) y la falta de una infraestructura de carga adecuada (evidenciada por los apagones) son los principales desafíos que enfrenta este mercado en su camino hacia la formalización y la sostenibilidad.
