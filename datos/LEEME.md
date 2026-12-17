# Datos del producto (etapa 0)

Aquí vive la información que muestra el sitio. **Ningún dato entra sin fuente oficial.**

## Archivos

| Archivo | Qué contiene |
|---|---|
| `tramites.csv` | Una fila por trámite y comuna (o "nacional"): documentos, costo, plazo, fuente y estado. |
| `rubros.csv` | Qué trámites le tocan a cada rubro piloto y en qué orden. |
| `por-confirmar.md` | Lista de dudas abiertas: qué falta, a quién preguntar. |
| `indice-rm.csv` | Índice liviano de las otras 49 comunas de la RM: solo enlaces oficiales y contactos. |
| `investigacion/` | Informes completos con cita textual, enlace y estado de cada dato (nacional, Santiago, Maipú, Puente Alto). Aquí están también los contactos. |

Se pueden abrir con Excel o Google Sheets (Archivo → Importar → subir el archivo).

## Columnas de `tramites.csv`

- **id**: código corto del trámite (ej. `sii-inicio`).
- **ambito**: `nacional`, `santiago`, `maipu` o `puente-alto`.
- **tramite** / **institucion**
- **documentos**, **costo**, **plazo**: tal como lo dice la fuente. Si no está, se escribe `POR CONFIRMAR`.
- **en_linea**: enlace al trámite en línea, si existe.
- **norma**: ley o reglamento que lo respalda.
- **fuente**: enlace exacto donde se leyó el dato.
- **revisado**: fecha de revisión (AAAA-MM-DD).
- **estado**: `confirmado` o `por confirmar`.
- **notas**
