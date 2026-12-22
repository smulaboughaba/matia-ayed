# Informe de fallos y propuestas de mejora · Grupo 3

## 1. Qué hemos analizado

- **Carpeta de imágenes:** `dataset_clean` (configurada en local mediante `config_local.py`, 1,2 GB, 743 archivos).
- **Excel (versión del campus virtual):** `matIA-Data Set.xlsx` (configurado en local mediante `config_local.py`, 12 hojas).
- **Fecha y comandos ejecutados (2026-12-22):**
  - `python3 retos_resolucion/reto0_comprobar.py` (0,04 s aprox.)
  - `python3 retos_resolucion/reto1_contar.py` (0,215 s)
  - `python3 retos_resolucion/reto2_depurar.py` (0,109 s)
  - `python3 retos_resolucion/reto3_cajas.py` (0,088 s)
  - `bash herramienta/listar_archivos.sh "<RUTA_LOCAL>/dataset_clean" resultados/inventario.csv` (0,141 s)
  - `python3 retos_resolucion/reto4_imagenes.py` (0,045 s)
  - `python3 retos_resolucion/reto5_cruzar.py` (0,129 s)

> **Nota de privacidad:** Este informe recoge únicamente **cifras agregadas, porcentajes y tablas resumen**, sin incluir identificadores reales (`id_material`, `codigo_material`), nombres reales de cajas, filas del Excel del hospital ni nombres de archivo individuales.

---

## 2. Resultados principales

### Reto 1 · Recuento sin depurar (`Materiales`: 208 registros)

| Columna | Valores distintos | Vacíos | Repetidos | Comparaciones (ingenuo) | Pasos (diccionario) |
|---|---|---|---|---|---|
| `id_material` | 208 | 0 | 0 | 64.792 | 208 |
| `codigo_material` | 206 | 2 | 0 | 64.558 | 208 |
| `Descripcion_material_hqsmlg` | 79 | 26 | 29 | 26.168 | 208 |

- **Rendimiento (10.400 valores, columna de códigos ×50):** algoritmo ingenuo `0,1107 s` frente a diccionario `0,0008 s` (~138× más rápido).
- **Por qué hay categorías «repetidas» que no son un error:** `Descripcion_material_hqsmlg` representa la familia/categoría del instrumento, por lo que distintos materiales válidos (diferentes tamaños o referencias) comparten la misma categoría.

### Reto 2 · Depuración y similitud

| Indicador | Antes | Después de normalizar |
|---|---|---|
| Códigos distintos (sin vacíos) | 206 | 206 |
| Códigos vacíos | 2 | 2 |
| Códigos repetidos | 0 | 0 |
| Categorías distintas | 79 | 79 |
| Materiales sin categoría | 26 | 26 |

- **Cambios al normalizar:** 1 código cambia por formato (espacios/mayúsculas/`.0`).
- **Formato no estándar:** 15 códigos no siguen el patrón habitual del fabricante.
- **Similitud (`parecidas`, 3.081 comparaciones, umbral `0,85`):** 16 parejas candidatas. Algunas corresponden a posibles erratas tipográficas (plural/singular o letra cambiada) y otras a variantes legítimas de un mismo tipo de instrumento (p. ej. distinto tamaño, forma o «con/sin» característica); la decisión final corresponde a personal clínico o responsable del catálogo, no al algoritmo.
- **Límite del método de similitud:** no detecta erratas con similitud inferior al umbral (`< 0,85`), palabras cortas muy alteradas ni errores semánticos (asignar el nombre de otro instrumento distinto).
- **Descripciones técnicas repetidas:** 1 descripción completa (`Descripcion_material`) aparece asociada a más de un `id_material`.

### Reto 3 · Piezas por caja

- **Totales globales:** 9 hojas `Caja ...` con contenido (más 1 hoja vacía `Caja `); **463 piezas** calculadas en total; **179 de 208** materiales aparecen en alguna caja y **29** no están en ninguna caja.
- **Coincidencia con totales escritos a mano:** de las 9 cajas con datos, **7 coinciden** exactamente y **2 no coinciden** (40 calculadas vs 43 escritas; 20 calculadas vs 21 escritas). La diferencia se explica por las filas con referencias inexistentes en `Materiales` que el script descarta al no poder resolverlas.
- **Hoja `Cajas`:** 2 códigos de caja repetidos en `Cajas` y 1 hoja de composición que no está declarada en `Cajas`.

### Reto 4 · Inventario de imágenes (`dataset_clean`)

- **Archivos inventariados:** 743 archivos en total (`375` imágenes, `367` etiquetas `.txt` y `1` `data.yaml`).
- **Reparto de imágenes:** `train`: 262 · `valid`: 75 · `test`: 38.
- **Códigos en nombres de archivo:** 5 códigos distintos detectados siguiendo el patrón `hash-CODIGO_indice_...`.
- **Emparejamiento:** **9 imágenes** sin etiqueta `.txt`; 0 etiquetas sin imagen; 0 nombres sin patrón.
- **Ampliación (`.txt` vacíos):** 4 de los 367 archivos `.txt` tienen 0 bytes (sin anotaciones).

### Reto 5 · Cruce entre Excel e imágenes

| Indicador | Valor | % |
|---|---|---|
| Códigos distintos en la tabla | 206 | — |
| Códigos distintos en los nombres de archivo | 5 | — |
| Códigos presentes en ambos | 3 | 1,5 % |
| Códigos de la tabla sin ninguna imagen | 203 | 98,5 % |
| Códigos en nombres de archivo que no están en la tabla | 2 | — |
| Imágenes totales | 375 | — |
| Imágenes cuyo código está en la tabla | 100 | 26,7 % |

---

## 3. Fallos encontrados

**Gravedad:** **alta** (rompe la traza o impide contar/entrenar correctamente), **media** (obliga a corregir a mano o revisar), **baja** (de forma).

| N.º | Fallo | Evidencia (cifra o patrón agregado) | Elementos afectados | Gravedad |
|---|---|---|---|---|
| 1 | Desalineación masiva entre catálogo e imágenes | Solo 3 de 206 códigos del Excel tienen fotos; 203 sin imágenes y 2 códigos de archivo ausentes en la tabla; 275 de 375 imágenes sin vínculo con la tabla | 203 códigos de tabla y 275 imágenes | Alta |
| 2 | Referencias en hojas de caja que no existen en `Materiales` | Incidencia `no existe en Materiales` en Reto 3; provoca descuadres entre piezas calculadas y total escrito en 2 cajas | 4 filas en hojas de caja (2 cajas afectadas) | Alta |
| 3 | Imágenes sin archivo de etiqueta `.txt` | Incidencia `imagen sin etiqueta .txt` en Reto 4 | 9 imágenes | Alta |
| 4 | Archivos de etiqueta `.txt` vacíos (0 bytes) | Comprobación adicional sobre los 367 `.txt` del inventario | 4 archivos `.txt` | Media |
| 5 | Materiales sin categoría (`Descripcion_material_hqsmlg` vacía) | Columna vacía en el recuento de Reto 1 y Reto 2 | 26 registros de `Materiales` | Media |
| 6 | Códigos de material vacíos en `Materiales` | `codigo_material` vacío en Reto 1 y Reto 2 | 2 registros de `Materiales` | Media |
| 7 | Posibles erratas o variantes entre categorías similares | Parejas con similitud `>= 0,85` en `parecidas()` (Reto 2) | 16 parejas de categorías | Media |
| 8 | Inconsistencias en la hoja `Cajas` | 2 códigos de caja repetidos en `Cajas` y 1 caja con hoja propia no declarada en `Cajas` | 3 incidencias de índice de cajas | Media |
| 9 | Códigos con formato distinto del estándar de fabricante | No cumplen el patrón 2 letras + 3 dígitos + 1 letra (+ 1 dígito opcional) en Reto 2 | 15 códigos | Baja |
| 10 | Filas de total mezcladas con datos en hojas de caja | Fila sin referencia con suma manual en la última fila de cada hoja `Caja ...` | 9 filas (1 por hoja de caja) | Baja |
| 11 | Hoja `Caja ` vacía y formato menor en códigos | 1 hoja sin filas (`Caja `), 1 código de material alterado al normalizar y 1 código de caja con espacios/minúsculas | 3 elementos | Baja |
| 12 | Descripción técnica duplicada para distintos `id_material` | Misma `Descripcion_material` normalizada en más de un registro | 1 pareja de registros | Baja |

---

## 4. Propuestas de mejora

| N.º de fallo | Propuesta | Quién la haría | Cómo comprobaríamos que funciona |
|---|---|---|---|
| 1 | Completar el catálogo con los 2 códigos de imagen faltantes (o corregir su nombre de archivo) y planificar captura de fotos para los códigos prioritarios sin imágenes | Hospital / Etiquetado | Ejecutar `reto5_cruzar.py`: `Códigos de los nombres que no están en la tabla` debe bajar a `0` y subir el `%` de imágenes vinculadas |
| 2 | Corregir las 4 referencias rotas en las hojas `Caja ...` o dar de alta los materiales faltantes en `Materiales` | Hospital (gestión de inventario) | Ejecutar `reto3_cajas.py`: `no existe en Materiales` = `0` y los totales calculados coincidirán con los totales escritos |
| 3 y 4 | Generar las anotaciones YOLO faltantes para las 9 imágenes sin `.txt` y revisar los 4 `.txt` de 0 bytes (etiquetar o marcar como fondo negativo si procede) | Equipo de etiquetado | Ejecutar `reto4_imagenes.py` y comprobar tamaño > 0 en los `.txt`: `imagen sin etiqueta .txt` = `0` |
| 5 y 6 | Rellenar `codigo_material` en los 2 registros vacíos y asignar categoría en los 26 registros sin `Descripcion_material_hqsmlg` | Hospital / Catálogo | Ejecutar `reto1_contar.py` y `reto2_depurar.py`: `Códigos vacíos` = `0` y `Materiales sin categoría` = `0` |
| 7 y 12 | Revisar manualmente las 16 parejas similares y la descripción duplicada para unificar erratas reales y mantener separadas las variantes distintas | Personal clínico + Equipo técnico | Volver a ejecutar `reto2_depurar.py` y verificar la reducción de parejas erróneas y descripciones duplicadas |
| 8, 10 y 11 | Eliminar duplicados en `Cajas`, añadir la caja faltante, quitar la hoja vacía `Caja `, mover los totales manuales a una celda resumen/fórmula fuera de la tabla y validar espacios/mayúsculas | Hospital / Equipo técnico | Ejecutar `reto3_cajas.py`: `0` cajas repetidas, `0` cajas no declaradas y `0` incidencias de formato |
| 9 | Documentar qué códigos de los 15 con formato distinto son referencias internas válidas y normalizar los que sean errores de formato | Hospital / Catálogo | Revisar el listado en `reto2_depurar.py` tras la limpieza |

---

## 5. Cómo lo hemos comprobado

- **`assert` que pasan:**
  - `herramienta/normalizar.py`: `pruebas_reto2()` y `pruebas_reto4()` (presente, ausente y vacío).
  - `retos_resolucion/reto1_contar.py`: `pruebas()` (`contar_diccionario`, `contar_ingenuo` y `repetidos` con presente, ausente y vacío).
  - `retos_resolucion/reto2_depurar.py`: `pruebas()` (`agrupar_variantes` y `parecidas` con presente, ausente y vacío).
  - `retos_resolucion/reto3_cajas.py`: `pruebas()` (`construir_indices`, `resolver` y `cantidad_valida` con id, código, ausente, vacío y ambigua).
  - `retos_resolucion/reto4_imagenes.py`: `pruebas()` (`analizar_inventario` con presente, ausente, imagen sin pareja y vacío).
  - `retos_resolucion/reto5_cruzar.py`: `pruebas()` (`cruzar` con presente, ausente y vacío).
- **Cifras comprobadas:**
  - Con `datos_ejemplo/`: todas las salidas de los retos 1–5 coinciden exactamente con los valores esperados en `docs/RETOS.md`.
  - Con datos reales (`config_local.py`): verificadas las sumas de filas (`208` en `Materiales`), archivos (`743` en `dataset_clean`: `375` imágenes + `367` `.txt` + `1` `data.yaml`) y los `.txt` de `0` bytes mediante script local en Python sobre `resultados/inventario.csv`.

---

## 6. Límites de la herramienta

Analizando únicamente el Excel y los nombres de archivo:
- **No verifica el contenido visual de las fotos** (si una foto está borrosa, mal recortada, tiene varios instrumentos o el código del nombre no coincide con el instrumento real fotografiado).
- **No valida la calidad de las cajas delimitadoras (*bounding boxes*) dentro de los `.txt`** (solo comprueba si existe el `.txt` y, en la ampliación, si está vacío, pero no si las coordenadas o clases YOLO son correctas).
- **No distingue erratas de variantes reales por contexto clínico** (`parecidas()` solo mide similitud de texto; una letra puede cambiar el instrumento o su tamaño).
- **No detecta errores en cantidades positivas válidas** (si en una hoja de caja pone `2` en lugar de `3`, la herramienta lo acepta como válido).

---

## 7. Uso de IA

- Se utilizó asistencia de IA para:
  - Revisar la estructura de paquetes, la conformidad con la rúbrica y documentar la auditoría en `docs/AUDITORIA_REVISOR.md`.
  - Completar las funciones `resolver()` y `cantidad_valida()` junto con sus `assert` en `retos_resolucion/reto3_cajas.py`.
  - Estructurar este informe a partir de **exclusivamente cifras agregadas y anónimas**, sin compartir en ningún momento el Excel real, identificadores ni filas del hospital.
- Todo el código y las cifras se han verificado ejecutando los scripts y sus `assert` en local tanto sobre `datos_ejemplo/` como sobre `config_local.py`.
