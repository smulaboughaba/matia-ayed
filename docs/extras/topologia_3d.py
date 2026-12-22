"""MatIA · Add-on (Easter Egg): Generador de topología 3D anonimizada.

Construye una escena interactiva en Three.js a partir de ÚNICAMENTE cifras agregadas
(sin ningún id_material, código, nombre de caja ni archivo real).

Uso:
    python3 docs/extras/topologia_3d.py
Genera:
    resultados/topologia_3d.html
"""
import csv
import json
import os

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RESULTADOS = os.path.join(RAIZ, "resultados")


def cargar_metricas_anonimizadas():
    """Lee conteos agregados de resultados/ si existen; si no, usa las cifras verificadas del Reto 6."""
    metricas = {
        "materiales_total": 208,
        "materiales_en_caja": 179,
        "materiales_sin_caja": 29,
        "cajas_con_datos": 9,
        "codigos_img_vinculados": 3,
        "codigos_img_huerfanos": 2,
    }
    ruta_cruce = os.path.join(RESULTADOS, "reto5_cruce_por_codigo.csv")
    if os.path.exists(ruta_cruce):
        with open(ruta_cruce, encoding="utf-8", newline="") as f:
            filas = list(csv.DictReader(f))
        vinculados = sum(1 for r in filas if r["en_tabla"] == "sí" and r["en_archivos"] == "sí")
        huerfanos = sum(1 for r in filas if r["en_tabla"] == "no" and r["en_archivos"] == "sí")
        if vinculados + huerfanos > 0:
            metricas["codigos_img_vinculados"] = vinculados
            metricas["codigos_img_huerfanos"] = huerfanos
    return metricas


def generar_html(metricas):
    datos_json = json.dumps(metricas)
    return f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="UTF-8" />
<title>MatIA · Topología 3D Anonimizada</title>
<style>
  body {{ margin: 0; background: #090b0e; color: #f8fafc; font-family: system-ui, sans-serif; overflow: hidden; }}
  .hud {{
    position: fixed; top: 20px; left: 24px; padding: 14px 18px;
    background: rgba(15, 19, 27, 0.85); border: 1px solid #1e242e; border-radius: 10px;
    font-size: 13px; line-height: 1.5; backdrop-filter: blur(8px);
  }}
  .hud b {{ color: #38bdf8; }}
</style>
</head>
<body>
<div class="hud">
  <div><b>MatIA · Topología 3D Anonimizada</b></div>
  <div>Materiales: {metricas["materiales_total"]} ({metricas["materiales_en_caja"]} en caja · {metricas["materiales_sin_caja"]} sin caja)</div>
  <div>Cajas con datos: {metricas["cajas_con_datos"]} · Códigos imagen: {metricas["codigos_img_vinculados"]} vinculados / {metricas["codigos_img_huerfanos"]} huérfanos</div>
</div>
<script type="module">
  import * as THREE from 'https://unpkg.com/three@0.170.0/build/three.module.js';
  const M = {datos_json};
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(40, innerWidth / innerHeight, 0.1, 100);
  camera.position.set(0, 2.2, 6.2);
  camera.lookAt(0, 0, 0);
  const renderer = new THREE.WebGLRenderer({{ antialias: true }});
  renderer.setSize(innerWidth, innerHeight);
  document.body.appendChild(renderer.domElement);

  const g = new THREE.Group();
  scene.add(g);

  function addNode(x, y, z, r, color) {{
    const m = new THREE.Mesh(new THREE.SphereGeometry(r, 14, 14), new THREE.MeshBasicMaterial({{ color }}));
    m.position.set(x, y, z);
    g.add(m);
    return m.position;
  }}

  const cajaPts = [];
  for (let i = 0; i < M.cajas_con_datos; i++) {{
    const a = (i / M.cajas_con_datos) * Math.PI * 2;
    cajaPts.push(addNode(-1.8 + Math.cos(a) * 0.55, Math.sin(a) * 0.55, Math.sin(a * 2) * 0.35, 0.065, 0x38bdf8));
  }}

  const matPts = [];
  const nMat = 24;
  for (let i = 0; i < nMat; i++) {{
    const a = (i / nMat) * Math.PI * 2;
    const enCaja = i < Math.round((M.materiales_en_caja / M.materiales_total) * nMat);
    matPts.push({{ p: addNode(Math.cos(a) * 0.75, Math.sin(a * 1.5) * 0.5, Math.sin(a) * 0.75, 0.045, enCaja ? 0x94a3b8 : 0x475569), enCaja }});
  }}

  const imgPts = [];
  for (let i = 0; i < M.codigos_img_vinculados; i++) {{
    imgPts.push(addNode(1.8, -0.35 + i * 0.35, 0.2, 0.075, 0x34d399));
  }}
  for (let i = 0; i < M.codigos_img_huerfanos; i++) {{
    imgPts.push(addNode(2.15, -0.2 + i * 0.4, -0.25, 0.075, 0xf59e0b));
  }}

  const edges = [];
  matPts.forEach((m, idx) => {{
    if (m.enCaja) {{
      const c = cajaPts[idx % cajaPts.length];
      edges.push(m.p.x, m.p.y, m.p.z, c.x, c.y, c.z);
    }}
  }});
  for (let i = 0; i < M.codigos_img_vinculados; i++) {{
    const m = matPts[i * 5].p;
    const im = imgPts[i];
    edges.push(m.x, m.y, m.z, im.x, im.y, im.z);
  }}
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.Float32BufferAttribute(edges, 3));
  g.add(new THREE.LineSegments(geo, new THREE.LineBasicMaterial({{ color: 0x38bdf8, transparent: true, opacity: 0.3 }})));

  function animate(t) {{
    requestAnimationFrame(animate);
    g.rotation.y = t * 0.0004;
    renderer.render(scene, camera);
  }}
  animate(0);
</script>
</body>
</html>
"""


if __name__ == "__main__":
    os.makedirs(RESULTADOS, exist_ok=True)
    m = cargar_metricas_anonimizadas()
    salida = os.path.join(RESULTADOS, "topologia_3d.html")
    with open(salida, "w", encoding="utf-8") as f:
        f.write(generar_html(m))
    print("Topología 3D generada en:", salida)
