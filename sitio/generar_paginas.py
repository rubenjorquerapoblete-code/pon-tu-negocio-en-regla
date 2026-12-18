# Crea una página por rubro y comuna (para Google), y sitemap.xml (robots.txt no sirve en una subcarpeta de github.io).
# Ejecutar desde la carpeta principal, después de generar_datos.py:
#   python3 sitio/generar_paginas.py
import csv, re, html
from datetime import date

BASE = 'https://rubenjorquerapoblete-code.github.io/pon-tu-negocio-en-regla/'
INDEX = 'sitio/index.html'
idx = open(INDEX, encoding='utf-8').read()
css = re.search(r'<style>(.*?)</style>', idx, re.S).group(1)
sel = lambda i: re.findall(r'<option value="([^"]+)">([^<]+)</option>',
                           re.search(r'<select id="%s">(.*?)</select>' % i, idx, re.S).group(1))
RUBROS, COMUNAS = sel('rubro'), sel('comuna')
T = {x['id']: x for x in csv.DictReader(open('datos/tramites.csv', encoding='utf-8'))}
P = list(csv.DictReader(open('datos/rubros.csv', encoding='utf-8')))
e = lambda s: html.escape(str(s or ''), quote=True)
etq = lambda s: ('<span class="etq confirmado">confirmado</span>' if s == 'confirmado'
                 else '<span class="etq porconf">por confirmar</span>')
link = lambda u, t: f'<a href="{e(u)}" target="_blank" rel="noopener">{t}</a>' if re.match(r'https?:', u or '') else ''
nombre = lambda txt: txt.split(' / ')[0].split(' (')[0].lower()

def pasos(rubro, com):
    ps = sorted([p for p in P if p['rubro'] == rubro], key=lambda p: int(p['orden'] or 99))
    ps.sort(key=lambda p: p['orden'] == '0')
    out = []
    for i, p in enumerate(ps):
        ts = [T[x.strip()] for x in p['tramite_ids'].split(';') if x.strip() in T]
        ts = [t for t in ts if t['ambito'] in ('nacional', com)]
        out.append((i, p, ts))
    return out

def cuerpo(rubro, com):
    h = ''
    for i, p, ts in pasos(rubro, com):
        tag = 'Ojo' if p['orden'] == '0' else f'Paso {i + 1}'
        h += f'<div class="paso"><h3>{tag}: {e(p["paso"])} {etq(p["estado"])}</h3><div class="cond">{e(p["condicion"])}</div>'
        for t in ts:
            enl = ' · '.join(x for x in (link(t['en_linea'], 'Hacerlo en línea'), link(t['fuente'], 'Ver fuente oficial')) if x)
            h += (f'<dl><dt>{e(t["tramite"])} — {e(t["institucion"])} {etq(t["estado"])}</dt>'
                  f'<dd><b>Documentos:</b> {e(t["documentos"])}</dd><dd><b>Costo:</b> {e(t["costo"])}</dd>'
                  f'<dd><b>Plazo:</b> {e(t["plazo"])}</dd><dd>{enl} · revisado {e(t["revisado"])}</dd></dl>')
        if not ts:
            h += '<p><i>Datos de esta comuna: por confirmar.</i></p>'
        h += '</div>'
    return h

def lista(actual=None):
    h = ''
    for rv, rt in RUBROS:
        h += f'<li>{e(rt)}: ' + ', '.join(
            (e(ct) if f'{rv}-{cv}' == actual else f'<a href="{rv}-{cv}.html">{e(ct)}</a>')
            for cv, ct in COMUNAS) + '</li>'
    return f'<ul>{h}</ul>'

AVISO = re.search(r'<div class="aviso">.*?</div>', idx, re.S).group(0)
urls = [BASE]
for rv, rt in RUBROS:
    for cv, ct in COMUNAS:
        slug = f'{rv}-{cv}'
        ps = [p['paso'] for _, p, _ in pasos(rv, cv) if p['orden'] != '0']
        titulo = f'Permisos para {nombre(rt)} en {ct}: trámites paso a paso'
        desc = (f'Qué trámites necesitas para formalizar un negocio de {rt.lower()} en {ct}: '
                + '; '.join(ps[:3]) + '. Con enlaces a fuentes oficiales.')[:300]
        pag = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(titulo)} | Pon tu negocio en regla</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{BASE}{slug}.html">
<meta property="og:title" content="{e(titulo)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:type" content="article">
<meta property="og:url" content="{BASE}{slug}.html">
<meta property="og:locale" content="es_CL">
<meta property="og:image" content="https://rubenjorquerapoblete-code.github.io/pon-tu-negocio-en-regla/imagen-redes.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Pon tu negocio en regla: lista de trámites con casillas marcadas">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="icon" href="favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="theme-color" content="#0b6b4f">
<style>{css}</style>
</head>
<body><main>
<p><a href="./">← Pon tu negocio en regla</a></p>
<h1>{e(titulo)}</h1>
<p class="sub">Si tienes un negocio de {e(rt.lower())} en {e(ct)} (Región Metropolitana, Chile) y quieres ponerlo en regla, estos son los trámites, en orden, con lo que piden, cuánto cuestan y dónde hacerlos.</p>
<button onclick="window.print()" style="display:block;background:transparent;color:var(--ac);border:2px solid var(--ac)">Imprimir o guardar esta lista (PDF)</button>
{cuerpo(rv, cv)}
{AVISO}
<h2>Otros rubros y comunas</h2>
{lista(slug)}
<footer>Privacidad: este sitio no pide datos personales ni usa cookies.</footer>
</main></body></html>
'''
        open(f'sitio/{slug}.html', 'w', encoding='utf-8').write(pag)
        urls.append(f'{BASE}{slug}.html')

# Lista de guías dentro de index.html (para que Google encuentre las páginas)
bloque = '<!--GUIAS-->\n<h2>Guías por rubro y comuna</h2>\n' + lista() + '\n<!--/GUIAS-->'
idx = re.sub(r'<!--GUIAS-->.*?<!--/GUIAS-->', lambda m: bloque, idx, flags=re.S)
open(INDEX, 'w', encoding='utf-8').write(idx)

hoy = date.today().isoformat()
open('sitio/sitemap.xml', 'w', encoding='utf-8').write(
    '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{u}</loc><lastmod>{hoy}</lastmod></url>\n' for u in urls) + '</urlset>\n')
print(len(urls) - 1, 'páginas creadas')
