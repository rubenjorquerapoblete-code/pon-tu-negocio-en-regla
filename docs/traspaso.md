# Traspaso a conversación nueva (17-12-2026)

Proyecto: "Pon tu negocio en regla" (Chile). Repositorio público: pon-tu-negocio-en-regla (desde 17-12; el antiguo abre-tu-negocio queda privado como respaldo). Leer CLAUDE.md y docs/para-aprobar.md.

## Hecho
- Etapa 0: fichas con fuente oficial (datos/), 3 comunas piloto (Santiago, Maipú, Puente Alto), 5 rubros, 6 correos listos (docs/correos.md).
- Nombre elegido: "Pon tu negocio en regla" (falta revisar INAPI y NIC.cl).
- Etapa 1: sitio en sitio/ (rubro + comuna -> pasos; imprimir PDF; casilla "ya lo hice"; privacidad). Ya está en main.
- Los 23 trámites de comuna tienen enlace oficial (no verificados desde el servidor, que los bloquea).

## Pendiente (lo hace el dueño)
1. Activar GitHub Pages en el repositorio nuevo pon-tu-negocio-en-regla: Configuración -> Pages -> Source: GitHub Actions. Se creó limpio el 17-12 para no exponer el Gmail del dueño (el antiguo era privado y tenía ese correo en su historia).
2. Enviar los 6 correos y traer las respuestas.
3. Dar correo de contacto (variable CORREO_CONTACTO en sitio/index.html).
4. Revisar nombre en inapi.cl y nic.cl.
5. Decidir precio de la carpeta, conexión con Matriz Legal y abogado.

## Siguiente para Claude
- Cuando Pages esté activo: revisar que el sitio cargue.
- Con las respuestas de los correos: actualizar datos/tramites.csv (POR CONFIRMAR -> confirmado) y regenerar con `python3 sitio/generar_datos.py` y luego `python3 sitio/generar_paginas.py` (crea las 15 páginas para Google y sitemap.xml).
