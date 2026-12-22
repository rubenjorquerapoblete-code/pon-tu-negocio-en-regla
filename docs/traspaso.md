# Traspaso a conversación nueva (actualizado 22-12-2026)

Proyecto: "Pon tu negocio en regla" (Chile). Repositorio público: pon-tu-negocio-en-regla (desde 17-12; el antiguo abre-tu-negocio queda privado como respaldo). Leer CLAUDE.md y docs/pendientes.md.

## Hecho
- Etapa 0: fichas con fuente oficial (datos/), 3 comunas piloto (Santiago, Maipú, Puente Alto), 5 rubros, 6 correos listos (docs/correos.md).
- Nombre elegido: "Pon tu negocio en regla" (falta revisar INAPI y NIC.cl).
- Etapa 1: sitio en sitio/ (rubro + comuna -> pasos; imprimir PDF; casilla "ya lo hice"; privacidad). Ya está en main.
- Los 23 trámites de comuna tienen enlace oficial (no verificados desde el servidor, que los bloquea).

## Revisión diaria 20-12-2026
- Sitio y sitemap.xml responden (200).
- Resuelto punto 5 de por-confirmar: inicio de actividades SII sin costo (fuente SII). Ya en datos/ (main).
- Solicitud de cambio #2 (sitio regenerado) aprobada y unida a main el 20-12-2026.
- Próximo punto a revisar: 8 o 9 (Ley 21.770 / Ley 21.815 en LeyChile).

## Revisión diaria 21-12-2026
- Sitio y sitemap.xml responden (200).
- Resuelto punto 9 de por-confirmar: los cambios de la Ley 21.815 al DL 3.063 aún no rigen (reglamento en borrador; fuente BCN y Mineconomía). Solo en datos/ (main); el sitio no cambia.

## Revisión diaria 22-12-2026
- Sitio, sitemap.xml y sus 16 páginas responden (200).
- Resuelto punto 7: una tienda que vende solo alimento para mascotas no está obligada a comunicar inicio de actividades al SAG (Res. SAG 2.538/2024).
- Resuelto en parte punto 8: municipalidades y Seremi de Salud siguen con plazo 31-12-2027 para usar solo SUPER (DFL 1/2026). Falta saber si salió el reglamento del SUPER y el decreto de clasificación.
- Solo cambian datos/ y docs/ (main). El trámite del SAG no se muestra en ningún rubro, así que no hizo falta cambiar el sitio; `sitio/datos.js` se pondrá al día la próxima vez que se regenere.
- Dato útil: el Diario Oficial sí abre desde el servidor. Índice por día: https://www.diariooficial.interior.gob.cl/edicionelectronica/index.php?date=DD-MM-AAAA (algunos días tienen dos ediciones). SAG, ChileAtiende y LeyChile no abren directo.
- Próximo punto a revisar: 3 (arancel de la autorización sanitaria), buscando el decreto en el Diario Oficial.

## Pendiente (lo hace el dueño)
1. HECHO 18-12-2026: sitio publicado en https://rubenjorquerapoblete-code.github.io/pon-tu-negocio-en-regla/ (inicio, 15 páginas por rubro y comuna, y sitemap.xml cargan bien). Verificado en Google Search Console el 18-12 (archivo sitio/google87a93b68c7548fcf.html; no borrarlo). Imagen para redes y favicon listos. Página de estado: docs/estado.html.
2. Enviar los correos 1 al 5 (el 6, SAG, ya no hace falta) y traer las respuestas.
3. Dar correo de contacto (variable CORREO_CONTACTO en sitio/index.html).
4. Revisar nombre en inapi.cl y nic.cl.
5. Decidir precio de la carpeta, conexión con Matriz Legal y abogado.

## Siguiente para Claude
- Cuando Pages esté activo: revisar que el sitio cargue.
- Con las respuestas de los correos: actualizar datos/tramites.csv (POR CONFIRMAR -> confirmado) y regenerar con `python3 sitio/generar_datos.py` y luego `python3 sitio/generar_paginas.py` (crea las 15 páginas para Google y sitemap.xml).
