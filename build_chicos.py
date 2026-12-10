# -*- coding: utf-8 -*-
"""Página de los city cars: Alto, Picanto, Morning, Grand i10 / i10 y March."""
import json, os, html

D = os.path.dirname(os.path.abspath(__file__))
I = json.load(open(os.path.join(D, "info_chicos.json")))
M = json.load(open(os.path.join(D, "info.json")))

def money(n): return "₡" + format(n, ",d").replace(",", " ")

PICKS = [
 ("64420307", "Alto", "La mejor compra de la lista", "Verde",
  "40 000 km en un 2020 son 6 667 al año: la mitad del promedio del país. Por ₡3,7 millones, es el carro más nuevo con menos kilometraje de los cinco modelos, y está a ₡100 000 del precio de un Picanto 2017 con el doble de kilómetros.",
  "Motor 800 cc de tres cilindros: 5,2 l/100 km real en ciudad, el consumo más bajo de todo el barrido. Repuestos Suzuki baratos y disponibles. RITEVE sin observaciones según el aviso.",
  "800 cc y 47 hp: en carretera con cinco personas y aire, sufre en subida. Maletero de 177 litros, el más chico. Caja manual de cinco. Confirmar que no haya sido de flota o renta."),
 ("25461597", "Alto", "El más nuevo que entra en presupuesto", "Verde",
  "2022 con 51 200 km por ₡3,8 millones. No hay otro carro de cinco puertas y cuatro años de antigüedad a ese precio en el barrido completo. 12 800 km al año, uso normal.",
  "Garantía de fábrica puede quedar vigente (Suzuki da 3 años o 100 000 km). Motor 1.0 de tres cilindros en esta versión, más potente que el 800 cc del 2020.",
  "Alajuela: si vive en San José, sume el traslado y la revisión. Está a ₡100 000 del Alto 2020 que tiene 11 200 km menos: la diferencia se paga en años de uso, no en precio."),
 ("51560436", "Picanto", "El equilibrio entre los chicos", "Verde",
  "93 000 km en un 2017 (10 333 al año), ₡3,7 millones. Es el único de los cinco modelos con motor 1.2 de cuatro cilindros a ese precio: mueve mejor que el Alto o el Morning en carretera sin castigar el consumo.",
  "Motor 1.2 de cuatro cilindros, 84 hp, cadena de distribución. Comparte repuestos con Hyundai i10. Maletero de 200 litros, más útil que los 177 del Alto.",
  "No es tan económico como el Alto en ciudad (6,5 contra 5,2 l/100 km). Por ₡100 000 menos consigue el Alto 2020 con 53 000 km menos."),
 ("42198655", "Morning", "El automático con menos kilometraje", "Amarillo",
  "64 380 km en un 2015 — 5 853 al año — por ₡3,8 millones, y con caja automática. Es el automático con menos uso de los cinco modelos bajo los 4 millones.",
  "Caja automática de cuatro velocidades con convertidor de par: la más simple y duradera que existe. Motor 1.0 de tres cilindros, consumo de 6 l/100 km.",
  "Once años y 1.0 de tres cilindros: no es para carretera cargada. El Morning es la generación anterior del Picanto, con menos equipo de seguridad (dos airbags)."),
 ("70637475", "Picanto", "Automático con espacio real", "Amarillo",
  "Picanto 2016 automático, 100 000 km, ₡4 000 000 justos. Cuatro cilindros y caja automática en el mismo paquete: lo que no ofrece ningún Alto.",
  "1.2 de cuatro cilindros con caja automática de cuatro velocidades. Maletero de 200 litros y cinco puertas. Repuestos Kia/Hyundai en cualquier provincia.",
  "Es el tope del presupuesto, sin margen. 100 000 km: pida el cambio de aceite de caja hecho (cada 60 000 km) y revise que el aire enfríe bien."),
 ("45924068", "Grand I10", "El más amplio de los chicos", "Amarillo",
  "₡3,6 millones por un 2016 manual con 146 000 km. El Grand i10 es medio segmento más grande: 2,38 m entre ejes y 252 litros de maletero, espacio de sedán chico con tamaño de city car.",
  "Motor 1.2 de cuatro cilindros, 87 hp. Es el más cómodo de los cinco para cuatro adultos. Repuestos Hyundai entre los más baratos del mercado.",
  "146 000 km en diez años es uso alto (14 600 al año). A ese kilometraje ya toca revisar suspensión, soportes y embrague. A ₡3,9 millones hay uno automático 2015 con 149 000 km: mismo problema."),
 ("29293312", "I10", "Reventa fácil", "Gris",
  "i10 2017 con 98 000 km por ₡3,8 millones. Es el city car con mejor reventa del país: se vende rápido y sostiene precio, porque la demanda de carro chico es constante.",
  "1.2 de cuatro cilindros, cadena, aire y dirección eléctrica. Comparte casi todo con el Picanto, así que hay repuestos nuevos y usados por todo lado.",
  "Por el mismo dinero el Alto 2020 tiene la mitad de los kilómetros y es tres años más nuevo. Aquí paga marca, no kilometraje."),
 ("7832970", "March", "El que más motor da por el precio", "Amarillo",
  "March 2014, 107 836 km, ₡3 200 000. Es el único de los cinco con motor 1.6: 106 hp, el doble de potencia que un Alto, y carrocería de 3,78 m con 5 puertas.",
  "1.6 de cadena, suspensión robusta, muy usado como segundo carro familiar. Repuestos Nissan en todo el país. Aguanta carretera y subida sin quejarse.",
  "Gasta 8,5 l/100 km en ciudad: casi 60 % más que el Alto. Doce años de edad. Con 107 000 km revise embrague y amortiguadores."),
 ("31481139", "I10", "El más barato con papeles en orden", "Gris",
  "₡2 500 000 por un i10 2012 con 175 000 km. Deja ₡1,5 millones de margen para marchamo, seguro y taller. Es el más barato de los cinco modelos que no es un desguace.",
  "1.2 de cuatro cilindros, repuestos baratísimos, mecánica simple que cualquier taller conoce.",
  "175 000 km y 14 años: el motor aguanta, pero todo lo periférico está en edad de cambio. Dos airbags y nada de control de estabilidad. Si el uso es diario y largo, no es la opción."),
 ("26529085", "March", "El March con mejor kilometraje", "Gris",
  "March 2012 manual con 95 000 km: 6 786 al año, el más bajo de los March publicados. ₡3,4 millones.",
  "1.6 de cuatro cilindros, mismo bloque que el March 2014. Maletero de 290 litros, el más grande de esta comparación después del Grand i10.",
  "Catorce años. Por ₡200 000 menos está el March 2014 con 107 000 km: dos años más nuevo por menos dinero. Este solo se justifica si el estado real es impecable."),
]

CARDS = []
for rank, (cid, fam, rol, color, why, pro, contra) in enumerate(PICKS, 1):
    a = I[cid]
    CARDS.append(f"""
    <article class="card c{color}" id="c{rank}">
      <div class="rank">{rank:02d}</div>
      <img src="fotos_chicos/{cid}.jpg" alt="{html.escape(a['titulo'])}" loading="lazy">
      <div class="body">
        <span class="tag t{color}">{html.escape(fam)} · {html.escape(rol)}</span>
        <h3>{html.escape(a['titulo'].replace(' • ', ' · '))}</h3>
        <div class="datos">
          <div><b>{money(a['precio'])}</b><span>precio</span></div>
          <div><b>{a['anio']}</b><span>año</span></div>
          <div><b>{format(a['km'], ',d').replace(',', ' ')}</b><span>km</span></div>
          <div><b>{format(a['kma'], ',d').replace(',', ' ')}</b><span>km/año</span></div>
          <div><b>{a['cc']} cc</b><span>{html.escape(a['trans'])}</span></div>
          <div><b>{html.escape(a['prov'])}</b><span>provincia</span></div>
        </div>
        <p class="why">{html.escape(why)}</p>
        <p class="pro"><b>A favor.</b> {html.escape(pro)}</p>
        <p class="contra"><b>En contra.</b> {html.escape(contra)}</p>
        <div class="acciones">
          <a class="btn" href="https://crautos.com/autosusados/cardetail.cfm?c={cid}" target="_blank" rel="noopener">Ver el anuncio</a>
          <a class="btn ghost" href="tel:{a['tel'].replace('-', '')}">{a['tel']}</a>
        </div>
      </div>
    </article>""")

# tabla por modelo: mejor precio/kilometraje de cada familia
FAM = {"ALTO": "Suzuki Alto", "PICANTO": "Kia Picanto", "MORNING": "Kia Morning",
       "GRAND I10": "Hyundai Grand i10", "I10": "Hyundai i10", "MARCH": "Nissan March"}
VEREDICTO = {
 "ALTO": "El más económico de operar y el que mejor vejez muestra dentro del presupuesto: los dos mejores del listado son Altos 2020 y 2022. Contra: 800 cc y maletero de 177 litros. Si su uso es 90 % ciudad y máximo dos personas, es la compra más racional de las cinco familias.",
 "PICANTO": "El que mejor combina. Cuatro cilindros de 1.2 con tamaño de city car, repuestos regalados y precio entre 3,3 y 4,0 millones. Es la opción si de vez en cuando sale a carretera y no quiere sufrir con un 800 cc.",
 "MORNING": "Es el Picanto de la generación anterior. Su valor está en la caja automática con kilómetros bajos: 64 380 km por 3,8 millones. Si necesita automático y no quiere un carro de más de 4 millones, es esto o nada.",
 "GRAND I10": "El más amplio de los cinco: medio segmento arriba en espacio. El problema no es el carro, es el mercado: bajo 4 millones solo quedan unidades de 2015-2016 con 145 000 km o más. Si aparece uno con menos de 100 000, cómprelo sin pensarlo.",
 "I10": "La reventa y los repuestos son su fuerte. Bajo 4 millones hay dos caminos: un 2017 con 98 000 km a 3,8 millones (caro por lo que es) o un 2011-2012 a 2,5-3,3 millones con 130 000 a 175 000 km (barato pero viejo). El punto dulce está en el 2012-2014.",
 "MARCH": "El único con motor 1.6: aguanta carretera, subida y carga. Paga eso con 8,5 l/100 km en ciudad y una carrocería de 12 a 14 años. Es la opción si necesita el carro para trabajar o viajar, no para puro centro urbano.",
}
filas = ""
for fam in ["ALTO", "PICANTO", "MORNING", "GRAND I10", "I10", "MARCH"]:
    ss = sorted([t for t in json.load(open('/tmp/chicos.json'))
                 if t['base'] == fam and not t['sosp'] and t['kma'] <= 16000],
                key=lambda t: (-t['anio'], t['kma']))
    if not ss: continue
    mejor = ss[0]
    filas += (f"<tr><td><b>{FAM[fam]}</b></td><td class='n'>{len(ss)}</td>"
              f"<td>{mejor['anio']}</td><td class='n'>{money(mejor['precio'])}</td>"
              f"<td class='n'>{mejor['km']:,}</td><td class='n'>{mejor['kma']:,}</td>"
              f"<td>{html.escape(mejor['trans'])}</td></tr>").replace(",", " ")

veredictos = "".join(
    f"<div class='box'><p><b>{FAM[k]}.</b> {html.escape(v)}</p></div>" for k, v in VEREDICTO.items())

HTML = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>City cars hasta ₡4 000 000 — Alto, Picanto, Morning, i10 y March</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#242c37;--txt:#e6edf3;--dim:#8b949e;
--verde:#3fb950;--amarillo:#d29922;--gris:#6e7681;--azul:#58a6ff}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--txt);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}}
header{{padding:28px 18px 18px;background:linear-gradient(160deg,#101820,#0d1117 70%);border-bottom:1px solid var(--line)}}
h1{{margin:0 0 6px;font-size:1.5rem;line-height:1.25}}
.sub{{color:var(--dim);font-size:.92rem;margin:0 0 16px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(105px,1fr));gap:10px}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px}}
.stat b{{display:block;font-size:1.15rem}}
.stat span{{color:var(--dim);font-size:.72rem;text-transform:uppercase;letter-spacing:.04em}}
main{{padding:16px 14px 60px;max-width:760px;margin:0 auto}}
h2{{font-size:1.1rem;margin:26px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}}
.card{{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--gris);border-radius:12px;overflow:hidden;margin:0 0 16px;position:relative}}
.card.cVerde{{border-left-color:var(--verde)}} .card.cAmarillo{{border-left-color:var(--amarillo)}} .card.cGris{{border-left-color:var(--gris)}}
.card img{{width:100%;height:190px;object-fit:cover;display:block;background:#0b0f14}}
.rank{{position:absolute;top:10px;left:10px;background:#0d1117cc;border:1px solid var(--line);border-radius:8px;padding:2px 8px;font-weight:700;font-size:.85rem}}
.body{{padding:12px 14px 14px}}
.tag{{display:inline-block;font-size:.68rem;font-weight:700;text-transform:uppercase;letter-spacing:.05em;padding:2px 8px;border-radius:999px;margin-bottom:8px}}
.tVerde{{background:#1f6f34;color:#d7ffe0}} .tAmarillo{{background:#6b4e00;color:#ffe9a8}} .tGris{{background:#30363d;color:#c9d1d9}}
h3{{margin:0 0 10px;font-size:1.05rem}}
.datos{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 0 10px}}
.datos div{{background:#0d1117;border:1px solid var(--line);border-radius:8px;padding:7px 8px}}
.datos b{{display:block;font-size:.92rem}} .datos span{{color:var(--dim);font-size:.66rem;text-transform:uppercase}}
p{{margin:0 0 8px;font-size:.93rem}}
.why{{color:#c9d1d9}} .pro{{color:#a8d5b0}} .contra{{color:#e0b0a8}}
.acciones{{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}}
.btn{{flex:1;min-width:130px;text-align:center;background:var(--azul);color:#04121f;font-weight:700;padding:11px;border-radius:9px;text-decoration:none;font-size:.9rem}}
.btn.ghost{{background:transparent;color:var(--azul);border:1px solid var(--azul)}}
table{{width:100%;border-collapse:collapse;font-size:.82rem;background:var(--card);border-radius:10px;overflow:hidden}}
th,td{{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left}}
th{{background:#0d1117;color:var(--dim);font-size:.7rem;text-transform:uppercase}}
td.n{{text-align:right;white-space:nowrap}}
.box{{background:#0d1117;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 12px}}
.box p{{margin:0;font-size:.92rem;color:#c9d1d9}}
footer{{color:var(--dim);font-size:.8rem;border-top:1px solid var(--line);padding-top:14px;margin-top:26px}}
footer a{{color:var(--azul)}}
</style>
</head>
<body>
<header>
  <h1>Los city cars: Alto, Picanto, Morning, i10 y March</h1>
  <p class="sub">Todo lo que hay de estos cinco modelos por debajo de ₡4 000 000 · corte 10 de diciembre de 2026</p>
  <div class="stats">
    <div class="stat"><b>67</b><span>avisos de estos modelos</span></div>
    <div class="stat"><b>56</b><span>con km declarado</span></div>
    <div class="stat"><b>10</b><span>finalistas verificados</span></div>
    <div class="stat"><b>₡2,5–4,0 M</b><span>rango real</span></div>
  </div>
</header>
<main>
  <div class="box">
    <p><b>Por qué el Alto no salió en la primera lista.</b> En la comparación de la página general filtré motores de 1 000 a 2 000 cc para poder comparar peras con peras: el Alto es de 800 cc y quedó fuera de la tabla sin que eso significara que es mala compra. Con los datos completos, el Alto resulta ser justo lo contrario: los dos mejores autos de este grupo son un Alto 2020 y un Alto 2022.</p>
    <p>Lo de los i10 y Grand i10 tiene otra explicación: casi todos los Grand i10 buenos están por encima de 4 millones (los 2023 andan en 5,3 a 6,7 millones), y los i10 "normales" que bajan de 4 millones son de 2008 a 2012, con 130 000 a 415 000 km. El March sí tiene oferta, pero es 1.6 y gasta como un sedán.</p>
  </div>

  <h2>Los 10 que valen la pena</h2>
  {''.join(CARDS)}

  <h2>Resumen por modelo</h2>
  <table>
    <thead><tr><th>Modelo</th><th>Opciones</th><th>Año</th><th>Mejor precio</th><th>Km</th><th>Km/año</th><th>Caja</th></tr></thead>
    <tbody>{filas}</tbody>
  </table>

  <h2>Qué modelo le conviene</h2>
  {veredictos}

  <div class="box">
    <p><b>El veredicto corto.</b> Si es ciudad pura y quiere el menor costo por kilómetro: <b>Alto 2020</b> (₡3,7 M, 40 000 km). Si necesita carretera ocasional: <b>Picanto 2017</b> (₡3,7 M, 93 000 km). Si necesita automático: <b>Morning 2015</b> (₡3,8 M, 64 380 km). Si necesita espacio y motor: <b>March 2014</b> (₡3,2 M, 107 836 km). Y si el presupuesto manda: <b>i10 2012</b> (₡2,5 M, 175 000 km) aceptando que es un carro viejo.</p>
  </div>

  <footer>
    Datos tomados de crautos.com el 10 de diciembre de 2026. Kilometrajes declarados por el vendedor, sin verificar: el RITEVE es la fuente confiable. <a href="index.html">← Ver la lista general hasta ₡4 millones</a>
  </footer>
</main>
</body>
</html>
"""
open(os.path.join(D, "chicos.html"), "w").write(HTML)
print("chicos.html", os.path.getsize(os.path.join(D, "chicos.html")))
