# Auditoría de Revisión · Grupo 3

**Revisor:** Samuel Mula Boughaba (`smulaboughaba`)  
**Alcance:** Retos 0, 1, 2, 3, 4 y 5 sobre `datos_ejemplo/` + Reto 6 sobre datos reales (cifras agregadas)  
**Commits revisados:** `be8df35`, `720d872`, `76c302f`, `848b70a`, `93548c1`, `daab6b5`, `4f27409` y `939f1de`

---

## 1. Convención de carpetas del grupo

El grupo mantiene dos carpetas de retos:
- `retos/`: enunciados originales con los `TODO` intactos como referencia.
- `retos_resolucion/`: carpeta de trabajo donde se implementan y prueban las soluciones.
- `herramienta/normalizar.py` y `herramienta/listar_archivos.sh`: utilidades compartidas que se completan según los retos.

> **Nota de rúbrica:** La guía oficial (`docs/RETOS.md`) referencia `retos/retoN_….py`. Al entregar o defender la práctica, se debe indicar que las soluciones ejecutables de cada reto están en `retos_resolucion/retoN_….py` (además de `herramienta/`).

---

## 2. Revisión por criterios de la rúbrica

| Criterio | Estado | Evidencia / Observaciones |
|---|---|---|
| **Puesta en marcha y `GRUPO.md`** | ✅ Conforme | `GRUPO.md` completo con los 3 integrantes, usuarios de GitHub y papeles del Reto 1. `reto0_comprobar.py` pasa en `retos/` y `retos_resolucion/`. |
| **Privacidad y `.gitignore`** | ✅ Conforme | No se ha subido `config_local.py`, ningún `.xlsx` real ni `resultados/`. |
| **Bucles explícitos y una idea por función** | ✅ Conforme | `contar_diccionario`, `repetidos`, `agrupar_variantes`, `parecidas` y `herramienta/normalizar.py` usan bucles explícitos claros y funciones de única responsabilidad. |
| **`assert` de presente, ausente y vacío** | ✅ Corregido | Faltaban los casos ausente/vacío en `repetidos()` (`reto1_contar.py`) y el caso ausente en `parecidas()` (`reto2_depurar.py`); añadidos en `retos_resolucion/`. `pruebas_reto2()` ya los cubría. |
| **Valores esperados (Reto 1)** | ✅ Conforme | 19 registros; `id_material`: 18 distintos, repetido `ej013` (508 comparaciones ingenuo vs 19 pasos diccionario); `codigo_material`: 17 distintos, 1 vacío, repetido `QF200R`. |
| **Valores esperados (Reto 2)** | ✅ Conforme | Cambian `QC102R` y `QH110R`; categorías: 16 → 14; variantes `MOSQUITO CURVO` y `PINZA DISECCION`; parecidas `CLAMP VASCULAR`–`CLAN VASCULAR` (`0.89`) y `TIJERA MAYO CURVA`–`TIJERAS MAYO CURVA` (`0.97`); formato distinto `8393184`; descripción repetida `ej006, ej009`. |
| **Reto 3 · Índices (`construir_indices`)** | ✅ Conforme | Implementado en `93548c1` (Gonzalo): bucles explícitos, `strip()` en `id_material`, `normalizar_codigo()` en `codigo_material` y lista por código para detectar referencias ambiguas. |
| **Reto 3 · Resolución, validación y `assert`** | ✅ Completado | `resolver()`, `cantidad_valida()` y los `assert` adicionales (vacío, referencia ambigua, cantidad negativa y con espacios) quedaban pendientes a propósito para completarlos en el turno del Revisor (Samuel); ya implementados en `retos_resolucion/reto3_cajas.py`. |
| **Valores esperados (Reto 3)** | ✅ Conforme | `CG-A`: 8 piezas (escrito: 12); `CG-B`: 7 piezas (escrito: 8); `CG-A` repetida en `Cajas`; `CG-B` no declarada en `Cajas`; incidencias: 2 no existen, 2 cantidades no válidas, 2 filas de total, 1 referencia ambigua, 1 código de caja con espacios/minúsculas y 1 línea repetida. |
| **Reto 4 · Inventario Bash y `codigo_de_nombre`** | ✅ Conforme | Completados en `daab6b5` (MAVA): `herramienta/listar_archivos.sh` genera `inventario.csv` (`carpeta,subcarpeta,nombre,base,extension`) y resúmenes en terminal; `codigo_de_nombre()` en `herramienta/normalizar.py` reutiliza `normalizar_codigo()` y pasa `pruebas_reto4()`. |
| **Reto 4 · Análisis de inventario (`analizar_inventario`)** | ✅ Conforme | Completado en `4f27409` (Gonzalo): bucles explícitos, diferencia de conjuntos `bases_imagen - bases_etiqueta` y viceversa, `assert` de presente, ausente, imagen sin pareja y vacío. |
| **Valores esperados (Reto 4)** | ✅ Conforme | 22 archivos y 11 imágenes; `QB003R`: 3/3, `QH110R`: 3/2, `QC101R`: 1/2; 2 imágenes sin etiqueta `.txt`, 1 nombre sin patrón y 1 etiqueta sin imagen. |
| **Reto 5 · Cruce con conjuntos (`cruzar`)** | ✅ Conforme | Completado en `939f1de` (MAVA): operaciones `&` y `-` sobre conjuntos con salida ordenada; `assert` de presente, ausente y vacío superados. |
| **Valores esperados (Reto 5)** | ✅ Conforme | 17 códigos en tabla, 6 en nombres, 4 en los dos (`QB003R`, `QC101R`, `QF200R`, `QH110R`), 13 solo en tabla, `IMG` y `NB114R` solo en archivos; 8 de 11 imágenes (72,7 %) con código en tabla. |
| **Reto 6 · Informe con datos reales** | ✅ Completado | Ejecutados Retos 0–5 con `config_local.py` (sin subir datos reales ni `resultados/`). Completado `docs/INFORME_FALLOS_MEJORAS.md` exclusivamente con cifras agregadas y anónimas (sin identificadores ni filas del hospital). |

---

## 3. Verificación ejecutada

Comandos ejecutados tras la revisión sobre `config_ejemplo.py`:
- `python3 retos/reto0_comprobar.py` → OK
- `python3 retos_resolucion/reto0_comprobar.py` → OK
- `python3 retos_resolucion/reto1_contar.py` → `assert` OK, salida conforme a `docs/RETOS.md`
- `python3 retos_resolucion/reto2_depurar.py` → `assert` OK, salida conforme a `docs/RETOS.md`
- `python3 retos_resolucion/reto3_cajas.py` → `assert` OK, salida conforme a `docs/RETOS.md`
- `bash herramienta/listar_archivos.sh datos_ejemplo/dataset_mini resultados/inventario.csv` → OK (22 archivos)
- `python3 retos_resolucion/reto4_imagenes.py` → `assert` OK, salida conforme a `docs/RETOS.md`
- `python3 retos_resolucion/reto5_cruzar.py` → `assert` OK, salida conforme a `docs/RETOS.md`

