# Add-on · Topología 3D y Visualización (`Easter Egg`)

Este directorio contiene un pequeño extra técnico opcional fuera de los retos obligatorios: una visualización **3D en Three.js** construida **exclusivamente con las cifras agregadas y anonimizadas** del estudio (sin ningún identificador, nombre de caja ni archivo real).

## Cómo se corresponde el grafo 3D con los datos reales

El grafo de `docs/assets/bento_matia.gif` y de [`topologia_3d.py`](topologia_3d.py) representa fielmente la estructura hallada en el análisis:

- **Clúster izquierdo (azul `#38BDF8`, 9 nodos):** las **9 cajas con composición** (`Caja ...`) del Excel real.
- **Clúster central (24 nodos proporcionales a 208):** los **208 registros** de `Materiales` (en gris claro los `179` asignados a alguna caja; en gris oscuro los `29` sin caja).
- **Clúster derecho (5 nodos):** los **5 códigos** detectados en `dataset_clean`:
  - **3 nodos verdes (`#34D399`):** los 3 códigos presentes tanto en la tabla como en las imágenes (`1,5 %`).
  - **2 nodos ámbar (`#F59E0B`):** los 2 códigos de archivo que no existen en la tabla.

## Cómo probar la versión interactiva en local

```bash
python3 docs/extras/topologia_3d.py
```

Genera `resultados/topologia_3d.html` (ignorado por Git), que puedes abrir directamente en cualquier navegador para rotar e inspeccionar la topología 3D en tiempo real.

---

## Benchmark de complejidad (`benchmark_complejidad.py`)

La gráfica de barras de `docs/assets/bento_matia.gif` (`O(n·k) vs O(n)`) también está respaldada por mediciones reales ejecutando [`contar_ingenuo`](../../retos_resolucion/reto1_contar.py) frente a [`contar_diccionario`](../../retos_resolucion/reto1_contar.py) sobre datos sintéticos con cardinalidad `k = 206` (sin usar datos reales del hospital):

| `n` | Ingenuo `O(n·k)` | Diccionario `O(n)` | Aceleración |
|---|---|---|---|
| `208` | `4,21 ms` | `0,044 ms` | `96,5×` |
| `1.000` | `18,90 ms` | `0,195 ms` | `96,7×` |
| `10.400` | `131,30 ms` | `0,946 ms` | `138,8×` |
| `50.000` | `1046,49 ms` | `9,698 ms` | `107,9×` |

Para reproducirlo en local y exportar `resultados/benchmark_complejidad.csv`:

```bash
python3 docs/extras/benchmark_complejidad.py
```

