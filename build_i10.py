# -*- coding: utf-8 -*-
"""Lista actualizada: Hyundai i10 / Atos y Suzuki Alto hasta ₡4 000 000."""
import json, os, html

D = os.path.dirname(os.path.abspath(__file__))
R = json.load(open("/tmp/n_rank2.json"))
SIN_KM = json.load(open("/tmp/n_final.json"))

def money(n): return "₡" + format(int(n), ",d").replace(",", " ")

buenos = [t for t in R if not t["sosp"]]
lupa = [t for t in R if t["sosp"]]
sin = [t for t in SIN_KM if not t.get("km")]

OJO = {
 ("ALTO", 800): "800 cc y 47 hp: imbatible en ciudad (5 l/100 km), sufre en carretera con carga y aire. Maletero de 177 litros.",
 ("ALTO", 1000): "Versión 1.0 de tres cilindros: más aguante en carretera que el 800 cc, mismo consumo bajo. Verifique correa y embrague.",
 ("I10", 1100): "i10 de primera generación: 1.1 de cuatro cilindros. Repuestos baratísimos, pero es un diseño de 2008 y sin equipo de seguridad moderno.",
 ("I10", 1200): "1.2 de cuatro cilindros, cadena de distribución. A más de 130 000 km revise suspensión, soportes y embrague.",
 ("GRAND I10", 1200): "Medio segmento más grande: 2,38 m entre ejes y 252 l de maletero. A 149 000 km confirme el aceite de caja si es automático.",
 ("ATOS", 1000): "Años recientes con kilometraje altísimo: casi siempre uso de flota, taxi o renta. Pida el RITEVE completo antes de siquiera negociar.",
}

def ojo(t):
    return OJO.get((t["base"], min(OJO.keys(), key=lambda k: 0) if False else t["ccn"])) or OJO.get((t["base"], t["ccn"])) or "Revise historial de mantenimiento y estado de suspensión."

CARDS = []
for i, t in enumerate(buenos, 1):
    color = "Verde" if i <= 6 else ("Amarillo" if i <= 15 else "Gris")
    ot = OJO.get((t["base"], t["ccn"]), "Revise historial de mantenimiento y suspensión antes de cerrar el trato.")
    rel = "por debajo de" if t["ratio"] < 1 else "en línea con"
    CARDS.append(f"""
    <article class="row c{color}">
      <img src="fotos_i10/{t['id']}.jpg" alt="{html.escape(t['titulo'])}" loading="lazy">
      <div class="info">
        <div class="top"><b class="n">#{i:02d}</b><span class="idx">{t['score']}</span>
          <span class="marca">{html.escape(t['base'])}</span></div>
        <h3>{html.escape(t['titulo'].replace(' • ', ' · '))}</h3>
        <div class="precio">{money(t['precio'])}</div>
        <div class="meta">{t['anio']} · {format(t['km'], ',d').replace(',', ' ')} km · {format(t['kma'], ',d').replace(',', ' ')} km/año · {html.escape(t['trans'])} · {html.escape(t['provincia'])}</div>
        <p class="ojo">{html.escape(ot)}</p>
        <p class="calc">{format(t['kma'], ',d').replace(',', ' ')} km/año contra 12 500 del promedio · precio {rel} la mediana de los {html.escape(t['base'].title())} {t['anio']} ({t['ratio']:.2f}×)</p>
        <div class="acc">
          <a class="btn" href="https://crautos.com/autosusados/cardetail.cfm?c={t['id']}" target="_blank" rel="noopener">Ver anuncio</a>
          <a class="btn ghost" href="tel:{t.get('tel2', t.get('tel', '')).replace('-', '')}">{t.get('tel2', t.get('tel', ''))}</a>
        </div>
      </div>
    </article>""")

lupa_rows = "".join(
    f"<tr><td>{html.escape(t['base'])} {t['anio']}</td><td class='n'>{money(t['precio'])}</td>"
    f"<td class='n'>{t['km']:,}</td><td class='n'>{t['kma']:,}</td>"
    f"<td>{'km imposible' if t['kma'] < 3000 else 'precio 40 % bajo mercado'}</td>"
    f"<td><a href='https://crautos.com/autosusados/cardetail.cfm?c={t['id']}' target='_blank' rel='noopener'>abrir</a></td></tr>"
    for t in lupa).replace(",", " ")

sin_rows = "".join(
    f"<tr><td>{html.escape(t['base'])} {t['anio']}</td><td class='n'>{money(t['precio'])}</td>"
    f"<td>{html.escape(t['trans'])}</td><td>{html.escape(t['provincia'])}</td>"
    f"<td><a href='https://crautos.com/autosudados/cardetail.cfm?c={t['id']}' target='_blank' rel='noopener'>abrir</a></td></tr>"
    for t in sin).replace(",", " ")
sin_rows = sin_rows.replace("autosudados", "autosusados")

HTML = f"""<!doctype html>
<html lang="es-CR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>i10, Atos y Alto hasta ₡4 000 000 — lista actualizada</title>
<style>
:root{{--bg:#0d1117;--card:#161b22;--line:#242c37;--txt:#e6edf3;--dim:#8b949e;--verde:#3fb950;--amb:#d29922;--gris:#6e7681;--azul:#58a6ff}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--bg);color:var(--txt);font:16px/1.55 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,sans-serif}}
header{{padding:26px 18px 16px;background:linear-gradient(160deg,#101820,#0d1117 70%);border-bottom:1px solid var(--line)}}
h1{{margin:0 0 6px;font-size:1.4rem;line-height:1.25}}
.sub{{color:var(--dim);font-size:.9rem;margin:0 0 14px}}
.stats{{display:grid;grid-template-columns:repeat(auto-fit,minmax(92px,1fr));gap:9px}}
.stat{{background:var(--card);border:1px solid var(--line);border-radius:10px;padding:9px}}
.stat b{{display:block;font-size:1.05rem}} .stat span{{color:var(--dim);font-size:.66rem;text-transform:uppercase}}
main{{padding:14px 12px 60px;max-width:760px;margin:0 auto}}
h2{{font-size:1.05rem;margin:24px 0 10px;padding-bottom:6px;border-bottom:1px solid var(--line)}}
.row{{display:flex;gap:11px;background:var(--card);border:1px solid var(--line);border-left:4px solid var(--gris);border-radius:11px;padding:10px;margin:0 0 11px}}
.row.cVerde{{border-left-color:var(--verde)}} .row.cAmarillo{{border-left-color:var(--amb)}}
.row img{{width:104px;height:104px;object-fit:cover;border-radius:8px;flex:0 0 104px;background:#0b0f14}}
.info{{flex:1;min-width:0}}
.top{{display:flex;align-items:center;gap:7px;margin-bottom:2px}}
.top .n{{font-size:.78rem;color:var(--dim)}} .idx{{font-size:.7rem;background:#0d1117;border:1px solid var(--line);border-radius:999px;padding:1px 7px;color:var(--verde)}}
.marca{{font-size:.66rem;text-transform:uppercase;letter-spacing:.05em;color:var(--dim);margin-left:auto}}
h3{{margin:0 0 3px;font-size:.95rem;line-height:1.25}}
.precio{{font-size:1.02rem;font-weight:700;color:#7ee2a8}}
.meta{{font-size:.78rem;color:var(--dim);margin:2px 0 5px}}
.ojo{{margin:0 0 4px;font-size:.8rem;color:#e0b0a8}}
.calc{{margin:0;font-size:.74rem;color:#6e7681}}
.acc{{display:flex;gap:7px;margin-top:7px}}
.btn{{flex:1;text-align:center;background:var(--azul);color:#04121f;font-weight:700;padding:7px;border-radius:7px;text-decoration:none;font-size:.8rem}}
.btn.ghost{{background:transparent;color:var(--azul);border:1px solid var(--azul)}}
table{{width:100%;border-collapse:collapse;font-size:.8rem;background:var(--card);border-radius:10px;overflow:hidden}}
th,td{{padding:7px 6px;border-bottom:1px solid var(--line);text-align:left}}
th{{background:#0d1117;color:var(--dim);font-size:.68rem;text-transform:uppercase}}
td.n{{text-align:right;white-space:nowrap}} table a{{color:var(--azul)}}
.box{{background:#0d1117;border:1px solid var(--line);border-radius:10px;padding:12px 14px;margin:0 0 12px}}
.box p{{margin:0 0 7px;font-size:.9rem;color:#c9d1d9}} .box p:last-child{{margin:0}}
footer{{color:var(--dim);font-size:.78rem;border-top:1px solid var(--line);padding-top:12px;margin-top:24px}}
footer a{{color:var(--azul)}}
</style>
</head>
<body>
<header>
  <h1>i10 · Atos · Alto hasta ₡4 000 000</h1>
  <p class="sub">Lista actualizada el 12 de diciembre de 2026 · precio y kilometraje verificados uno por uno en el anuncio</p>
  <div class="stats">
    <div class="stat"><b>39</b><span>avisos ≤₡4 M</span></div>
    <div class="stat"><b>17</b><span>Alto</span></div>
    <div class="stat"><b>19</b><span>i10 / Grand i10</span></div>
    <div class="stat"><b>3</b><span>Atos</span></div>
    <div class="stat"><b>32</b><span>con km verificado</span></div>
  </div>
</header>
<main>

<div class="box">
  <p><b>Los tres que yo compraría.</b> <b>Alto 2020, ₡3 700 000, 40 000 km</b> (6 667 km/año): el mejor de toda la lista. <b>Alto 2018, ₡4 000 000, 60 500 km</b> (7 562 km/año): un año más viejo, pero con kilometraje igual de bajo. <b>Alto 2022, ₡3 800 000, 51 200 km</b>: el más nuevo que entra en presupuesto, con garantía de fábrica posible.</p>
  <p>Los i10 y Grand i10 buenos siguen estando por encima de ₡4 millones: los que bajan son 2008–2013 con 130 000 a 415 000 km. Y los Atos que aparecen (2019 y 2020) tienen 174 000 y 210 000 km en pocos años: casi seguro flota o renta.</p>
</div>

<h2>{len(buenos)} opciones ordenadas por recomendación</h2>
{''.join(CARDS)}

<h2>Para revisar con lupa ({len(lupa)})</h2>
<table><thead><tr><th>Modelo</th><th>Precio</th><th>Km</th><th>Km/año</th><th>Señal de alerta</th><th></th></tr></thead>
<tbody>{lupa_rows}</tbody></table>

<h2>Sin kilometraje declarado ({len(sin)})</h2>
<p style="font-size:.86rem;color:#8b949e">No los puedo evaluar sin ese dato. Si le interesa alguno, pídalo antes de mover un dedo.</p>
<table><thead><tr><th>Modelo</th><th>Precio</th><th>Caja</th><th>Provincia</th><th></th></tr></thead>
<tbody>{sin_rows}</tbody></table>

<h2>Cómo se ordenó</h2>
<div class="box">
  <p>Índice de 0 a 100 con cuatro pesos: <b>30 %</b> km por año contra el promedio del mercado (12 500), <b>30 %</b> precio contra la mediana de ese mismo modelo y año, <b>15 %</b> antigüedad y <b>25 %</b> facilidad de repuestos y reventa (Suzuki 94, Hyundai 88).</p>
  <p>Se descartaron del ranking los avisos con menos del 62 % de la mediana de su modelo y año y los que declaran menos de 3 000 km al año: ahí aparecen los choques, los motores abiertos y los errores de digitación. Van aparte, en la tabla de lupa.</p>
</div>

<footer>
  Precios y kilometrajes verificados el 12 de diciembre de 2026 contra cada anuncio de crautos.com. Son declarados por el vendedor: el RITEVE es la única fuente que los confirma.
  <br><a href="index.html">Lista general hasta ₡4 M</a> · <a href="hasta5m.html">Hasta ₡5 M por recomendación</a> · <a href="chicos.html">City cars</a> · <a href="guion-psico.html">Guion del video</a>
</footer>
</main>
</body>
</html>
"""
open(os.path.join(D, "i10-atos-alto.html"), "w").write(HTML)
print("i10-atos-alto.html", os.path.getsize(os.path.join(D, "i10-atos-alto.html")), "| cards", len(CARDS), "| lupa", len(lupa), "| sin km", len(sin))
