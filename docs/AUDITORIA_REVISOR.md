# Auditoría de Revisión · Grupo 3

**Revisor:** Samuel Mula Boughaba (`smulaboughaba`)  
**Alcance:** Retos 0, 1 y 2 sobre los datos de ejemplo (`datos_ejemplo/`)  
**Commits revisados:** `be8df35`, `720d872` y `76c302f`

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
| **Retos 3–5 en `retos_resolucion/`** | ⏳ Pendiente (esperado) | Conservan sus `TODO` sin implementar para respetarlos en los siguientes turnos. |

---

## 3. Verificación ejecutada

Comandos ejecutados tras la revisión sobre `config_ejemplo.py`:
- `python3 retos/reto0_comprobar.py` → OK
- `python3 retos_resolucion/reto0_comprobar.py` → OK
- `python3 retos_resolucion/reto1_contar.py` → `assert` OK, salida conforme a `docs/RETOS.md`
- `python3 retos_resolucion/reto2_depurar.py` → `assert` OK, salida conforme a `docs/RETOS.md`

