# -*- coding: utf-8 -*-
"""Sedanes hasta ₡5 000 000 — lista objetiva (423 avisos, 326 evaluables)."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))
R = {str(t["id"]): t for t in json.load(open("/tmp/sed_rank.json"))}
V = json.load(open("/tmp/sed_verif.json"))

def money(n): return "₡" + format(int(n), ",d").replace(",", " ")
def est(v): return "Muy Bueno" if v == "Muy" else v

A = [
 (88590696, "El mejor índice de los 326 sedanes evaluados. Corolla 1.8 automático, 100 000 km, 6 667 al año, a ₡4 000 000 exactos: el único del segmento que aguanta 300 000 km sin sorpresas y el que menos va a perder valor. Ya lo había puesto en el top 5 general y sigue siendo la referencia.",
  "Quince años: suspensión, bujes, mangueras y radiador son el gasto real. Caja automática sin tirones en frío y revisar que el aire enfríe bien."),
 (20831072, "La otra cara de la moneda: Ciaz 2017, cinco años más nuevo, 90 000 km y ₡3 600 000 — cuatrocientos mil menos que el Corolla. Motor 1.4 de cadena, maletero de 480 litros (el más grande del trío) y consumo de 6 l/100 km.",
  "Es el mismo Ciaz que está en la lista de i10/Alto: revisar si fue de plataforma de aplicación, soportes y dirección."),
 (90660501, "El mejor kilometraje de todo el segmento: Mazda 3 2013 con 65 500 km (5 038 al año), ₡3 950 000. Motor 1.6 de cadena, chasis que se siente de otra categoría y acabados muy por encima del promedio.",
  "Preguntar por el upkeep: los Mazda 3 de esa generación piden bujías y limpieza de cuerpo de aceleración. Revisar óxido en pasos de rueda."),
 (14992529, "Nissan Versa 2016 automático, 95 000 km, ₡3 750 000. Es el sedán con más espacio trasero por el dinero y la caja automática de convertidor (no CVT en esta versión). Repuestos Nissan por todo el país.",
  "Confirmar que sea caja de convertidor, no CVT: si es CVT, exigir cambio de aceite hecho. Revisar suspensión trasera, que es su punto flojo."),
 (74039617, "Nissan Sentra 2016 mecánico, 90 262 km, ₡3 500 000: el precio más bajo del grupo de los «buenos». 1.8 con más potencia que los anteriores, ideal si viaja con carga.",
  "Igual que el Versa: revisar suspensión y que no tenga golpe frontal. Consumo 7,5–8,5 l/100 km."),
 (71443978, "El sedán con menos kilómetros de todo el mercado bajo ₡4 M: Versa 2017 con 56 000 km (6 222 al año), ₡4 000 000. Prácticamente nuevo para los estándares del segmento.",
  "Mismo chequeo de caja que el Versa 2016 y revisar que no haya sido taxi: los Versa 2017 son sospechosamente frecuentes en flotas."),
]

B = [
 (19644510, "Suzuki Dzire 2018, 78 000 km (9 750 al año), ₡4 100 000. Es el Ciaz chico: 1.2 de cadena, consumo real de 5,5 l/100 km, y el sedán más barato de mantener que existe en el país en ese año.",
  "Maletero de 378 litros, no más. Revisar clutch y que no haya sido de aplicación."),
 (81976532, "Hyundai Grand i10 2015 automático, 72 200 km, ₡4 250 000. El city car con baúl: caja automática de convertidor, 4 velocidades, y arranque en frío suave. Ideal si el uso es 90 % ciudad.",
  "Caja de 4 marchas: probar cambios en caliente y revisar aceite de caja. Suspensión delantera y bobinas."),
 (13247535, "Suzuki SX4 2014 mecánico, 78 000 km, ₡4 550 000: sedán-crossover con 175 mm al piso, más alto que cualquiera de la lista y con tracción delantera. Motor 1.6 de cadena.",
  "Es un modelo descontinuado: verifique disponibilidad de repuestos de carrocería. Revisar clutch y homocinéticas."),
 (56037441, "Mazda 3 2014 automático, 69 222 km, ₡4 899 000: la mejor combinación de kilometraje y equipo del tramo alto. Caja automática Skyactiv, la más eficiente y confiable del grupo.",
  "Es el tope del presupuesto: revise que el precio incluya traspaso y que el aceite de caja Skyactiv se haya cambiado a los 60 000."),
 (63659585, "Volkswagen Jetta 2012 automático, 71 000 km, ₡4 600 000. Si lo que busca es un sedán grande de carretera, este es el más cómodo por el dinero: 1.6, caja tiptronic de 6 marchas y mucho espacio.",
  "Repuestos VW son 30–40 % más caros que los japoneses. Revisar caja (aceite y tirones), bobinas y que no tenga fuga de aceite por la tapa de válvulas."),
]

X = [
 (56818511, "Suzuki Swift Dzire 2013 AT · ₡2 700 000 · 185 000 km", "El precio bajo es real, pero 185 000 km con caja automática de 13 años y estado declarado «Bueno» significa que la caja o el motor están cerca de un gasto grande. Solo con prueba mecánica completa."),
 (14013216, "Honda Civic 2012 AT · ₡4 150 000 · 172 000 km", "Civic con 172 000 km no es mal carro, pero los repuestos Honda de esa generación son caros y a ese kilometraje ya toca suspensión completa. Por el mismo dinero hay Mazda 3 con 100 000 km menos."),
 (75852109, "Toyota Corolla 2011 · ₡3 500 000 · 197 000 km", "Es el mismo modelo del #1 con el doble de kilometraje y ₡500 mil menos. El ahorro no compensa: a 197 000 km el Corolla pide suspensión, embrague o caja, y eso cuesta más que la diferencia."),
 (84637625, "Toyota Yaris 2012 · ₡4 500 000 · 107 000 km", "Buen carro, precio alto: ₡4,5 M por un Yaris de 2012 con 107 000 km es 15 % sobre la mediana del modelo. El Dzire 2018 cuesta ₡400 mil menos y es seis años más nuevo."),
 (27954725, "Audi A4 2012 · ₡3 500 000 · 174 000 km", "A ₡3,5 M un Audi parece ganga, y no lo es: 174 000 km, repuestos de importación, mantenimiento de marca premium y reventa lentísima. Un solo servicio de caja o de suspensión neumática cuesta más que el carro."),
 (86237139, "Audi A6 2015 · ₡4 950 000 · 85 000 km", "El kilometraje es bueno, pero es un A6: frenos, neumáticos, suspensión y electrónica se pagan a precio de A6. Sin historial de concesionario completo, no lo toque."),
]

def bar(label, val):
    return f'<div class="bar"><span>{label}</span><i style="width:{max(3,min(100,val)):.0f}%"></i><b>{val:.0f}</b></div>'

def card(cid, rank, por, rev):
    t = R[str(cid)]; v = V[str(cid)]
    return f"""
  <article class="card">
    <div class="rank">{rank}</div>
    <img src="fotos_sed/{cid}.jpg" alt="{t['titulo']}" loading="lazy">
    <div class="body">
      <h2>{t['titulo'].replace(' • 5 Pas.','').replace(' • 4 Pas.','')}</h2>
      <div class="price">{money(t['precio'])} <small>· índice {t['score']:.1f}</small></div>
      <div class="specs">{t['anio']} · {t['km']:,} km · {t['kma']:,} km/año · {v['cc']} cc · {v['trans']} · estado: {est(v['estado'])}</div>
      <div class="bars">{bar('Confiabilidad', t['conf'])}{bar('Km/año', max(0,min(100,100-(t['kma']-5000)/190)))}{bar('Precio vs mercado', max(0,min(100,100-(t['ratio']-.80)*230)))}{bar('Economía', t['cons'])}</div>
      <p class="why">{por}</p>
      <p class="rev"><b>Qué revisar:</b> {rev}</p>
      <div class="acc">
        <a class="btn" href="https://crautos.com/autosusados/cardetail.cfm?c={cid}" target="_blank" rel="noopener">Ver anuncio</a>
        <a class="btn ghost" href="tel:{v['tel'].replace('-','')}">{v['tel']}</a>
      </div>
      <div class="foot">Publicado el {v['ingreso']} · {v['visto']:,} vistas</div>
    </div>
  </article>"""

lift = lambda lst: "".join(card(cid, i + 1, p, r) for i, (cid, p, r) in enumerate(lst))
xrows = "".join(f"<li><b>{t}</b> — {d} <a href='https://crautos.com/autosusados/cardetail.cfm?c={cid}' target='_blank' rel='noopener'>ver</a></li>" for cid, t, d in X)

HTML = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sedanes hasta ₡5 000 000 — lista objetiva</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#242c37;--txt:#e6edf3;--dim:#8b949e;--azul:#58a6ff}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--txt);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}}
header{{padding:26px 18px 18px;background:linear-gradient(160deg,#12181f,#0d1117 70%);border-bottom:1px solid var(--line)}}
h1{{margin:0 0 6px;font-size:1.32rem;line-height:1.25}}
.sub{{color:var(--dim);font-size:.88rem;margin:0}}
main{{padding:14px 12px 60px;max-width:760px;margin:0 auto}}
h3{{font-size:1rem;margin:26px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}}
.card{{position:relative;background:var(--card);border:1px solid var(--line);border-radius:14px;margin:0 0 16px;overflow:hidden}}
.card img{{width:100%;height:160px;object-fit:cover;background:#0b0f14}}
.rank{{position:absolute;top:0;right:0;background:#1f6feb;color:#fff;font-weight:800;font-size:.85rem;padding:3px 11px;border-bottom-left-radius:10px}}
.body{{padding:11px 12px}}
.card h2{{margin:0 0 2px;font-size:1.02rem;line-height:1.25}}
.price{{font-size:1.13rem;font-weight:800;color:#7ee2a8}} .price small{{font-weight:400;font-size:.72rem;color:var(--dim)}}
.specs{{font-size:.77rem;color:var(--dim);margin:3px 0 8px}}
.bar{{display:flex;align-items:center;gap:7px;font-size:.67rem;color:var(--dim);margin:3px 0}}
.bar span{{flex:0 0 110px}} .bar i{{flex:1;height:6px;background:#0d1117;border-radius:5px;display:block;position:relative}}
.bar i::after{{content:"";position:absolute;inset:0;background:linear-gradient(90deg,#238636,#3fb950);border-radius:5px;opacity:.85}}
.bar b{{flex:0 0 22px;text-align:right;color:#c9d1d9;font-size:.67rem}}
.why{{margin:0 0 6px;font-size:.86rem;color:#c9d1d9}}
.rev{{margin:0 0 9px;font-size:.81rem;color:#e0b0a8}}
.acc{{display:flex;gap:8px}}
.btn{{flex:1;text-align:center;background:var(--azul);color:#04121f;font-weight:700;padding:9px;border-radius:8px;text-decoration:none;font-size:.85rem}}
.btn.ghost{{background:transparent;color:var(--azul);border:1px solid var(--azul)}}
.foot{{margin-top:7px;font-size:.67rem;color:#6e7681}}
.box{{background:#0d1117;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 12px}}
.box p{{margin:0 0 8px;font-size:.87rem;color:#c9d1d9}} .box p:last-child{{margin:0}}
.box.no{{border-color:#5c2b2b;background:#1f1315}}
.box ul{{padding-left:18px;margin:6px 0 0}} .box li{{font-size:.84rem;color:#c9d1d9;margin-bottom:8px}}
.box a{{color:var(--azul)}}
footer{{color:var(--dim);font-size:.77rem;border-top:1px solid var(--line);padding-top:12px;margin-top:24px}}
footer a{{color:var(--azul)}}
</style>
</head>
<body>
<header>
  <h1>Sedanes hasta ₡5 000 000</h1>
  <p class="sub">423 avisos de sedán + 4 Ford verificados aparte, año 2011 o más nuevo · 326 evaluables · verificado el 13 de diciembre de 2026</p>
</header>
<main>

<div class="box">
  <p><b>Cómo lo hice:</b> no busqué modelo por modelo. Le pedí a crautos <b>todos</b> los avisos con estilo «Sedán», año 2011 en adelante y precio bajo ₡5 M — salieron 423 de 30 marcas. Después leí la ficha de los 423 (339 declaran kilometraje) y los ordené con el mismo índice de las otras listas.</p>
  <p><b>Índice:</b> confiabilidad y costo de mantenimiento 30 % · km por año 20 % · precio contra la mediana de su modelo y año 20 % · antigüedad 10 % · liquidez de reventa 10 % · economía de combustible 10 %. Penalización para diésel, turbo y para los premium usados de más de 2.0 litros, que es donde se va la plata.</p>
  <p><b>Lo que salió:</b> el sedán es el segmento con más oferta y con los mejores kilometrajes de todo lo que hemos buscado. Aquí sí hay carros de 2016–2018 con menos de 90 000 km bajo ₡4 M, cosa que en los SUV no existe.</p>
</div>

<h3>Hasta ₡4 000 000</h3>
{lift(A)}

<h3>De ₡4 a ₡5 000 000</h3>
{lift(B)}

<h3>El caso Ford: 4 sedanes que sí existen</h3>
<div class="box no">
  <p>En la primera pasada Ford salió en cero por un fallo de la consulta, así que lo revisé aparte. Sí hay cuatro sedanes Ford 2011+ bajo ₡5 M, y ninguno entra en la lista por una razón concreta: <b>los tres automáticos usan la caja PowerShift (DPS6), la transmisión de doble embrague en seco más problemática que se vendió en Costa Rica</b> — tirones, sobrecalentamiento y embragues a los 80 000 km, con reparaciones de ₡700 mil a ₡1,2 millones.</p>
  <ul>
    <li><b>Ford Figo 2018 AT · ₡4 000 000 · 105 270 km</b> — PowerShift. No. <a href="https://crautos.com/autosusados/cardetail.cfm?c=5760199" target="_blank" rel="noopener">ver</a></li>
    <li><b>Ford Figo 2017 AT · ₡4 000 000 · 72 650 km</b> — PowerShift, y aun así al mismo precio que el 2018 con más km. No. <a href="https://crautos.com/autosusados/cardetail.cfm?c=75077568" target="_blank" rel="noopener">ver</a></li>
    <li><b>Ford Focus SE 2016 AT · ₡5 000 000 · 43 000 km</b> — el mejor kilometraje de todos los Ford y aun así PowerShift. Solo con garantía escrita de cambio de embragues. <a href="https://crautos.com/autosusados/cardetail.cfm?c=47930342" target="_blank" rel="noopener">ver</a></li>
    <li><b>Ford Figo 2016 mecánico · ₡3 300 000 · 100 000 km</b> — el único sin PowerShift, y el único que se puede considerar si le gusta el Figo. Estado declarado «Muy Bueno». <a href="https://crautos.com/autosusados/cardetail.cfm?c=43559412" target="_blank" rel="noopener">ver</a></li>
  </ul>
</div>

<h3>Con reserva o descartados</h3>
<div class="box no"><ul>{xrows}</ul></div>

<div class="box">
  <p><b>Tres advertencias que valen más que la lista:</b> uno, los sedanes de flota y de aplicación (Versa, Dzire, Ciaz) son los que más se venden en Costa Rica, y también los más trabajados: pregunte por el uso. Dos, una caja automática con más de 150 000 km sin cambio de aceite documentado es una bomba de ₡600 mil. Tres, el precio bajo del mercado casi siempre tiene una razón: choque, flota o mantenimiento atrasado.</p>
  <p><b>Contra el SUV:</b> un sedán gasta 1,5 a 3 litros menos cada 100 km y los repuestos cuestan 20–30 % menos. Si no necesita altura al piso, el sedán es la decisión económica — y con ₡4 M compra un 2017 en vez de un 2013.</p>
</div>

<footer>
  Precios, kilometrajes, estado declarado y teléfonos verificados uno por uno contra el anuncio el 13 de diciembre de 2026. Todo dato es declarado por el vendedor: el RITEVE y una revisión mecánica son lo único que lo confirma.
  <br><a href="suv.html">SUV estilo Trax</a> · <a href="top5.html">Top 5 general</a> · <a href="i10-atos-alto.html">i10 · Atos · Alto</a> · <a href="index.html">Lista general ≤₡4 M</a>
</footer>
</main>
</body>
</html>
"""
open(os.path.join(D, "sedanes.html"), "w").write(HTML)
print("sedanes.html", os.path.getsize(os.path.join(D, "sedanes.html")), "| A", len(A), "B", len(B), "X", len(X))
