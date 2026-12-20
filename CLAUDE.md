# Pon tu negocio en regla — reglas para Claude

- Dueño: ingeniero en prevención de riesgos, no programa. Hablar en español simple, respuestas BREVES, pasos de clic (nunca comandos).
- Ahorrar uso: no lanzar investigaciones en paralelo ni tareas grandes sin preguntar y avisar el costo (poco/medio/mucho). Leer solo la parte necesaria de cada archivo.
- No inventar requisitos, plazos ni costos. Solo fuentes oficiales; lo dudoso va "POR CONFIRMAR". Es orientación, no asesoría legal.
- Dónde quedamos: ver docs/plan.md (etapas), datos/LEEME.md (fichas), datos/por-confirmar.md (dudas), docs/correos.md (correos enviados a instituciones).
- Comunas piloto: Santiago, Maipú, Puente Alto. Índice liviano del resto de la RM en datos/indice-rm.csv.
- Repositorio público: pon-tu-negocio-en-regla (el antiguo abre-tu-negocio queda privado como respaldo; no publicar desde ahí). El sitio se publica desde main. Guardar y subir cambios al terminar.
- Estado (04-12-2026): sitio en `sitio/` ya está en main. Lo que debe hacer/aprobar el dueño: `docs/pendientes.md`. Trabajar sin preguntar a cada paso; avisar solo lo importante.
- Avisar al dueño cuando la conversación sea muy larga y pedirle abrir una nueva (usar docs/traspaso.md).
- Índice de todos los proyectos: repositorio `mis-proyectos` (actualizar la fila de este proyecto al terminar).

## Memoria entre sesiones (dueño, 19-12-2026)

- Al iniciar cada sesión se cargan solos `docs/decisiones.md` (lo que el dueño ya respondió), el traspaso y la lista de pendientes del dueño. No volver a preguntar lo que ya está respondido ahí.
- Cada respuesta o decisión nueva del dueño se anota en `docs/decisiones.md` con fecha, en el mismo momento.
- Al terminar, un aviso automático pide actualizar el traspaso, los pendientes y la fila del proyecto en `mis-proyectos` si hubo cambios.
- El dueño solo hace lo que exige pagar, poner una contraseña o iniciar sesión. Todo lo demás lo hace Claude.
- **Guardar directo en `main`** (autorizado por el dueño, 19-12-2026): al terminar, Claude sube los cambios a `main` sin pedir Merge. Excepción: lo que se publica en un sitio público o llega a clientes espera la aprobación del dueño en una solicitud de cambio.

## Ver la pantalla y entender videos del dueño (20-12-2026)
- Si el dueño pide revisar algo de su pantalla o un video, no le pidas que lo describa ni lo copie: conecta la carpeta «Proyectos Claude» de su computador (él aprueba la conexión una vez por sesión) y usa las herramientas de `D:\Proyectos Claude\_herramientas` (guía en su `LEEME.md`):
  - `analizar_video.py`: pasa lo que se habla a texto en su idioma original, sin traducir, con la hora de cada frase, y saca imágenes del video.
  - `captura_pantalla.py`: toma una foto de la pantalla para analizarla.
- Si el computador no está conectado, dilo y pide que te envíe la captura o el video.

## Idioma (dueño, 20-12-2026)
- Responder **siempre en español**, en todos los proyectos: mensajes, resúmenes finales, preguntas y avisos.
