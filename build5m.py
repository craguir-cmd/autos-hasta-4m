# -*- coding: utf-8 -*-
"""Lista hasta ₡5 000 000 ordenada por índice de recomendación."""
import json, os, html

D = os.path.dirname(os.path.abspath(__file__))
INFO = json.load(open(os.path.join(D, "info5.json")))
TOP = json.load(open(os.path.join(D, "top5m.json")))
rank = {r["id"]: i for i, r in enumerate(TOP, 1)}

def money(n): return "₡" + format(int(n), ",d").replace(",", " ")

OJO = {
 ("TOYOTA","COROLLA"): "Automática de cuatro velocidades: sencilla y duradera, pero gasta 8 l/100 km. A los 100 000 km pida el cambio de aceite de caja.",
 ("NISSAN","SENTRA"): "Soportes de motor y bujes delanteros son su punto débil. El 1.8 no baja de 8,5 l/100 km en ciudad.",
 ("KIA","RIO"): "105 000 km: revise embrague y el estado de los amortiguadores traseros. Es la versión de entrada, sin pantalla.",
 ("SUZUKI","CIAZ"): "Se vendió poco: la reventa es más lenta. Verifique que el aire enfríe bien, es lo que más se repara.",
 ("NISSAN","MARCH"): "1.6 de 106 hp: 8,5 l/100 km en ciudad. Con más de 100 000 km, revise embrague y rótulas.",
 ("SUZUKI","SX4"): "Automática de cuatro velocidades y tracción delantera. 130 500 km: revisar caja y suspensión trasera.",
 ("TOYOTA","YARIS"): "173 000 km y 17 años: el motor aguanta, el resto (bujes, mangueras, sensores) está en edad de cambio. Sin control de estabilidad.",
 ("KIA","PICANTO"): "Automático de cuatro velocidades con 54 000 km: la mejor combinación del grupo chico. Maletero de 200 litros.",
 ("HYUNDAI","ELANTRA"): "2.0 automático: 9 l/100 km. Pida historial de mantenimiento; a los 72 000 km ya debió cambiar correa si es la versión que la usa.",
 ("NISSAN","VERSA"): "Manual de 1.5: el más económico de los Versa. Maletero de 482 litros, el más grande de la lista.",
 ("MAZDA","3"): "65 500 km en 13 años es kilometraje bajo y creíble. Repuestos Mazda más caros que Kia o Suzuki; verifique óxido en los pasos de rueda.",
 ("SUZUKI","IGNIS"): "Casi 4,9 millones: está en el techo del presupuesto. Micro-SUV con 180 mm al piso y 5,1 l/100 km reales.",
 ("HYUNDAI","ELANTRA"): "1.8 automático de 2013: revisar caja (aceite cada 90 000 km) y soportes. Buen espacio para el precio.",
 ("CHEVROLET","SPARK"): "1.0 de 2014: solo para ciudad. A 2,85 millones deja margen para marchamo y taller. Sin airbags de cortina.",
 ("KIA","MORNING"): "La caja automática de cuatro velocidades más confiable del barrido chico. Tres cilindros: no es para carretera cargada.",
 ("SUZUKI","ALTO"): "800 cc y 47 hp: imbatible en ciudad (5 l/100 km), sufre en carretera con carga. Maletero de 177 litros.",
 ("NISSAN","VERSA"): "Automático: es la versión con caja de cuatro velocidades, no CVT. Confirmarlo antes de pagar.",
}

CARDS = []
for i, r in enumerate(TOP[:20], 1):
    a = INFO.get(r["id"], r)
    ojo = OJO.get((r["marca"], r["model"]), "Revisar historial de mantenimiento y estado de suspensión antes de cerrar el trato.")
    badge = "Verde" if i <= 7 else ("Amarillo" if i <= 14 else "Gris")
    diferencia = r["ratio"]
    rel = "por debajo" if diferencia < 1 else "en línea con"
    CARDS.append(f"""
    <article class="card c{badge}">
      <div class="rank">#{i:02d}<span>{r['score']}</span></div>
      <img src="fotos5/{r['id']}.jpg" alt="{html.escape(r['titulo'])}" loading="lazy">
      <div class="body">
        <h3>{html.escape(r['titulo'].replace(' • ', ' · '))}</h3>
        <div class="datos">
          <div><b>{money(r['precio'])}</b><span>precio</span></div>
          <div><b>{r['anio']}</b><span>año</span></div>
          <div><b>{format(r['km'], ',d').replace(',', ' ')}</b><span>km</span></div>
          <div><b>{format(r['kma'], ',d').replace(',', ' ')}</b><span>km/año</span></div>
          <div><b>{r['ccn']} cc</b><span>{html.escape(r['trans'])}</span></div>
          <div><b>{html.escape(r['provincia'])}</b><span>provincia</span></div>
        </div>
        <p class="why"><b>Por qué está acá.</b> {format(r['kma'], ',d').replace(',', ' ')} km al año contra el promedio del mercado de 12 500, y precio {rel} de la mediana de los {html.escape(r['titulo'].split(' •')[0])} publicados ({diferencia:.2f}×). {html.escape(a.get('estado', '') and 'Estado declarado: ' + a.get('estado', '') + '.')}</p>
        <p class="ojo"><b>Ojo con.</b> {html.escape(ojo)}</p>
        <div class="acciones">
          <a class="btn" href="https://crautos.com/autosusados/cardetail.cfm?c={r['id']}" target="_blank" rel="noopener">Ver el anuncio</a>
          <a class="btn ghost" href="tel:{a.get('tel2', a.get('tel', '')).replace('-', '')}">{a.get('tel2', a.get('tel', ''))}</a>
        </div>
      </div>
    </article>""")

filas = "".join(
    f"<tr><td class='n'>{rank[r['id']]}</td><td>{html.escape(r['titulo'].split(' •')[0])}</td>"
    f"<td class='n'>{money(r['precio'])}</td><td class='n'>{r['km']:,}</td>"
    f"<td class='n'>{r['kma']:,}</td><td>{html.escape(r['trans'][:10])}</td>"
    f"<td class='n'>{r['score']}</td>"
    f"<td><a href='https://crautos.com/autosusados/cardetail.cfm?c={r['id']}' target='_blank' rel='noopener'>abrir</a></td></tr>"
    for r in TOP[20:60]).replace(",", " ")

HTML = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Autos hasta ₡5 000 000 — ordenados por recomendación</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#242c37;--txt:#e6edf3;--dim:#8b949e;
--verde:#3fb950;--amarillo:#d29922;--gris:#6e7681;--azul:#58a6ff}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--txt);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}}
header{{padding:28px 18px 18px;background:linear-gradient(160deg,#101820,#0d1117 70%);border-bottom:1px solid var(--line)}}
h1{{margin:0 0 6px;font-size:1.5rem;line-height:1.25}}
.sub{{color:var(--dim);font-size:.92rem;margin:0 0 16px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(100px,1fr));gap:10px}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px}}
.stat b{{display:block;font-size:1.12rem}}
.stat span{{color:var(--dim);font-size:.7rem;text-transform:uppercase;letter-spacing:.04em}}
main{{padding:16px 14px 60px;max-width:760px;margin:0 auto}}
h2{{font-size:1.1rem;margin:26px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}}
.card{{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--gris);border-radius:12px;overflow:hidden;margin:0 0 16px;position:relative}}
.card.cVerde{{border-left-color:var(--verde)}} .card.cAmarillo{{border-left-color:var(--amarillo)}} .card.cGris{{border-left-color:var(--gris)}}
.card img{{width:100%;height:190px;object-fit:cover;display:block;background:#0b0f14}}
.rank{{position:absolute;top:10px;left:10px;background:#0d1117dd;border:1px solid var(--line);border-radius:8px;padding:3px 9px;font-weight:700;font-size:.85rem;display:flex;gap:6px;align-items:center}}
.rank span{{color:var(--verde);font-size:.78rem}}
.body{{padding:12px 14px 14px}}
h3{{margin:0 0 10px;font-size:1.05rem}}
.datos{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 0 10px}}
.datos div{{background:#0d1117;border:1px solid var(--line);border-radius:8px;padding:7px 8px}}
.datos b{{display:block;font-size:.92rem}} .datos span{{color:var(--dim);font-size:.66rem;text-transform:uppercase}}
p{{margin:0 0 8px;font-size:.92rem}}
.why{{color:#c9d1d9}} .ojo{{color:#e0b0a8}}
.acciones{{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}}
.btn{{flex:1;min-width:130px;text-align:center;background:var(--azul);color:#04121f;font-weight:700;padding:11px;border-radius:9px;text-decoration:none;font-size:.9rem}}
.btn.ghost{{background:transparent;color:var(--azul);border:1px solid var(--azul)}}
table{{width:100%;border-collapse:collapse;font-size:.8rem;background:var(--card);border-radius:10px;overflow:hidden}}
th,td{{padding:7px 5px;border-bottom:1px solid var(--line);text-align:left}}
th{{background:#0d1117;color:var(--dim);font-size:.68rem;text-transform:uppercase}}
td.n{{text-align:right;white-space:nowrap}}
table a{{color:var(--azul)}}
.box{{background:#0d1117;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 12px}}
.box p{{margin:0 0 7px;font-size:.9rem;color:#c9d1d9}} .box p:last-child{{margin:0}}
footer{{color:var(--dim);font-size:.8rem;border-top:1px solid var(--line);padding-top:14px;margin-top:26px}}
footer a{{color:var(--azul)}}
</style>
</head>
<body>
<header>
  <h1>Autos hasta ₡5 000 000</h1>
  <p class="sub">Ordenados por índice de recomendación, no por precio · 2 605 anuncios evaluados · corte 10 de diciembre de 2026</p>
  <div class="stats">
    <div class="stat"><b>2 605</b><span>avisos barridos</span></div>
    <div class="stat"><b>1 430</b><span>candidatos</span></div>
    <div class="stat"><b>1 078</b><span>con km usable</span></div>
    <div class="stat"><b>524</b><span>modelos distintos</span></div>
    <div class="stat"><b>20</b><span>verificados uno a uno</span></div>
  </div>
</header>
<main>
  <div class="box">
    <p><b>Cómo se ordena.</b> Cada aviso recibe un índice de 0 a 100 con cuatro pesos: <b>30 %</b> kilómetros por año comparados con el promedio del mercado (12 500), <b>30 %</b> precio contra la mediana de ese mismo modelo y año, <b>15 %</b> antigüedad y <b>25 %</b> facilidad de mantener la marca en Costa Rica (red de repuestos y reventa).</p>
    <p>Se descartaron avisos con menos del 62 % de la mediana de su modelo (señal de choque, motor abierto o precio de traspaso), los de kilometraje imposible y los modelos con falla crónica conocida: Captiva, Aveo, Optra, Corsa, Cruze, Trax, Fiesta automático, C3 y 301 automáticos. Esos pierden entre 8 y 25 puntos del índice.</p>
    <p>El resultado: <b>524 modelos distintos</b> rankeados. Arriba están los 20 verificados uno por uno (precio y kilometraje confirmados en el anuncio el día del corte) y luego la tabla del 21 al 60 con enlace directo.</p>
  </div>

  <h2>Los 20 primeros</h2>
  {''.join(CARDS)}

  <h2>Del 21 al 60</h2>
  <table>
    <thead><tr><th>#</th><th>Modelo</th><th>Precio</th><th>Km</th><th>Km/año</th><th>Caja</th><th>Índice</th><th></th></tr></thead>
    <tbody>{filas}</tbody>
  </table>

  <h2>Lo que este orden no le dice</h2>
  <div class="box">
    <p>El índice premia kilometraje bajo, precio por debajo del mercado y marcas con repuestos. <b>No mide el estado real de cada unidad</b>: dos carros idénticos pueden estar a 20 puntos de distancia según cómo los trató el dueño. Tampoco mide el equipo de seguridad, que importa más que el precio: un auto de 2016 con control de estabilidad protege más que un 2011 sin él, aunque el índice los ponga cerca.</p>
    <p>Y no mide lo obvio: si el carro le gusta. Un March 1.6 y un Yaris 2009 pueden empatar en índice y no se parecen en nada al manejarlos. Use la lista para reducir de 2 605 a 10, y después maneje esos diez.</p>
  </div>

  <footer>
    Precios y kilometrajes tomados de crautos.com el 10 de diciembre de 2026. Kilometrajes declarados por el vendedor, sin verificar contra RITEVE. Enlaces y teléfonos llevan al aviso original.
    <br><a href="index.html">Lista general hasta ₡4 M</a> · <a href="chicos.html">City cars: Alto, Picanto, Morning, i10, March</a>
  </footer>
</main>
</body>
</html>
"""
open(os.path.join(D, "hasta5m.html"), "w").write(HTML)
print("hasta5m.html", os.path.getsize(os.path.join(D, "hasta5m.html")))
