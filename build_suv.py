# -*- coding: utf-8 -*-
"""SUV/crossover estilo Trax hasta ₡5 000 000 — lista objetiva."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))
R = {str(t["id"]): t for t in json.load(open("/tmp/suv_rank.json"))}
V = json.load(open("/tmp/suv_verif.json"))

def money(n): return "₡" + format(int(n), ",d").replace(",", " ")

A = [  # hasta ₡4 000 000
 (18141006, "El más barato de los SUV modernos y el que usted mandó. Índice alto por precio (27 % bajo la mediana de los Trax 2013) y por 7 846 km/año. Su talón de Aquiles es la correa de distribución: si no hay recibo de cambio cerca de los 100 000, es riesgo de motor completo. Y lleva dos meses publicado.",
  "Correa con recibo, fugas de termostato y bomba de agua, suspensión delantera, y choque estructural con escáner."),
 (39194687, "La alternativa racional al Trax: Kia Soul 1.6 automático, 9 200 km/año, ₡3 250 000. Plataforma de Rio, mecánica simple, caja de convertidor (no doble embrague) y muchísimo espacio interior para su tamaño. Caja y repuestos Kia son fáciles de encontrar.",
  "Aceite de caja cada 60 000 km (pregunte si lo hicieron), bujes delanteros, y que el A/C enfríe en tráfico, que es su punto débil."),
 (62631064, "Duster 2016 a ₡3 400 000: el SUV más grande por el dinero, con 210 mm al piso. El problema son los 152 000 km (15 200 al año) y que Renault cobra caro en repuestos de suspensión. Es compra de mecánico conocido, no de lote.",
  "Embrague, amortiguadores y rótulas, fuga de aceite por retenes, y historial de mantenimiento con facturas."),
 (91713713, "El mejor kilometraje de todo el tramo bajo ₡4 M: Duster 2019 con 73 000 km (10 429 al año) por ₡4 000 000 exactos. Más nuevo y bastante menos caminado que el Duster 2016, por ₡600 mil más.",
  "Es 1.6 de gasolina: revise que no tenga la versión con problemas de bobinas. Consumo real 8–9 l/100 km, frenos y rótulas delanteras."),
]

B = [  # ₡4 a ₡5 000 000
 (9068609, "El índice más alto de toda la lista: Ignis 2018 con 55 770 km (6 971 al año) a ₡4 830 000. Es más hatchback alto que SUV, pero comparte la posición de manejo y la altura. Motor 1.2 de cuatro cilindros, cadena, y Suzuki tiene la mejor relación repuesto/precio del país.",
  "Que no haya sido de plataforma de aplicación, revisar clutch y que las llantas no estén escalonadas (señal de suspensión)."),
 (8233810, "Mismo carro, versión GLX y un poco más de equipo: 60 000 km por ₡4 900 000. Si la diferencia de ₡70 mil le da aire acondicionado y pantalla, vale la pena.",
  "Igual que el anterior, más: revisar que el GLX no haya sido chocado en la parte trasera (es el golpe típico de city car)."),
 (87238926, "El Trax más sano del mercado: 2018, 54 000 km, mecánico, a ₡5 000 000. Es el único Trax con kilometraje bajo y sin historial de publicación eterna. A cambio, paga el doble que el Trax 2013 por cinco años más de carro.",
  "Igual hay que confirmar correa (el 1.8 la usa), y revisar que no tenga golpe: un Trax 2018 a ese precio suele esconder algo."),
 (3738513, "EcoSport 2016 de gasolina a ₡4 554 000 con 109 054 km: la versión simple, sin el riesgo del diésel que revisamos. 200 mm al piso y repuestos Ford accesibles. Consumo 8–9 l/100 km.",
  "Bomba de agua y termostato (falla típica), suspensión trasera y que la dirección no tenga juego."),
 (92605863, "El más nuevo que entra en presupuesto: Duster 2021 con 61 000 km (12 200 al año) a ₡4 650 000. Un año de garantía de fábrica vencida ya, pero carrocería y suspensión de 2021 se notan.",
  "Verificar si es 1.6 SCe, estado de la correa, y que no haya sido de flota (los Duster 2021 aparecen mucho en renta)."),
]

X = [  # descartados con razón
 (95524198, "Mitsubishi ASX 2012 · ₡5 000 000 · 134 000 km", "Publicado desde el 28 de abril: ocho meses sin venderse a precio de mercado. Estado declarado «Bueno», no «Excelente». A ese precio hay Trax 2018 y Duster 2021."),
 (96606971, "Chevrolet Trax 2015 AT · ₡3 500 000 · 150 077 km", "Estado declarado **«Regular»** y 150 077 km en una caja automática de 11 años. El vendedor ya le dijo lo que hay."),
 (6915550, "Chevrolet Trax 2013 AT · ₡4 094 000 · 122 034 km", "Es el mismo carro del #1 —mismo año, misma caja automática— por **₡1 094 000 más** y con 20 000 km más. No hay razón para pagarlo."),
 (73740929, "Chery Tiggo 2 PRO MAX «2026» · ₡2 000 000 · 8 289 km", "Precio sin ningún sentido de mercado: ese carro nuevo ronda los ₡12 millones. O es un error de digitación, o es prima/enganche, o es una estafa. No se emocione con este aviso."),
]

def bar(label, val):
    return f'<div class="bar"><span>{label}</span><i style="width:{max(3,min(100,val)):.0f}%"></i><b>{val:.0f}</b></div>'

def card(cid, rank, por, rev):
    t = R[str(cid)]; v = V[str(cid)]
    return f"""
  <article class="card">
    <div class="rank">{rank}</div>
    <img src="fotos_suv/{cid}.jpg" alt="{t['titulo']}" loading="lazy">
    <div class="body">
      <h2>{t['titulo'].replace(' • 5 Pas.','')}</h2>
      <div class="price">{money(t['precio'])} <small>· índice {t['score']:.1f}</small></div>
      <div class="specs">{t['anio']} · {t['km']:,} km · {t['kma']:,} km/año · {v['cc']} cc · {v['trans']} · estado: {v['estado']}</div>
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

xrows = "".join(
    f"<li><b>{t}</b> — {d} <a href='https://crautos.com/autosusados/cardetail.cfm?c={cid}' target='_blank' rel='noopener'>ver</a></li>"
    for cid, t, d in X).replace("**", "")

HTML = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SUV estilo Trax hasta ₡5 000 000 — lista objetiva</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#242c37;--txt:#e6edf3;--dim:#8b949e;--verde:#3fb950;--azul:#58a6ff}}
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
  <h1>SUV estilo Trax · hasta ₡5 000 000</h1>
  <p class="sub">47 crossovers y SUV subcompactos publicados con año 2011 o más nuevo y precio bajo ₡5 M · verificado el 13 de diciembre de 2026</p>
</header>
<main>

<div class="box">
  <p><b>Qué busqué:</b> el mismo tipo de carro que el Trax — subcompacto, 5 puertas, posición alta, tracción delantera. Revisé 118 avisos de 19 modelos (Trax, Tracker, EcoSport, Kicks, Duster, Captur, Soul, Vitara, SX4, ASX, 2008, T-Cross, C-HR, Juke, Renegade, ZS, Tiggo, S2, S3) y quedaron 47 con año 2011+ y precio bajo ₡5 M. Después verifiqué aparte Honda HR-V y CR-V, Mazda CX-3 y CX-5, Kia Niro, Fiat 500X y Haval: de todo eso, bajo ₡5 M solo existe CR-V de 1998 a 2008 y un Haval M2 2014 (₡3 100 000, 98 000 km, reventa prácticamente nula). No hay HR-V, ni CX-3, ni CX-5, ni Niro en presupuesto.</p>
  <p><b>Cómo se ordena:</b> confiabilidad y costo de mantenimiento 30 % · km por año 20 % · precio contra la mediana de su modelo y año 20 % · antigüedad 10 % · liquidez de reventa 10 % · economía de combustible 10 %. Penalización extra por diésel, turbo y 4x4, que encarecen el mantenimiento.</p>
  <p><b>El dato primero:</b> en este segmento, hasta ₡5 M, lo que hay son carros de 2012 a 2019 con kilometrajes reales de 10 000 a 15 000 al año. No hay SUV nuevo, ni seminuevo bueno, por debajo de ₡5 M. Lo que existe es esto, y hay que escoger bien.</p>
</div>

<h3>Hasta ₡4 000 000</h3>
{lift(A)}

<h3>De ₡4 a ₡5 000 000</h3>
{lift(B)}

<h3>Con reserva o directamente descartados</h3>
<div class="box no"><ul>{xrows}</ul></div>

<h3>Los SUV «grandes» que caben en ₡5 M: no</h3>
<div class="box">
  <p>Busqué también Tucson, Sportage, RAV4, CR-V, Qashqai, Tiguan y Outlander por debajo de ₡5 M. Lo que aparece: Tucson 2006 desde ₡1,8 M, Sportage de 1993 a 1999, RAV4 de 1997–1998, Outlander 2003–2006, Qashqai 2009–2012 a ₡4,1 M, Tiguan 2010–2015 a ₡3,9–4 M y CR-V de 1998 a 2008 (desde ₡2,3 M, con 130 000 a 350 000 km).</p>
  <p>Son carros de 10 a 30 años, con consumo de 10–13 l/100 km y repuestos de importación. Un Tucson 2006 a ₡2 M no es más carro que el Soul 2013 a ₡3,25 M: es más viejo, más caro de mantener y más difícil de vender. Por eso no entran.</p>
</div>

<div class="box">
  <p><b>Y el costo real de subirse a un SUV:</b> contra el Alto del top 5, cualquiera de estos gasta 2 a 4 litros más por cada 100 km (₡250 a ₡500 más por cada 100 km) y los repuestos son 30–60 % más caros. La ventaja es espacio, seguridad pasiva y postura de manejo. Si va a hacer 10 000 km al año en ciudad, el Alto sigue siendo la decisión económica; si necesita espacio y carretera, el Trax de ₡3 M o el Soul de ₡3,25 M son la entrada más barata al segmento.</p>
</div>

<footer>
  Precios, kilometrajes, estado declarado y teléfonos verificados uno por uno contra el anuncio el 13 de diciembre de 2026. Todo dato es declarado por el vendedor: el RITEVE y una revisión mecánica son lo único que lo confirma.
  <br><a href="top5.html">Top 5 general</a> · <a href="i10-atos-alto.html">i10 · Atos · Alto</a> · <a href="index.html">Lista general ≤₡4 M</a> · <a href="hasta5m.html">Hasta ₡5 M</a>
</footer>
</main>
</body>
</html>
"""
open(os.path.join(D, "suv.html"), "w").write(HTML)
print("suv.html", os.path.getsize(os.path.join(D, "suv.html")), "| A", len(A), "B", len(B), "X", len(X))
