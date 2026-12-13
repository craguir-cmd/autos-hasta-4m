# -*- coding: utf-8 -*-
"""Top 5 objetivo entre todos los autos revisados (≤ ₡4 M), con enlaces."""
import json, os

D = os.path.dirname(os.path.abspath(__file__))
V = json.load(open("/tmp/top5_verif.json"))
U = {str(t["id"]): t for t in json.load(open("/tmp/top_unif.json"))}

def money(n): return "₡" + format(int(n), ",d").replace(",", " ")

TOP = [
 dict(id=64420307, rank=1, por=("El mejor kilómetro por año de toda la lista: 6 667 km anuales en un carro de 2020, "
      "a ₡3 700 000. Es el más nuevo del top con el kilometraje más bajo, y el más barato de mantener: 800 cc, "
      "4,2 litros a los 100 en ciudad, repuestos Suzuki por todo el país y reventa que no se cae."),
      rev=("Es 800 cc y 47 hp: en carretera con cinco personas y aire sufre en subida. Revisar clutch y que no haya "
           "sido carro de plataforma. Maletero de 177 litros.")),
 dict(id=88590696, rank=2, por=("El más confiable de todos los vistos, sin discusión: Corolla 1.8 automático con 100 000 km "
      "y 6 667 al año. Es el único del top que aguanta 300 000 km sin historias y el único cuyo precio no va a caer "
      "más de lo que ya cayó."),
      rev=("Tiene 15 años: suspensión, bujes, radiadores y mangueras son el gasto real, no el motor. Consume como un 1.8 "
           "viejo (10-11 l/100 km en ciudad). Verificar que la caja automática no tenga tirones en frío.")),
 dict(id=23257815, rank=3, por=("El mismo dinero que el Alto con más carro: Celerio 2018, 1.0 de cuatro cilindros, cinco puertas, "
      "más espacio y mejor andar en carretera, por ₡3 650 000 y 93 500 km. Es la opción si el Alto le queda chico."),
      rev=("11 688 km al año: no es bajo, es normal-alto. Revisar correa si aplica, soportes de motor y estado de la "
           "dirección. Preguntar por el uso: mucho carro de reparto en este modelo.")),
 dict(id=90390246, rank=4, por=("El único del top que es un carro completo y no un city car: Kia Rio 2016, 1.4, con 105 000 km y "
      "₡3 500 000, el precio más bajo de los cinco. Maletero de 288 litros, cinco plazas cómodas y aire que enfría de verdad."),
      rev=("10 500 km al año y 10 años encima: embrague, amortiguadores y bobinas son lo que sigue. Verificar que no tenga "
           "golpe en la parte baja y que el A/C no tenga fuga.")),
 dict(id=42198655, rank=5, por=("El mejor automático de ciudad por debajo de ₡4 M: Kia Morning 2015 con 64 380 km, el automático "
      "con menos uso de todo lo revisado, a ₡3 800 000. Caja de convertidor, no doble embrague: menos riesgo que un DSG."),
      rev=("Caja automática de 11 años: pedir que esté fría al llegar y probar cambios en subida. Cambio de aceite de caja "
           "cada 60 000 km, y preguntar si se lo hicieron.")),
]

CERCA = [21020814, 20831072, 74039617, 71443978, 98063235]

BAR = lambda label, val: f'<div class="bar"><span>{label}</span><i style="width:{max(2,min(100,val)):.0f}%"></i><b>{val:.0f}</b></div>'

cards = []
for c in TOP:
    t = U[str(c["id"])]; v = V[str(c["id"])]
    cards.append(f"""
  <article class="card r{c['rank']}">
    <div class="rank">{c['rank']}</div>
    <img src="fotos_top5/{c['id']}.jpg" alt="{t['titulo']}">
    <div class="body">
      <h2>{t['titulo'].replace(' • 5 Pas.', '')}</h2>
      <div class="price">{money(t['precio'])} <small>· índice {t['score2']:.1f}</small></div>
      <div class="specs">{t['anio']} · {t['km']:,} km · {t['kma']:,} km/año · {t['ccn']} cc · {t['trans']} · {t['provincia']}</div>
      <div class="bars">
        {BAR('Confiabilidad', t['conf'])}{BAR('Km/año', min(100,100-(t['kma']-5000)/190))}{BAR('Precio vs mercado', max(0,min(100,100-(t['ratio']-.80)*230)))}{BAR('Economía de uso', t['cons'])}
      </div>
      <p class="why">{c['por']}</p>
      <p class="rev"><b>Qué revisar:</b> {c['rev']}</p>
      <div class="acc">
        <a class="btn" href="https://crautos.com/autosusados/cardetail.cfm?c={c['id']}" target="_blank" rel="noopener">Ver anuncio</a>
        <a class="btn ghost" href="tel:{v['tel'].replace('-','')}">{v['tel']}</a>
      </div>
      <div class="foot">Publicado {v['ingreso']} · {v['visto']} vistas · estado declarado: {t['estado']}</div>
    </div>
  </article>""")

cerca = []
for i in CERCA:
    t = U[str(i)]; v = V[str(i)]
    cerca.append(f"""<a class="mini" href="https://crautos.com/autosusados/cardetail.cfm?c={i}" target="_blank" rel="noopener">
      <img src="fotos_top5/{i}.jpg" alt="" loading="lazy">
      <div><b>{t['titulo'].replace(' • 5 Pas.','')}</b>
      <span>{money(t['precio'])} · {t['km']:,} km · {t['kma']:,}/año · {t['trans'][:4]}</span>
      <em>{t['score2']:.1f}</em></div></a>""")

HTML = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Top 5 objetivo — carros hasta ₡4 000 000</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#242c37;--txt:#e6edf3;--dim:#8b949e;--verde:#3fb950;--amb:#d29922;--azul:#58a6ff;--rojo:#f85149}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--txt);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}}
header{{padding:26px 18px 18px;background:linear-gradient(160deg,#101a22,#0d1117 70%);border-bottom:1px solid var(--line)}}
h1{{margin:0 0 6px;font-size:1.35rem;line-height:1.25}}
.sub{{color:var(--dim);font-size:.88rem;margin:0}}
main{{padding:14px 12px 60px;max-width:760px;margin:0 auto}}
.card{{position:relative;background:var(--card);border:1px solid var(--line);border-radius:14px;padding:12px;margin:0 0 16px;overflow:hidden}}
.card.r1{{border-color:#1f6f3d;box-shadow:0 0 0 1px #1f6f3d inset}}
.rank{{position:absolute;top:0;right:0;background:#1f6feb;color:#fff;font-weight:800;font-size:.9rem;padding:4px 12px;border-bottom-left-radius:10px}}
.card.r1 .rank{{background:#238636}}
.card img{{width:100%;height:150px;object-fit:cover;border-radius:9px;background:#0b0f14}}
.card h2{{margin:10px 0 2px;font-size:1.05rem;line-height:1.25}}
.price{{font-size:1.15rem;font-weight:800;color:#7ee2a8}} .price small{{font-weight:400;font-size:.72rem;color:var(--dim)}}
.specs{{font-size:.78rem;color:var(--dim);margin:3px 0 8px}}
.bars{{margin:0 0 10px}}
.bar{{display:flex;align-items:center;gap:7px;font-size:.68rem;color:var(--dim);margin:3px 0}}
.bar span{{flex:0 0 108px}} .bar i{{flex:1;height:6px;background:#0d1117;border-radius:5px;display:block;position:relative}}
.bar i::after{{content:"";position:absolute;left:0;top:0;bottom:0;width:100%;background:linear-gradient(90deg,#238636,#3fb950);border-radius:5px;opacity:.85}}
.bar b{{flex:0 0 24px;text-align:right;color:#c9d1d9;font-size:.68rem}}
.why{{margin:0 0 6px;font-size:.87rem;color:#c9d1d9}}
.rev{{margin:0 0 10px;font-size:.82rem;color:#e0b0a8}}
.acc{{display:flex;gap:8px}}
.btn{{flex:1;text-align:center;background:var(--azul);color:#04121f;font-weight:700;padding:9px;border-radius:8px;text-decoration:none;font-size:.85rem}}
.btn.ghost{{background:transparent;color:var(--azul);border:1px solid var(--azul)}}
.foot{{margin-top:8px;font-size:.68rem;color:#6e7681}}
h3{{font-size:1rem;margin:26px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}}
.mini{{display:flex;gap:10px;align-items:center;background:var(--card);border:1px solid var(--line);border-radius:10px;padding:8px;margin:0 0 8px;text-decoration:none;color:inherit}}
.mini img{{width:64px;height:48px;object-fit:cover;border-radius:6px;flex:0 0 64px}}
.mini div{{flex:1;min-width:0}} .mini b{{display:block;font-size:.86rem}}
.mini span{{display:block;font-size:.72rem;color:var(--dim)}} .mini em{{font-size:.72rem;color:var(--verde);font-style:normal}}
.box{{background:#0d1117;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 12px}}
.box p{{margin:0 0 8px;font-size:.88rem;color:#c9d1d9}} .box p:last-child{{margin:0}}
.box.no{{border-color:#5c2b2b;background:#1f1315}}
.box ul{{padding-left:18px;margin:6px 0 0}} .box li{{font-size:.86rem;color:#c9d1d9;margin-bottom:6px}}
footer{{color:var(--dim);font-size:.78rem;border-top:1px solid var(--line);padding-top:12px;margin-top:24px}}
footer a{{color:var(--azul)}}
</style>
</head>
<body>
<header>
  <h1>Top 5 · lo más recomendable hasta ₡4 000 000</h1>
  <p class="sub">Entre los 282 avisos revisados (i10/Atos/Alto, city cars, general ≤₡5 M, Trax y EcoSport) · verificado el 13 de diciembre de 2026</p>
</header>
<main>

<div class="box">
  <p><b>Cómo se eligió, en una línea:</b> índice de 0 a 100 con seis factores — confiabilidad y costo de mantenimiento 30 %, km por año 20 %, precio contra la mediana de su modelo y año 20 %, antigüedad 10 %, liquidez de reventa 10 % y economía de combustible 10 %. Se descartó todo aviso con menos de 3 000 km/año declarados o con precio por debajo del 62 % de su mediana (ahí viven los choques y los km falsos).</p>
  <p><b>Regla adicional:</b> no repetí modelo. Por eso no aparece el Alto 2018 (₡4 000 000, 60 500 km), que técnicamente quedaba segundo pero es el mismo carro que el #1, un año más viejo y más caro.</p>
</div>

{''.join(cards)}

<h3>Cerca del top (6 al 10)</h3>
{''.join(cerca)}

<h3>Los dos que revisamos y no entran</h3>
<div class="box no">
  <ul>
    <li><b>Chevrolet Trax 2013 — ₡3 000 000, 102 000 km.</b> Es el Trax más barato del mercado (mediana ₡4,05 M) y por eso tentador. No entra porque: correa de distribución sin comprobar, fugas conocidas de termostato y bomba de agua, reventa floja y <b>dos meses publicado sin venderse</b>. Es compra de mecánico, no de shopping. <a href="https://crautos.com/autosusados/cardetail.cfm?c=18141006" target="_blank" rel="noopener">ver</a></li>
    <li><b>Ford EcoSport 2015 diésel — ₡3 450 000, 182 000 km.</b> Descartado: diésel con turbo a 182 000 km junta inyectores, DPF y bimasa (₡1,5 M potenciales), el ahorro de combustible no se paga con el uso de menos de 25 000 km/año, y solo hay 9 EcoSport en todo el mercado. <a href="https://crautos.com/autosusados/cardetail.cfm?c=56154701" target="_blank" rel="noopener">ver</a></li>
  </ul>
</div>

<div class="box">
  <p><b>Si el uso cambia, el orden cambia:</b> ciudad pura y poco presupuesto → #1; carretera y familia → #2 o #4; automático obligatorio → #5; querés lo más nuevo posible → Celerio 2018 (#3) o Alto 2022 (₡3 800 000, 51 200 km).</p>
</div>

<footer>
  Precios, kilometrajes y teléfonos verificados uno por uno contra el anuncio el 13 de diciembre de 2026. Son datos declarados por el vendedor: el RITEVE y una revisión mecánica son lo único que los confirma.
  <br><a href="index.html">Lista general hasta ₡4 M</a> · <a href="hasta5m.html">Hasta ₡5 M</a> · <a href="i10-atos-alto.html">i10 · Atos · Alto</a> · <a href="chicos.html">City cars</a>
</footer>
</main>
</body>
</html>
"""
open(os.path.join(D, "top5.html"), "w").write(HTML)
print("top5.html", os.path.getsize(os.path.join(D, "top5.html")), "cards", len(cards), "cerca", len(cerca))
