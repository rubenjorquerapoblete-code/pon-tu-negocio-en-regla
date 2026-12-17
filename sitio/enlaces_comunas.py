# Completa la columna "fuente" de datos/tramites.csv con el primer enlace de la sección citada
import csv, re
rows = list(csv.DictReader(open('datos/tramites.csv', encoding='utf-8')))
cols = list(rows[0].keys())
cache = {}
def seccion(arch, num):
    if arch not in cache:
        cache[arch] = open('datos/investigacion/' + arch, encoding='utf-8').read().split('\n')
    L = cache[arch]; out = []; dentro = False
    for l in L:
        m = re.match(r'#{2,4}\s+(\d+(?:\.\d+)*)[\.\s]', l)
        if m:
            n = m.group(1)
            if n == num or n.startswith(num + '.'): dentro = True; continue
            if dentro: break
        if dentro: out.append(l)
    return '\n'.join(out)
falta = []
for r in rows:
    m = re.match(r'ver datos/investigacion/(\S+\.md) §(\d+(?:\.\d+)*)', r['fuente'])
    if not m: continue
    u = re.findall(r'https?://[^\s)\]>"]+', seccion(m.group(1), m.group(2)))
    if u: r['fuente'] = u[0].rstrip('.,;')
    else: falta.append(r['id'])
w = csv.DictWriter(open('datos/tramites.csv', 'w', encoding='utf-8', newline=''), fieldnames=cols)
w.writeheader(); w.writerows(rows)
print('sin enlace:', falta)
