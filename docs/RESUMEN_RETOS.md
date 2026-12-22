# Resumen de los retos y dónde se solapan

Apuntes rápidos sobre qué hace cada script y qué partes se repiten o dependen unas de otras. Como referencia usamos `retos_resolucion/` y `herramienta/` (los archivos de `retos/` los dejamos tal cual vienen con los TODO).

## Qué hace cada uno

- **Reto 0 (`reto0_comprobar.py`)**
  Ya venía hecho. Comprueba si está cargando `config_ejemplo.py` o `config_local.py`, lista las hojas del Excel con su número de filas y cuenta cuántos ficheros hay en la carpeta de imágenes. Sirve solo para confirmar que las rutas están bien antes de empezar.

- **Reto 1 (`reto1_contar.py`)**
  Lee `Materiales` sin limpiar nada y cuenta cuántas veces salen `id_material`, `codigo_material` y `Descripcion_material_hqsmlg`. Compara hacerlo a lo bruto con listas (`contar_ingenuo`, orden n*k) frente a una pasada con diccionario (`contar_diccionario`, orden n), y saca los repetidos quitando vacíos. Al final repite la columna de códigos 50 veces para medir el tiempo de cada método. Guarda `reto1_recuento.md` y `reto1_categorias.csv`.

- **Reto 2 (`reto2_depurar.py` + `herramienta/normalizar.py`)**
  Aquí entran las tres funciones de limpieza en `normalizar.py`: `normalizar_codigo` (espacios, mayúsculas y quitar el `.0` cuando Excel lo mete como número), `normalizar_texto` (espacios, mayúsculas, quitar tildes y dobles espacios) y `es_codigo_fabricante` (patrón 2 letras, 3 números, 1 letra y otra cifra opcional).
  Con eso, `reto2_depurar.py` vuelve a mirar los códigos y categorías de `Materiales`, agrupa variantes que al normalizar dan lo mismo (`agrupar_variantes`), busca parejas de categorías parecidas con `SequenceMatcher` usando umbral 0.85 (`parecidas`) y saca también los códigos que no siguen el formato habitual y las descripciones repetidas. Genera `reto2_depuracion.md` y `reto2_categorias_normalizadas.csv`.

- **Reto 3 (`reto3_cajas.py`)**
  Lee `Materiales`, la hoja `Cajas` y todas las hojas que empiezan por `Caja `. Crea dos índices (`por_id` y `por_codigo`, guardando una lista en `por_codigo` por si algún código sale más de una vez) para resolver cada fila mirando primero por id y luego por código normalizado. Valida las cantidades con `cantidad_valida` (dígitos y > 0), suma piezas por caja y unidades por material, y lo contrasta con el total escrito a mano en la hoja. Apunta incidencias (referencia que no existe o ambigua, línea duplicada en la caja, cantidad rara, fila de total metida entre datos, código de caja con espacios/minúsculas, hoja vacía, cajas sin declarar en `Cajas` o repetidas allí) y qué materiales no aparecen en ninguna caja. Saca `reto3_cajas.md`, `reto3_incidencias.csv` y `reto3_unidades_por_material.csv`.

- **Reto 4 (`herramienta/listar_archivos.sh` + `codigo_de_nombre` + `reto4_imagenes.py`)**
  Tiene dos pasos. Primero el script en Bash recorre la carpeta de imágenes y escribe `resultados/inventario.csv` con `carpeta,subcarpeta,nombre,base,extension`, además de imprimir el resumen por consola. Luego en Python se completa `codigo_de_nombre` en `herramienta/normalizar.py` (para el formato `hash-CODIGO_indice_...`, reutilizando `normalizar_codigo`). `analizar_inventario` lee ese CSV, cuenta imágenes (`JPG`/`JPEG`/`PNG` en `images`) y etiquetas (`TXT` en `labels`) por código, reparte por carpeta (`train`, `valid`, `test`) y por diferencia de conjuntos detecta imágenes sin `.txt`, `.txt` sin imagen y nombres que no encajan en el patrón. Deja `reto4_imagenes.md` y `reto4_problemas_archivos.csv`.

- **Reto 5 (`reto5_cruzar.py`)**
  Usa el `resultados/inventario.csv` del reto 4 y la hoja `Materiales`. Con conjuntos (`&` y `-`) en `cruzar()` saca qué códigos están en ambos sitios, cuáles solo en el Excel (sin fotos) y cuáles solo en los nombres de archivo (no están en la tabla). También calcula cuántas imágenes quedan vinculadas con la tabla y compara el número de fotos real con la columna `fotos` del Excel. Saca `reto5_cruce.md` y `reto5_cruce_por_codigo.csv`.

- **Reto 6 (`docs/INFORME_FALLOS_MEJORAS.md`)**
  No lleva código. Es rellenar el informe con los resultados reales que vayan dando los retos anteriores (solo cifras y resúmenes, nada de copiar filas del Excel del hospital), indicando gravedad, propuestas y límites de la herramienta.

(Además está `herramienta/graficos.py`, opcional y ya hecho, que lee `reto3_unidades_por_material.csv` y `reto5_cruce_por_codigo.csv` para sacar tres PNG.)

## Dónde se solapan

Hay partes que solo dependen de la anterior y otras que directamente hacen trabajo parecido o tocan el mismo archivo:

- **Reto 1 y Reto 2 (los que más se pisan):** los dos leen `Materiales` y cuentan códigos distintos, vacíos, repetidos y categorías distintas. El 1 lo hace en bruto y compara tiempos; el 2 lo repite ya normalizado para ver la diferencia. De hecho, en el reto 2 los códigos repetidos se calculan aparte con un diccionario `vistos` en vez de tirar de `repetidos()` del reto 1.
- **Reto 0 y Reto 4:** ambos recorren la carpeta de imágenes para contar archivos. El 0 solo da el total para comprobar la ruta y el 4 ya los clasifica en el CSV por extensión y carpeta.
- **Reto 2, Reto 3 y Reto 5:** los tres trabajan sobre los códigos normalizados de `Materiales` y controlan cosas parecidas. El 2 mira cuáles cambian al normalizar y cuáles se repiten; el 3 repite el chequeo de espacios/minúsculas sobre `codigo_caja` y monta `por_codigo` con listas (que en la práctica vuelve a pillar repetidos como referencias ambiguas); el 5 vuelve a indexar `Materiales` por código normalizado, aunque ahí lo hace más simple con `setdefault` quedándose solo con el primero en vez de usar `construir_indices` del 3.
- **Reto 4 y Reto 5:** el 5 importa `leer_inventario` y `analizar_inventario` del 4 y vuelve a pasar por todo `resultados/inventario.csv`. En su tabla final también repite el conteo de imágenes por código, pero cruzándolo con si aparece en el Excel y con la columna `fotos`.
- **Reto 2 y Reto 4 en `normalizar.py`:** no hacen la misma tarea, pero los dos editan el mismo archivo (`herramienta/normalizar.py`). El 2 mete las tres funciones de limpieza y el 4 añade `codigo_de_nombre` (que además llama a `normalizar_codigo`).

## Qué no se pisa

- **Reto 3** es el único que toca las hojas `Cajas` y `Caja ...`. Solo importa `normalizar_codigo` y `pruebas_reto2` del 2; ni depende del 4 ni lo usa el 5.
- **Reto 4** es el único con Bash y el único que empareja `.jpg` y `.txt`.
- **Reto 6** simplemente junta lo que sale del 1 al 5.

## Para organizarnos

El reto 3 se puede ir haciendo en cuanto esté listo `normalizar_codigo`, a la vez que otro del grupo saca `listar_archivos.sh` del reto 4. Donde hay que avisarse antes de subir cambios es en `herramienta/normalizar.py` para no chocar entre el reto 2 y el 4, y recordar que el 5 no arranca sin haber generado antes `resultados/inventario.csv` en el 4.
