# Turismo y población real en Torrevieja

[Español](#español) · [English](#english)

---

## Español

### Qué problema resuelve

Torrevieja (Alicante) tiene unos 98 500 empadronados, pero en verano la población presente es muchas veces mayor. Si los servicios públicos (agua, residuos, transporte, sanidad) se dimensionan con la cifra del padrón, se quedan cortos. El proyecto combina fuentes abiertas para **estimar la población real mes a mes** y analizar el impacto del turismo en cuatro retos:

1. **Población real** (demanda efectiva): padrón + turistas + excursionistas estimados.
2. **Estacionalidad y estructura urbana**: picos y valles de población, red viaria y puntos de interés (POIs) de OpenStreetMap.
3. **Viviendas de uso turístico (VUT)**: oferta según el registro de la Generalitat Valenciana y según el INE.
4. **Sostenibilidad**: índice de presión medioambiental, clima y calidad microbiológica del agua en las playas.

### Datos

| Reto | Fuente | En el repo |
|---|---|---|
| 1 | INE: padrón municipal ([t=2856](https://www.ine.es/jaxiT3/Tabla.htm?L=0&t=2856)), turistas internacionales ([t=52048](https://www.ine.es/jaxiT3/Tabla.htm?t=52048)) y nacionales ([t=53002](https://www.ine.es/jaxiT3/Tabla.htm?t=53002)) por municipio | `data/reto1/reto1_*.csv` |
| 1 | INE: FRONTUR, turistas y excursionistas mensuales en España, ene. 2024 – ene. 2026 ([anexos de prensa](https://www.ine.es/prensa/anexo_tablas/es/)) | `data/reto1/FRONTUR*.xlsx` |
| 2 | OpenStreetMap vía OSMnx y Overpass API (© OpenStreetMap contributors, ODbL) | Se descarga al ejecutar; POIs exportados en `data/reto2-4/torrevieja_pois_*.csv` |
| 3 | GVA: [registro de viviendas turísticas](https://dadesobertes.gva.es/dataset/tur-gestur-vt) | **No.** Se descarga con `download_data.py` |
| 3 | INE: estadística experimental de viviendas turísticas ([t=39363](https://www.ine.es/jaxiT3/Tabla.htm?t=39363), [t=39366](https://www.ine.es/jaxiT3/Tabla.htm?t=39366), [tablas](https://www.ine.es/experimental/viv_turistica/exp_viv_turistica_tablas.htm)) | **No.** Se descarga con `download_data.py` |
| 4 | Ministerio de Sanidad, [Náyade](https://nayadeciudadano.sanidad.gob.es/Splayas/ciudadano/ciudadanoVerZonaAction.do): controles de *E. coli* y enterococos por playa, copiados manualmente | `data/reto2-4/microbios.csv` |
| 4 | [Open-Meteo](https://open-meteo.com/) Archive API: temperatura y precipitación (sin API key) | Se descarga al ejecutar |

Los datos del reto 3 no se versionan: ocupan unos 50 MB y el registro de la GVA lista viviendas individuales con dirección y referencia catastral. Por el mismo motivo, en el notebook publicado se han omitido las salidas que mostraban registros individuales. Las estadísticas agregadas se mantienen.

### Enfoque

- **Reto 1.** `Población(mes) = padrón(año) + turistas(mes) + excursionistas(mes)`. Los excursionistas se estiman aplicando a Torrevieja el ratio excursionistas/turistas nacional de FRONTUR. Se calcula una banda de incertidumbre con la media ± desviación típica de ese ratio.
- **Reto 2.** Índice estacional por mes. La red viaria se obtiene con OSMnx y se consolidan las intersecciones. Los POIs relevantes se asignan al nodo más cercano, y su concentración se mide con una malla y el índice HHI.
- **Reto 3.** Limpieza del registro GVA (duplicados, tipos), evolución de altas y distribución por calles. Se compara con las series del INE (viviendas, plazas y % sobre el total de viviendas).
- **Reto 4.** Índice de presión medioambiental (0.75 × demanda de movilidad + 0.25 × plazas VUT, normalizados), cruzado con el clima y con los controles microbiológicos de las playas.
- **Dashboard.** `dashboard/torrevieja_dashboard.html` es un grafo interactivo (Plotly) de la red viaria con los POIs. GitHub no renderiza HTML: descárgalo y ábrelo en el navegador.

### Resultados

Valores tomados de las salidas del notebook.

| Indicador | Valor |
|---|---|
| Población empadronada (1 de enero de 2025) | 98 533 |
| Población media estimada en el mes pico (agosto) | 316 989 |
| Población media estimada en el mes valle (febrero) | 136 120 |
| Ratio pico / valle | 2.33 |
| Ratio excursionistas/turistas (FRONTUR, ene. 2024 – ene. 2026) | 0.498 ± 0.088 |
| Red viaria OSM | 21 569 nodos → 4 084 tras consolidar |
| POIs relevantes / nodos con POIs | 2 817 / 1 350 (principales: aparcamientos 957, parques 453, restaurantes 325) |
| Concentración espacial de POIs (HHI, 341 celdas) | 0.0135 |
| VUT en el registro GVA / plazas | 9 999 / 39 531 (media de 3.95 plazas y 73.9 m²) |
| VUT según el INE, máximo → último dato | 5 411 (ago. 2024) → 3 647 (nov. 2025) |
| % de VUT sobre el total de viviendas (INE) | 4.41 % (ago. 2024) → 2.97 % (nov. 2025) |

Conclusiones:

- La población presente en verano llega a ser **más de 3 veces** la empadronada. Planificar con el padrón infradimensiona los servicios.
- Los POIs están poco concentrados en el municipio en conjunto, pero tanto ellos como las VUT se agrupan en la franja litoral.
- El registro GVA solo acumula altas (no refleja bajas), mientras que el INE sí detecta descensos. Las dos fuentes son complementarias pero no coinciden.
- Los meses de mayor actividad turística coinciden con más presencia de *E. coli* y enterococos en las playas. Ninguna playa llegó a cerrarse, y la relación observada es una correlación, no una prueba causal.

### Estructura

```
torrevieja_analysis.ipynb     # análisis completo (retos 1–4 y limitaciones)
download_data.py              # descarga los datos del reto 3 (GVA + INE)
data/
  reto1/                      # padrón, turismo municipal y FRONTUR (INE)
  reto2-4/                    # POIs exportados de OSM y controles de playas
dashboard/
  torrevieja_dashboard.html   # grafo interactivo de la red viaria y POIs
requirements.txt
```

### Cómo reproducirlo

Requisitos: Python 3.12 y conexión a internet (OSM, Overpass y Open-Meteo se consultan en vivo).

```bash
git clone https://github.com/lvs42/torrevieja-tourism-analysis.git
cd torrevieja-tourism-analysis
python -m venv .venv
# Windows: .venv\Scripts\activate    ·    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pip install jupyter
python download_data.py            # datos del reto 3 (~50 MB)
jupyter notebook torrevieja_analysis.ipynb
```

- Lanza Jupyter desde la raíz del repositorio: las rutas son relativas (`data/...`).
- El servidor público de Overpass a veces responde `502 … at capacity`. Si ocurre, espera unos minutos y vuelve a ejecutar la celda.
- La celda con `!pip install osmnx` es para Colab; si ya instalaste `requirements.txt`, puedes saltarla.
- **Colab:** descomenta `drive.mount(...)` y ajusta las rutas a tu carpeta de Drive.
- El INE y la GVA actualizan sus datos, y OSM cambia continuamente. Al re-ejecutar aparecerán periodos y registros más recientes, así que las cifras no coincidirán exactamente con las de la tabla.

### Limitaciones

- La estimación de excursionistas aplica a Torrevieja el ratio **nacional** de FRONTUR, que solo existe desde enero de 2024. Para meses anteriores se asume 0.
- Los turistas del INE se miden en alojamientos reglados, así que quien se aloja en viviendas no registradas o en segundas residencias queda infraestimado.
- El registro GVA no indica bajas y el INE no da la localización: ninguna fuente por sí sola describe bien la oferta de VUT.
- La cobertura de POIs depende de lo que los usuarios suben a OpenStreetMap.
- Los controles microbiológicos solo cubren la temporada de baño y se copiaron a mano.
- El notebook exporta los CSV de POIs al directorio de trabajo, pero en el reto 4 los lee de `data/reto2-4/`.

### Autoría

**Lucila Vázquez Soriano**. Práctica 3 de la asignatura *Minería de Datos* del Máster Universitario en Ciencia de Datos (Universidad de Alicante), 2026, realizada en equipo.

### Licencia

Código bajo licencia [MIT](LICENSE). Los datos de `data/` mantienen la licencia de sus fuentes: INE, GVA y OpenStreetMap (© colaboradores de OpenStreetMap, ODbL).

---

## English

### Problem

Torrevieja (Alicante, Spain) has about 98,500 registered residents, but the population actually present in summer is several times larger. If public services (water, waste, transport, health) are sized on the census figure, they fall short. This project combines open data to **estimate the real population month by month** and analyse the impact of tourism through four challenges:

1. **Real population** (effective demand): census + tourists + estimated day-trippers.
2. **Seasonality and urban structure**: population peaks and troughs, street network and points of interest (POIs) from OpenStreetMap.
3. **Tourist dwellings (VUT)**: supply according to the Valencian regional registry (GVA) and according to INE.
4. **Sustainability**: an environmental pressure index, climate, and microbiological bathing-water quality at the beaches.

### Data

| Challenge | Source | In the repo |
|---|---|---|
| 1 | INE (Spanish Statistics Office): municipal census ([t=2856](https://www.ine.es/jaxiT3/Tabla.htm?L=0&t=2856)), international ([t=52048](https://www.ine.es/jaxiT3/Tabla.htm?t=52048)) and domestic ([t=53002](https://www.ine.es/jaxiT3/Tabla.htm?t=53002)) tourists by municipality | `data/reto1/reto1_*.csv` |
| 1 | INE: FRONTUR, monthly tourists and day-trippers in Spain, Jan 2024 – Jan 2026 ([press annexes](https://www.ine.es/prensa/anexo_tablas/es/)) | `data/reto1/FRONTUR*.xlsx` |
| 2 | OpenStreetMap via OSMnx and the Overpass API (© OpenStreetMap contributors, ODbL) | Downloaded at runtime; exported POIs in `data/reto2-4/torrevieja_pois_*.csv` |
| 3 | GVA: [tourist dwellings registry](https://dadesobertes.gva.es/dataset/tur-gestur-vt) | **No.** Downloaded with `download_data.py` |
| 3 | INE: experimental tourist-dwelling statistics ([t=39363](https://www.ine.es/jaxiT3/Tabla.htm?t=39363), [t=39366](https://www.ine.es/jaxiT3/Tabla.htm?t=39366), [tables](https://www.ine.es/experimental/viv_turistica/exp_viv_turistica_tablas.htm)) | **No.** Downloaded with `download_data.py` |
| 4 | Spanish Ministry of Health, [Náyade](https://nayadeciudadano.sanidad.gob.es/Splayas/ciudadano/ciudadanoVerZonaAction.do): *E. coli* and enterococci checks per beach, copied manually | `data/reto2-4/microbios.csv` |
| 4 | [Open-Meteo](https://open-meteo.com/) Archive API: temperature and precipitation (no API key) | Downloaded at runtime |

Challenge 3 data is not versioned: it takes about 50 MB and the GVA registry lists individual dwellings with address and cadastral reference. For the same reason, notebook outputs that displayed individual records have been omitted in the published version. Aggregate statistics are kept.

### Approach

- **Challenge 1.** `Population(month) = census(year) + tourists(month) + day-trippers(month)`. Day-trippers are estimated by applying the national FRONTUR day-tripper/tourist ratio to Torrevieja. An uncertainty band is computed from the mean ± std of that ratio.
- **Challenge 2.** A seasonal index per month. The street network comes from OSMnx with consolidated intersections. Relevant POIs are snapped to the nearest node, and their concentration is measured with a grid and the HHI index.
- **Challenge 3.** The GVA registry is cleaned (duplicates, types), then registration trends and distribution by street are analysed. These are compared with the INE series (dwellings, places, and % of all dwellings).
- **Challenge 4.** An environmental pressure index (0.75 × mobility demand + 0.25 × VUT places, both normalized), crossed with climate data and the beach microbiology checks.
- **Dashboard.** `dashboard/torrevieja_dashboard.html` is an interactive Plotly graph of the street network with its POIs. GitHub does not render HTML: download it and open it in a browser.

### Results

Values taken from the notebook outputs.

| Indicator | Value |
|---|---|
| Registered population (1 Jan 2025) | 98,533 |
| Estimated mean population in the peak month (August) | 316,989 |
| Estimated mean population in the trough month (February) | 136,120 |
| Peak / trough ratio | 2.33 |
| Day-tripper/tourist ratio (FRONTUR, Jan 2024 – Jan 2026) | 0.498 ± 0.088 |
| OSM street network | 21,569 nodes → 4,084 after consolidation |
| Relevant POIs / nodes with POIs | 2,817 / 1,350 (top: parking 957, parks 453, restaurants 325) |
| POI spatial concentration (HHI, 341 cells) | 0.0135 |
| VUT in the GVA registry / places | 9,999 / 39,531 (mean 3.95 places and 73.9 m²) |
| VUT according to INE, peak → latest | 5,411 (Aug 2024) → 3,647 (Nov 2025) |
| VUT as % of all dwellings (INE) | 4.41% (Aug 2024) → 2.97% (Nov 2025) |

Takeaways:

- The population present in summer reaches **more than 3×** the registered population, so planning on census figures undersizes services.
- POIs are not very concentrated across the municipality as a whole, but both POIs and VUT cluster along the coastline.
- The GVA registry only accumulates registrations (no deregistrations), while INE does capture declines. The two sources are complementary but do not match.
- Months with more tourist activity coincide with higher *E. coli* and enterococci levels at the beaches. No beach was ever closed, and the relationship observed is a correlation, not proof of causation.

### Repository layout

```
torrevieja_analysis.ipynb     # full analysis (challenges 1–4 and limitations)
download_data.py              # downloads Challenge 3 data (GVA + INE)
data/
  reto1/                      # census, municipal tourism and FRONTUR (INE)
  reto2-4/                    # POIs exported from OSM and beach water checks
dashboard/
  torrevieja_dashboard.html   # interactive street-network and POI graph
requirements.txt
```

### How to reproduce

Requirements: Python 3.12 and an internet connection (OSM, Overpass and Open-Meteo are queried live).

```bash
git clone https://github.com/lvs42/torrevieja-tourism-analysis.git
cd torrevieja-tourism-analysis
python -m venv .venv
# Windows: .venv\Scripts\activate    ·    Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
pip install jupyter
python download_data.py            # Challenge 3 data (~50 MB)
jupyter notebook torrevieja_analysis.ipynb
```

- Launch Jupyter from the repository root, because paths are relative (`data/...`).
- The public Overpass server sometimes returns `502 … at capacity`. If that happens, wait a few minutes and re-run the cell.
- The `!pip install osmnx` cell is meant for Colab; skip it if you installed `requirements.txt`.
- **Colab:** uncomment `drive.mount(...)` and adjust the paths to your Drive folder.
- INE and GVA update their data and OSM changes continuously. A re-run will include newer periods and records, so the numbers will not match the table exactly.

### Limitations

- The day-tripper estimate applies the **national** FRONTUR ratio to Torrevieja, and that ratio only exists from January 2024; earlier months assume 0.
- INE tourist counts are based on registered accommodation, so people staying in unregistered dwellings or second homes are underestimated.
- The GVA registry does not record deregistrations and INE gives no locations, so neither source alone describes the VUT supply well.
- POI coverage depends on what users have mapped in OpenStreetMap.
- The microbiology checks only cover the bathing season and were copied by hand.
- The notebook exports the POI CSVs to the working directory but reads them from `data/reto2-4/` in Challenge 4.

### Authors

**Lucila Vázquez Soriano**. Assignment 3 of the *Data Mining* course, MSc in Data Science (University of Alicante), 2026, carried out as a team project.

### License

Code released under the [MIT License](LICENSE). The data in `data/` keeps the license of its sources: INE, GVA and OpenStreetMap (© OpenStreetMap contributors, ODbL).
