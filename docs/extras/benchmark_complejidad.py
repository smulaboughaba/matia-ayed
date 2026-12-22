"""MatIA · Add-on (Easter Egg): Benchmark reproducible de complejidad O(n·k) vs O(n).

Usa datos sintéticos con la misma cardinalidad que la tabla real (k = 206 códigos distintos)
sin leer ni exponer ningún dato del hospital.

Uso:
    python3 docs/extras/benchmark_complejidad.py
Genera:
    resultados/benchmark_complejidad.csv
"""
import os
import sys
import time

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
if RAIZ not in sys.path:
    sys.path.insert(0, RAIZ)

from herramienta import configuracion
from herramienta.utiles import escribir_csv, tabla_texto
from retos_resolucion.reto1_contar import contar_diccionario, contar_ingenuo


def generar_muestra_sintetica(n, k=206):
    """Genera n códigos sintéticos ('COD_000'..'COD_205') con k distintos."""
    base = ["COD_%03d" % i for i in range(k)]
    return [base[i % k] for i in range(n)]


def medir(tallas=(208, 1000, 10400, 50000), k=206):
    """Mide tiempo en ms y comparaciones/pasos de ambos algoritmos."""
    filas = []
    for n in tallas:
        datos = generar_muestra_sintetica(n, k)

        t0 = time.perf_counter()
        _, comp = contar_ingenuo(datos)
        ms_ing = (time.perf_counter() - t0) * 1000

        t0 = time.perf_counter()
        _, pasos = contar_diccionario(datos)
        ms_dic = (time.perf_counter() - t0) * 1000

        ratio = ms_ing / ms_dic if ms_dic > 0 else 0
        filas.append([n, round(ms_ing, 2), round(ms_dic, 3), "%.1fx" % ratio, comp, pasos])
    return filas


if __name__ == "__main__":
    filas = medir()
    print("\n".join(tabla_texto(
        ["n", "Ingenuo (ms)", "Diccionario (ms)", "Aceleración", "Comparaciones O(n·k)", "Pasos O(n)"],
        filas,
    )))
    ruta = os.path.join(configuracion.RESULTADOS, "benchmark_complejidad.csv")
    escribir_csv(ruta, ["n", "ingenuo_ms", "diccionario_ms", "aceleracion", "comparaciones", "pasos"], filas)
    print("\nGuardado en:", ruta)

