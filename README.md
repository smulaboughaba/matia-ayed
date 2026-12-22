<p align="center">
  <img src="docs/assets/hero_matia.gif" alt="MatIA · Surgical Data & Vision Pipeline · Grupo 3" width="100%" />
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3" />
  <img src="https://img.shields.io/badge/Bash-4EAA25?style=for-the-badge&logo=gnubash&logoColor=white" alt="Bash" />
  <img src="https://img.shields.io/badge/Retos_0--6-Completados-10B981?style=for-the-badge" alt="Retos completados" />
  <img src="https://img.shields.io/badge/Asserts-Passing-0060AB?style=for-the-badge" alt="Asserts Passing" />
  <img src="https://img.shields.io/badge/Privacidad-100%25_Anonimizado-0EA5E9?style=for-the-badge" alt="Privacidad" />
</p>

> [!IMPORTANT]
> **Convención de carpetas del Grupo 3:** conservamos [`retos/`](retos/) con los enunciados y `TODO` originales intactos, y desarrollamos todas las soluciones ejecutables en [`retos_resolucion/`](retos_resolucion/) junto con las utilidades compartidas de [`herramienta/`](herramienta/). No se ha subido ningún dato real del hospital a GitHub.

---

## De qué trata el proyecto

El proyecto **MatIA** busca contar el instrumental quirúrgico a partir de fotos. Antes de entrenar ningún modelo de visión por computador es imprescindible **entender, auditar y depurar los datos** de partida: la tabla de materiales y cajas del hospital (Excel) y el conjunto de imágenes con sus etiquetas YOLO.

En este repositorio del **Grupo 3** ([`GRUPO.md`](GRUPO.md)) hemos construido reto a reto la herramienta completa de diagnóstico y el informe final sobre los datos reales.

<p align="center">
  <img src="docs/assets/bento_matia.gif" alt="Métricas clave y topología 3D del proyecto" width="100%" />
</p>

---

## Flujo de trabajo (Pipeline)

```mermaid
flowchart LR
    A["Excel + Imágenes"] --> B["Retos 1–2<br/>Recuento O(n) y Normalización"]
    B --> C["Reto 3<br/>Índices y Piezas por Caja"]
    A --> D["Reto 4<br/>Inventario Bash + Patrones"]
    C --> E["Reto 5<br/>Cruce con Conjuntos"]
    D --> E
    E --> F["Reto 6<br/>Informe de Fallos Anonimizado"]
```

---

## Estado de los retos y entregables

| Reto | Descripción | Código / Documento | Estado |
|---|---|---|---|
| **Reto 0** | Comprobar configuración, hojas del Excel y archivos | [`retos_resolucion/reto0_comprobar.py`](retos_resolucion/reto0_comprobar.py) · [`GRUPO.md`](GRUPO.md) | ✅ Completado |
| **Reto 1** | Recuento eficiente (`O(n·k)` vs `O(n)`) y repetidos | [`retos_resolucion/reto1_contar.py`](retos_resolucion/reto1_contar.py) | ✅ Completado |
| **Reto 2** | Normalización de códigos/textos, formato y similitud | [`herramienta/normalizar.py`](herramienta/normalizar.py) · [`retos_resolucion/reto2_depurar.py`](retos_resolucion/reto2_depurar.py) | ✅ Completado |
| **Reto 3** | Índices, resolución de referencias y piezas por caja | [`retos_resolucion/reto3_cajas.py`](retos_resolucion/reto3_cajas.py) | ✅ Completado |
| **Reto 4** | Inventario Bash y emparejamiento de imágenes/etiquetas | [`herramienta/listar_archivos.sh`](herramienta/listar_archivos.sh) · [`retos_resolucion/reto4_imagenes.py`](retos_resolucion/reto4_imagenes.py) | ✅ Completado |
| **Reto 5** | Cruce con conjuntos entre Excel e imágenes | [`retos_resolucion/reto5_cruzar.py`](retos_resolucion/reto5_cruzar.py) | ✅ Completado |
| **Reto 6** | Informe de fallos y mejoras con datos reales (anonimizado) | [`docs/INFORME_FALLOS_MEJORAS.md`](docs/INFORME_FALLOS_MEJORAS.md) | ✅ Completado |

### Documentación del grupo
- [`docs/INFORME_FALLOS_MEJORAS.md`](docs/INFORME_FALLOS_MEJORAS.md) — Informe final de fallos, gravedad, propuestas de mejora y límites (cifras agregadas).
- [`docs/AUDITORIA_REVISOR.md`](docs/AUDITORIA_REVISOR.md) — Auditoría por criterios de la rúbrica, cobertura de `assert` y privacidad.
- [`docs/RESUMEN_RETOS.md`](docs/RESUMEN_RETOS.md) — Mapa de dependencias y solapamientos entre scripts.
- [`docs/RETOS.md`](docs/RETOS.md) y [`docs/FORK_Y_GIT.md`](docs/FORK_Y_GIT.md) — Enunciados oficiales y guía de trabajo en Git.
- [`docs/extras/README.md`](docs/extras/README.md) — *Add-on (Easter Egg)*: generador interactivo de topología 3D anonimizada en Three.js ([`topologia_3d.py`](docs/extras/topologia_3d.py)).

---

## Estructura del repositorio

```text
herramienta/        lector_excel.py, configuracion.py, utiles.py, graficos.py   (base)
                    normalizar.py, listar_archivos.sh                           (Retos 2 y 4)
retos/              reto0_comprobar.py … reto5_cruzar.py                        (enunciados originales)
retos_resolucion/   reto0_comprobar.py … reto5_cruzar.py                        (soluciones del grupo)
docs/               INFORME_FALLOS_MEJORAS.md · AUDITORIA_REVISOR.md · RESUMEN_RETOS.md
                    assets/hero_matia.gif · assets/bento_matia.gif
datos_ejemplo/      Excel e imágenes inventados para programar y pasar los assert
resultados/         salidas generadas en local (ignorado por Git)
```

---

## Puesta en marcha y ejecución

Funciona desde el primer momento con los **datos de ejemplo inventados** de `datos_ejemplo/`. Solo necesita Python 3 (biblioteca estándar) y Bash (Git Bash en Windows).

<details>
<summary><strong>Ver comandos de ejecución (datos de ejemplo y datos reales)</strong></summary>

```bash
git clone https://github.com/smulaboughaba/matia-ayed
cd matia-ayed

# 1. Comprobar entorno (Reto 0)
python3 retos_resolucion/reto0_comprobar.py     # Windows: py -3 retos_resolucion/reto0_comprobar.py

# 2. Ejecutar Retos 1, 2 y 3
python3 retos_resolucion/reto1_contar.py
python3 retos_resolucion/reto2_depurar.py
python3 retos_resolucion/reto3_cajas.py

# 3. Ejecutar Retos 4 y 5 (el Reto 5 necesita resultados/inventario.csv del Reto 4)
bash herramienta/listar_archivos.sh datos_ejemplo/dataset_mini resultados/inventario.csv
python3 retos_resolucion/reto4_imagenes.py
python3 retos_resolucion/reto5_cruzar.py
```

### Datos reales (solo en local, nunca en GitHub)

```bash
cp config_ejemplo.py config_local.py          # editar RUTA_EXCEL y RUTA_IMAGENES
python3 retos_resolucion/reto0_comprobar.py   # debe indicar: config_local.py (datos reales)
```

</details>

---

## Normas y privacidad cumplidas

- **Calidad de código:** bucles explícitos, una idea por función y `assert` de **presente, ausente y vacío** en todas las funciones.
- **Trabajo en equipo:** rotación de papeles (**Conductor**, **Copiloto**, **Revisor**) y commits por turno.
- **Privacidad estricta:** `config_local.py`, los archivos Excel/CSV reales y `resultados/` están bloqueados en [`.gitignore`](.gitignore). En el repositorio y en [`docs/INFORME_FALLOS_MEJORAS.md`](docs/INFORME_FALLOS_MEJORAS.md) no figura ningún identificador real, nombre de caja ni fila del hospital.
