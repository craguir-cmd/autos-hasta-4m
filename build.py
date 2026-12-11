# -*- coding: utf-8 -*-
"""Genera index.html de la lista de autos hasta 4 millones a partir de info.json."""
import json, os, html

D = os.path.dirname(os.path.abspath(__file__))
info = json.load(open(os.path.join(D, "info.json")))

AUTOS = [
 (1, "51560436", "Mejor para ciudad", "Verde",
  "El equilibrio más sano del listado: carrocería chica, motor 1.2 que mueve sin sufrir, 93 000 km para 9 años (10 300 al año, debajo del promedio nacional de 12 500) y precio 3 % por debajo de la mediana de los Picanto 2017 publicados.",
  "Kia comparte plataforma y repuestos con Hyundai: cualquier taller de barrio los consigue. Consumo real 6,5–7 l/100 km en ciudad. Luces, frenos y suspensión baratos.",
  "No es para carretera con cinco adultos ni para subir a Poás cargado. Caja manual de cinco. Revisar si la correa de distribución ya se cambió (toca a los 90 000 km)."),
 (2, "66794480", "Menor kilometraje", "Verde",
  "55 287 km en un 2018 es el promedio de un carro de tres años, no de ocho: 6 900 km al año. Está a 3,4 millones, o sea 400 000 menos que sus competidores directos con el triple de kilometraje.",
  "Motor 1.2 de cadena (no lleva correa), aire y dirección eléctrica. Es el mismo bloque del Spark GT que se vendió muchísimo en el país, así que hay repuestos usados y nuevos por todo lado.",
  "Chevrolet tiene reventa más floja que Kia o Toyota: si lo va a vender en dos años, pierde más. Espacio trasero justo y maletero de 250 litros. Confirmar que esos 55 000 km estén en el RITEVE y no solo en el tablero."),
 (3, "71443978", "Más espacio por el dinero", "Verde",
  "Con 4 millones justos se lleva un sedán de 4,5 metros con 56 000 km. El Versa es el carro con más espacio trasero por colón del mercado: tres adultos atrás van cómodos y el maletero tiene 482 litros.",
  "Motor 1.6 de cadena, famoso por aguantar flotas y taxis. Suspensión sencilla. Repuestos Nissan en todo el país.",
  "Es el tope del presupuesto, sin margen para imprevistos. La versión base no trae pantalla ni cámara. La caja automática del Versa de esa generación (CVT) sí da problemas: esta es manual, y por eso conviene."),
 (4, "20831072", "Sedán con maletero grande", "Verde",
  "3,6 millones por un 2017 con 90 000 km (10 000 al año). El Ciaz tiene 495 litros de maletero, más que un Corolla de su época, y pesa poco: gasta menos que cualquier sedán de su tamaño.",
  "Suzuki tiene la red de repuestos más económica del país después de Hyundai/Kia. Motor 1.4 K14 de cadena, sin turbo, sin inyección directa: menos cosas que fallar.",
  "Se vendió poco, así que la reventa es más lenta y hay menos usados para comparar precio. Plásticos internos sencillos. Verificar que el aire acondicionado enfríe bien: es lo que más se repara en estos."),
 (5, "6493807", "Mejor automático reciente", "Amarillo",
  "El automático más nuevo que baja de 4 millones: Kia Rio 2017, caja de seis velocidades tradicional (no CVT, no doble embrague), 3 829 000 y 128 000 km.",
  "Las cajas automáticas de seis velocidades con convertidor de par son las más duraderas que existen. Kia/Hyundai comparten repuestos. Consumo 7,5 l/100 km en ciudad.",
  "128 000 km en 9 años es uso normal, pero ya toca revisar el aceite de caja (cada 90 000 km) y las bujías. Pida el historial de mantenimiento: si no lo tiene, descuente 300 000 para el servicio."),
 (6, "74039617", "Sedán grande para familia y carretera", "Amarillo",
  "3,5 millones por un Sentra 2016 con 90 262 km (9 000 al año). Es un compacto del segmento C: más aplomo en carretera y más seguridad estructural que un hatchback chico.",
  "Motor 1.8 de cadena, sin turbo. Nissan tiene repuestos en cualquier provincia. Buena oferta de usados, así que el precio se puede negociar con datos.",
  "El 1.8 no es económico en ciudad: 8,5–9 l/100 km. Si el uso va a ser 90 % urbano, el Picanto o el Beat gastan un 25 % menos. Revisar soportes de motor, que es la falla típica."),
 (7, "29293312", "Ciudad con mejor reventa", "Amarillo",
  "3,8 millones, 98 000 km en un 2017 (10 900 al año). El i10 es el city car con mejor reventa del país: se vende en una semana y a buen precio, porque hay demanda constante.",
  "Motor 1.2 de cuatro cilindros (no tres), cadena de distribución, aire y dirección eléctrica. Repuestos Hyundai entre los más baratos del mercado.",
  "Por 3,8 millones hay opciones más nuevas (Sandero 2019, Beat 2018) con menos kilómetros. El i10 se paga por la marca, no por el equipamiento. Maletero de 252 litros."),
 (8, "29400570", "SUV más nuevo y con menos km", "Amarillo",
  "Un 2019 con 48 000 km — 6 857 al año — por 4 millones. Ningún otro SUV del barrido baja de 4 millones con ese kilometraje: los Duster equivalentes están en 124 000 km.",
  "Motor 1.6 de 126 hp, caja automática de seis velocidades con convertidor, seis airbags y control de estabilidad en la versión tope. Altura al piso 167 mm.",
  "SsangYong tiene red de repuestos débil y reventa lenta: un choque puede dejarlo semanas esperando pieza. Consumo 9 l/100 km. Si valora tranquilidad mecánica por encima del equipamiento, este no es el carro."),
 (9, "32169329", "El más barato por año", "Amarillo",
  "3 390 000 por un 2019 con 65 000 km (9 286 al año): la mejor relación año/precio del barrido. Cuesta 400 000 menos que un Picanto 2017 con 30 000 km más.",
  "Motor 1.6 de cadena, compartido con Nissan (HR16), plataforma conocida. Buen despeje, cinco puertas, maletero de 320 litros.",
  "Renault tiene repuestos más caros que Kia o Suzuki y menos talleres especializados. La reventa es de las más flojas del listado. Si lo compra, hágalo para quedárselo cinco años."),
 (10, "32054543", "Despeje alto sin pagar SUV", "Gris",
  "3,9 millones, 83 000 km en un 2016. El CrossFox es un hatchback elevado: 18 cm al piso contra 14 de un sedán, sin el peso ni el consumo de una camioneta.",
  "Motor 1.6 de cadena, plataforma Gol/Voyage que se vendió muchísimo. Repuestos Volkswagen accesibles y mucha mano de obra entrenada en el país.",
  "Es un diseño de 2004 con actualizaciones: seguridad y equipo por debajo de un Rio o un Ciaz del mismo precio. Maletero chico (296 litros). Revisar homocinéticas y rótulas por el uso en lastre."),
 (11, "67480993", "Reventa y mecánica simple", "Gris",
  "3,2 millones por un Yaris 2009 con 173 000 km (10 176 al año). No es la compra más racional por año, pero es la más fácil de revender y la que menos sorpresas mecánicas da.",
  "El 1.5 de cadena de esa generación es de los motores más duraderos que llegaron al país. Un mecánico de barrio lo conoce de memoria y las piezas se consiguen usadas originales.",
  "17 años y 173 000 km: aunque el motor aguante, todo lo demás (bujes, amortiguadores, mangueras, sensores) ya está en edad de reemplazo. No tiene control de estabilidad ni airbags de cortina: en seguridad está dos generaciones atrás."),
 (12, "21364861", "El más barato con km creíble", "Gris",
  "2 495 000 por un 2016 con 69 000 km (6 900 al año). Deja 1,5 millones de margen para seguro, marchamo y taller. Es el único por debajo de 2,5 millones cuyo kilometraje cuadra con la edad.",
  "Motor 1.4 Fire de 8 válvulas, diseño viejo pero simple y barato de reparar. Carrocería chica, cinco puertas, buen espacio interior para su tamaño.",
  "Fiat tiene red de repuestos limitada y reventa muy lenta: piénselo como carro de uso, no como inversión. El aire acondicionado es el punto débil típico. Verificar que no tenga prenda y que el traspaso esté al día."),
]

EVITAR = [
 ("Chevrolet Optra, Aveo y Corsa (2005–2011)",
  "Son diseños Daewoo con repuestos caros y escasos, y ya casi no hay carrocería. En el barrido aparecen desde 850 000: barato de comprar, caro de mantener."),
 ("Ford Fiesta automático (2011–2016)",
  "La caja Powershift de doble embrague en seco tiene falla documentada de embrague y módulo (TCM). Si es automático, descártelo; el manual es otra historia."),
 ("Chevrolet Cruze 1.8 automático",
  "La transmisión 6T40 de esa generación falla con frecuencia pasados los 120 000 km y la reparación ronda el millón y medio."),
 ("BMW, Audi, Mercedes y Volvo por debajo de 4 millones",
  "En el barrido hay un BMW X5 2002 a 999 999. Un mantenimiento anual de esos modelos cuesta más que el carro. No es una compra, es un pasivo."),
 ("Avisos con kilometraje imposible",
  "Hay un Suzuki Swift 2010 con 267 km y un Toyota Etios 2017 con 214 km. O es error de digitación o es engaño: en cualquier caso, descarte y no discuta."),
 ("Precio por debajo del 60 % de la mediana del mismo modelo y año",
  "De 524 avisos con kilometraje declarado, 24 caen ahí. Casi siempre hay choque, motor abierto, prenda o precio de traspaso sin terminar."),
]

CHECK = [
 "Pida el número de placa y consulte el historial en el RITEVE: kilometraje de cada revisión, rechazos y observaciones.",
 "Consulte gravámenes y prendas en el Registro Nacional (o pídale al vendedor el reporte reciente). Si hay prenda, no firme nada hasta que se levante.",
 "Lleve un mecánico propio, no el del vendedor. Prueba mínima: arranque en frío, 20 minutos de manejo con subida, frenada fuerte y revisión de fugas debajo del motor.",
 "Vea el carro de día y lavado. La pintura opaca, los bordes de puertas y las uniones del chasis le dicen más que cualquier discurso.",
 "Confirme que el marchamo 2027 esté pagado o descuéntelo del precio: son entre 120 000 y 250 000 según el modelo.",
 "El traspaso lo hace el vendedor ante el Registro; no entregue el dinero completo antes de ver la boleta de trámite a su nombre.",
]

def money(n): return "₡" + format(n, ",d").replace(",", " ")

cards = []
for rank, cid, rol, color, why, pro, contra in AUTOS:
    a = info[cid]
    kma = a.get("kma")
    kmv = "km/año".join([""])  # noqa
    cards.append(f"""
    <article class="card c{color}" id="a{rank}">
      <div class="rank">{rank:02d}</div>
      <img src="fotos/{cid}.jpg" alt="{html.escape(a['titulo'])}" loading="lazy">
      <div class="body">
        <span class="tag t{color}">{html.escape(rol)}</span>
        <h3>{html.escape(a['titulo'].replace(' • ', ' · '))}</h3>
        <div class="datos">
          <div><b>{money(a['precio'])}</b><span>precio</span></div>
          <div><b>{a['anio']}</b><span>año</span></div>
          <div><b>{format(a['km'], ',d').replace(',', ' ')}</b><span>km</span></div>
          <div><b>{format(kma, ',d').replace(',', ' ')}</b><span>km/año</span></div>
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

filas = "".join(
    f"<tr><td>{r}</td><td>{html.escape(info[c]['titulo'].split(' •')[0])}</td>"
    f"<td class='n'>{money(info[c]['precio'])}</td><td class='n'>{info[c]['km']:,}</td>"
    f"<td class='n'>{info[c]['kma']:,}</td><td>{info[c]['trans']}</td>"
    f"<td><a href='https://crautos.com/autosusados/cardetail.cfm?c={c}' target='_blank' rel='noopener'>abrir</a></td></tr>"
    for r, c, *_ in AUTOS).replace(",", " ")

evitar = "".join(f"<li><b>{html.escape(t)}</b><span>{html.escape(d)}</span></li>" for t, d in EVITAR)
check = "".join(f"<li>{html.escape(x)}</li>" for x in CHECK)

HTML = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Autos hasta ₡4 000 000 — recomendaciones objetivas (dic 2026)</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#242c37;--txt:#e6edf3;--dim:#8b949e;
--verde:#3fb950;--amarillo:#d29922;--gris:#6e7681;--azul:#58a6ff}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--txt);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}}
header{{padding:28px 18px 18px;background:linear-gradient(160deg,#101820,#0d1117 70%);border-bottom:1px solid var(--line)}}
h1{{margin:0 0 6px;font-size:1.55rem;line-height:1.25}}
.sub{{color:var(--dim);font-size:.92rem;margin:0 0 16px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(105px,1fr));gap:10px;margin:0 0 14px}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px}}
.stat b{{display:block;font-size:1.15rem}}
.stat span{{color:var(--dim);font-size:.74rem;text-transform:uppercase;letter-spacing:.04em}}
main{{padding:16px 14px 60px;max-width:760px;margin:0 auto}}
h2{{font-size:1.12rem;margin:26px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}}
.card{{background:var(--card);border:1px solid var(--line);border-left:4px solid var(--gris);border-radius:12px;overflow:hidden;margin:0 0 16px;position:relative}}
.card.cVerde{{border-left-color:var(--verde)}} .card.cAmarillo{{border-left-color:var(--amarillo)}} .card.cGris{{border-left-color:var(--gris)}}
.card img{{width:100%;height:190px;object-fit:cover;display:block;background:#0b0f14}}
.rank{{position:absolute;top:10px;left:10px;background:#0d1117cc;border:1px solid var(--line);border-radius:8px;padding:2px 8px;font-weight:700;font-size:.85rem}}
.body{{padding:12px 14px 14px}}
.tag{{display:inline-block;font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.05em;padding:2px 8px;border-radius:999px;margin-bottom:8px}}
.tVerde{{background:#1f6f34;color:#d7ffe0}} .tAmarillo{{background:#6b4e00;color:#ffe9a8}} .tGris{{background:#30363d;color:#c9d1d9}}
h3{{margin:0 0 10px;font-size:1.05rem}}
.datos{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin:0 0 10px}}
.datos div{{background:#0d1117;border:1px solid var(--line);border-radius:8px;padding:7px 8px}}
.datos b{{display:block;font-size:.92rem}} .datos span{{color:var(--dim);font-size:.68rem;text-transform:uppercase}}
p{{margin:0 0 8px;font-size:.93rem}}
.why{{color:#c9d1d9}} .pro{{color:#a8d5b0}} .contra{{color:#e0b0a8}}
.acciones{{display:flex;gap:8px;margin-top:12px;flex-wrap:wrap}}
.btn{{flex:1;min-width:130px;text-align:center;background:var(--azul);color:#04121f;font-weight:700;padding:11px;border-radius:9px;text-decoration:none;font-size:.9rem}}
.btn.ghost{{background:transparent;color:var(--azul);border:1px solid var(--azul)}}
table{{width:100%;border-collapse:collapse;font-size:.83rem;background:var(--card);border-radius:10px;overflow:hidden}}
th,td{{padding:8px 6px;border-bottom:1px solid var(--line);text-align:left}}
th{{background:#0d1117;color:var(--dim);font-size:.72rem;text-transform:uppercase}}
td.n{{text-align:right;white-space:nowrap}}
ul.evitar{{list-style:none;padding:0;margin:0}}
ul.evitar li{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:11px 13px;margin:0 0 9px}}
ul.evitar b{{display:block;color:#ff9e8f;margin-bottom:3px}}
ul.evitar span{{color:#c9d1d9;font-size:.9rem}}
ol.check{{padding-left:20px}} ol.check li{{margin:0 0 9px;font-size:.92rem;color:#c9d1d9}}
footer{{color:var(--dim);font-size:.8rem;border-top:1px solid var(--line);padding-top:14px;margin-top:26px}}
.box{{background:#0d1117;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 14px}}
.box p{{margin:0 0 6px;font-size:.9rem;color:#c9d1d9}} .box p:last-child{{margin:0}}
</style>
</head>
<body>
<header>
  <h1>Autos hasta ₡4 000 000</h1>
  <p class="sub">Recomendaciones objetivas sobre 1 455 anuncios de crautos.com · corte 10 de diciembre de 2026</p>
  <div class="stats">
    <div class="stat"><b>1 455</b><span>avisos revisados</span></div>
    <div class="stat"><b>608</b><span>pasaron el filtro</span></div>
    <div class="stat"><b>524</b><span>con km declarado</span></div>
    <div class="stat"><b>12 500</b><span>km/año promedio</span></div>
    <div class="stat"><b>₡3,3 M</b><span>precio mediano</span></div>
  </div>
</header>
<main>
  <div class="box">
    <p><b>Cómo se hizo la lista.</b> Se barrió todo crautos con techo de ₡4 000 000 (1 455 avisos, precio mediano ₡3,3 M, año mediano 2008). Se descartaron avisos de repuestos, choques, taxis y plataformas, y las marcas sin red de repuestos confiable en el país. Quedaron 608.</p>
    <p>De esos, 524 declaraban kilometraje. A cada uno se le calculó <b>km por año</b> (promedio del mercado: 12 500) y <b>precio contra la mediana del mismo modelo y año</b>. Se marcó como sospechoso lo que está por debajo del 60 % de esa mediana o con menos de 4 000 km/año, que es donde aparecen los choques, los motores abiertos y los errores de digitación.</p>
    <p>Lo que sigue no es «lo más barato»: es lo que mejor combina año, kilometraje y facilidad de mantener en Costa Rica. El orden es por perfil de uso, no por precio.</p>
  </div>

  <h2>Las 12 recomendaciones</h2>
  <p style="background:#0d1117;border:1px solid #242c37;border-radius:10px;padding:12px 14px;font-size:.92rem">
    ¿Busca carro chico de ciudad? Hay una página aparte con los cinco modelos que más preguntó:
    <a href="chicos.html" style="color:#58a6ff"><b>Suzuki Alto, Kia Picanto, Kia Morning, Hyundai i10 / Grand i10 y Nissan March</b></a>
    — 67 avisos revisados y 10 finalistas verificados.
  </p>
  <p style="background:#0d1117;border:1px solid #242c37;border-radius:10px;padding:12px 14px;font-size:.92rem">
    ¿Tiene hasta ₡5 millones? <a href="hasta5m.html" style="color:#58a6ff"><b>Lista completa hasta ₡5 000 000 ordenada por índice de recomendación</b></a>
    — 2 605 anuncios barridos, 524 modelos rankeados, 20 verificados uno a uno.
  </p>
  {''.join(cards)}

  <h2>Comparación rápida</h2>
  <table>
    <thead><tr><th>#</th><th>Modelo</th><th>Precio</th><th>Km</th><th>Km/año</th><th>Caja</th><th></th></tr></thead>
    <tbody>{filas}</tbody>
  </table>

  <h2>Lo que hay que evitar</h2>
  <ul class="evitar">{evitar}</ul>

  <h2>Antes de pagar</h2>
  <ol class="check">{check}</ol>

  <footer>
    Precios y kilometrajes tomados de los anuncios el 10 de diciembre de 2026; cambian sin aviso. Los kilometrajes son declarados por el vendedor y no verificados: el RITEVE es la única fuente confiable. Los teléfonos y enlaces llevan directo al aviso original.
  </footer>
</main>
</body>
</html>
"""

open(os.path.join(D, "index.html"), "w").write(HTML)
print("index.html", os.path.getsize(os.path.join(D, "index.html")), "bytes")
