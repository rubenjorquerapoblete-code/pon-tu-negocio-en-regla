# Convierte datos/*.csv en sitio/datos.js (ejecutar de nuevo cuando cambien los CSV)
import csv, json
t = list(csv.DictReader(open('datos/tramites.csv', encoding='utf-8')))
r = list(csv.DictReader(open('datos/rubros.csv', encoding='utf-8')))
open('sitio/datos.js', 'w', encoding='utf-8').write(
    'const TRAMITES=' + json.dumps({x['id']: x for x in t}, ensure_ascii=False) +
    ';\nconst PASOS=' + json.dumps(r, ensure_ascii=False) + ';\n')
