# Plan: "Formaliza y abre tu negocio" (Chile)

> Documento de trabajo. Versión 1 — 24-11-2026.
> Regla de oro: **ningún requisito, plazo o costo entra al producto sin una fuente oficial anotada.** Lo que no esté confirmado se marca **"por confirmar"**.
> El producto entrega **orientación**, no asesoría legal.

---

## 1. Qué problema resolvemos

- En Chile hay **1.998.178 microemprendedores** y el **54,2 %** es informal (EME 2025, INE). *(Fuente indicada por el dueño del proyecto; guardar enlace exacto al informe del INE — por confirmar enlace.)*
- Formalizarse exige pasar por varias instituciones (municipalidad, SII, Seremi de Salud, SEC, SAG, etc.) y el orden importa: si se arrienda un local donde el rubro no está permitido, se pierde dinero.
- La persona no sabe **qué trámites le tocan, en qué orden, con qué papeles, cuánto cuestan ni cuánto demoran**.

## 2. Qué ofrece el producto

| Parte | Qué recibe la persona | Gratis o pagado |
|---|---|---|
| Lista básica | Elige rubro + comuna → lista ordenada de trámites, con documentos, costo y plazo (o "por confirmar") y enlace a la fuente oficial | **Gratis** |
| "Antes de arrendar" | Lista de lo que debe revisar del local antes de firmar (uso de suelo/zonificación, recepción final, si sirve para su rubro) | **Gratis** |
| Carpeta lista | Carpeta personalizada (PDF) con formularios, lista de chequeo, orden de pasos y espacio para guardar comprobantes | **Pagado** |
| Seguimiento | Recordatorios de plazos, renovaciones (ej. pago semestral de patente) y avisos cuando cambie una norma | **Pagado** |
| Puente a Matriz Legal | Una vez abierto el negocio, pasa a Matriz Legal para cumplir las normas que le aplican | Por definir |

Aviso fijo en todas las pantallas: *"Esta información es orientación general basada en fuentes oficiales. No reemplaza la asesoría de un abogado ni la respuesta de la institución. Confirma siempre en la fuente."*

## 3. Trámites que cubriremos (catálogo inicial)

Cada trámite se guardará como una "ficha" con: nombre, institución, a quién aplica, documentos, costo, plazo, enlace oficial, fecha de última revisión y estado (**confirmado** / **por confirmar**).

| # | Trámite | Institución | Norma de referencia (verificar en LeyChile) |
|---|---|---|---|
| 1 | Revisar zonificación / uso de suelo del local (Certificado de Informaciones Previas u otro que pida la comuna) | Dirección de Obras Municipales (DOM) | Ley General de Urbanismo y Construcciones y su Ordenanza; Plan Regulador Comunal — *por confirmar qué certificado pide cada comuna* |
| 2 | Inicio de actividades | SII | Código Tributario — *por confirmar requisitos actuales en sii.cl* |
| 3 | Constituir empresa (si no es persona natural) | Registro de Empresas y Sociedades ("Tu Empresa en un Día") | Ley 20.659 — *por confirmar* |
| 4 | Autorización sanitaria (alimentos y otros rubros) | Seremi de Salud | Código Sanitario; Reglamento Sanitario de los Alimentos (DS 977) — *por confirmar* |
| 5 | Patente municipal (comercial, industrial, profesional) | Municipalidad | Ley de Rentas Municipales (DL 3.063) y ordenanza local — *por confirmar* |
| 6 | Patente de alcoholes | Municipalidad (con acuerdo del Concejo) | Ley 19.925 — *por confirmar* |
| 7 | Instalaciones eléctricas / gas (declaraciones ante SEC) | SEC | Normativa SEC vigente — *por confirmar qué rubros lo necesitan* |
| 8 | Registros o autorizaciones SAG (productos agrícolas, pecuarios, alimentos para animales, etc.) | SAG | Normativa SAG según producto — *por confirmar* |
| 9 | Microempresa familiar (trabajar desde la casa) | Municipalidad | Ley 19.749 — *por confirmar* |
| 10 | Otros según rubro (publicidad, residuos, etc.) | Varios | Se agregan solo con fuente |

**Importante:** los costos de patente y derechos municipales cambian por comuna y por año. Se leen de la **ordenanza local vigente** de cada comuna, nunca se suponen.

## 4. Vigilar la Ley 21.770

**Corrección tras la investigación (24-11-2026):** la Ley 21.770 (publicada el 29-09-2025) es la **Ley Marco de Autorizaciones Sectoriales**. Crea el sistema digital **SUPER** para permisos sectoriales, a cargo de la Oficina de Autorizaciones Sectoriales e Inversión. Está pensada para proyectos de inversión, **no es una ventanilla única de patentes municipales**.
- Aplicación gradual (DFL 2/2025, modificado por DFL 1/2026): municipalidades y Seremi de Salud están en el Grupo B. Fechas actualizadas: *por confirmar*.
- Nos interesa directamente porque agrega al Código Sanitario una **declaración jurada para actividades de bajo riesgo** (art. 7 bis), que podría simplificar la autorización sanitaria de algunos negocios. Falta el reglamento que diga qué negocios califican.
- Tarea: revisión mensual del Diario Oficial y de la Oficina de Autorizaciones Sectoriales. Detalle en `datos/investigacion/nacional.md` §10.
- La cifra EME 2025 (1.998.178 microemprendedores, 54,2 % informales) quedó **confirmada** con el INE (10-12-2025).

## 5. Plan por etapas

### Etapa 0 — Base (2–3 semanas) — *primera ronda hecha el 24-11-2026: ver `datos/`*
- Definir comunas y rubros piloto (ver sección 6 y 7).
- Reunir fuentes oficiales de cada comuna: ordenanza de derechos/patentes, plan regulador, páginas de trámites, contacto de la DOM y de rentas.
- Armar planilla de fichas (Google Sheets) con columnas: trámite, comuna, rubro, documentos, costo, plazo, fuente (enlace), fecha de revisión, estado.
- Redactar aviso legal y términos de uso (idealmente revisados por un abogado).
- **Resultado:** planilla con todas las fichas del piloto, cada dato con fuente o marcado "por confirmar".

### Etapa 1 — Lista gratis (4–6 semanas)
- Página web simple: elegir rubro + comuna → ver lista ordenada.
- Cada paso muestra: qué es, dónde se hace, documentos, costo, plazo, enlace oficial y etiqueta "confirmado / por confirmar".
- Sección "Antes de arrendar, revisa si el local sirve".
- Botón "¿Encontraste un error?" para recibir correcciones.
- **Resultado:** sitio público funcionando para las comunas piloto.

### Etapa 2 — Validar con personas reales (en paralelo a la etapa 1)
- Probar con 10–20 emprendedores de las comunas piloto (ferias, juntas de vecinos, centros de negocios Sercotec, oficinas de fomento productivo municipal).
- Llamar o visitar la municipalidad para confirmar datos "por confirmar".
- Medir: ¿entendieron el orden? ¿les sirvió? ¿pagarían por la carpeta?

### Etapa 3 — Carpeta pagada + seguimiento (6–8 semanas)
- Generar carpeta PDF personalizada.
- Cuenta de usuario con sus trámites marcados (hecho / pendiente) y fechas.
- Recordatorios por correo (y luego WhatsApp) de plazos y renovaciones.
- Medio de pago chileno (por elegir).
- **Resultado:** primeros clientes pagando.

### Etapa 4 — Conexión con Matriz Legal
- Cuando la persona marca "negocio abierto", se le ofrece pasar a Matriz Legal con sus datos (rubro, comuna, tamaño) ya cargados, con su permiso.
- Definir qué datos se comparten y cómo (revisar el repositorio `matriz-legal` cuando lleguemos a esta etapa).

### Etapa 5 — Crecer de a poco
- Agregar comunas de a una o de a dos, solo cuando sus fichas estén completas.
- Agregar rubros según lo que más pidan los usuarios.
- Revisión periódica de cada ficha (sugerido: cada 6 meses o cuando cambie la ordenanza).

## 6. Propuesta de comunas para partir

**Recomendación: partir con 3 comunas**, para aprender sin ahogarse.

Criterios para elegir:
1. Muchos microemprendedores (verificar con datos INE/Censo — *por confirmar*).
2. Ordenanzas y trámites publicados en internet (más fácil de verificar).
3. Que tú puedas ir en persona o tengas contactos (municipalidad, cámara de comercio, ferias).
4. Mezcla de perfiles: una comuna céntrica/comercial y una residencial grande con mucho negocio de barrio.

Propuesta (a confirmar contigo):

| Opción | Comunas | Por qué |
|---|---|---|
| A — Región Metropolitana | **Santiago, Maipú y Puente Alto** | Santiago concentra comercio y locales arrendados; Maipú y Puente Alto son comunas muy pobladas con mucho negocio de barrio y trabajo desde la casa. *Cifras de población y empresas: por confirmar.* |
| B — Tu zona | Tu comuna + 2 vecinas | Puedes validar en persona y usar tus contactos. Es la opción más realista si no vives en Santiago. |
| C — Mixta | 1 comuna de la RM + 2 de tu región | Prueba si el modelo funciona dentro y fuera de Santiago. |

Mi recomendación: **opción B si vives fuera de Santiago; opción A si vives en la RM.** Lo más importante es poder confirmar los datos directamente con la municipalidad.

## 7. Propuesta de rubros para partir

Pocos rubros, pero que cubran los trámites más distintos:

1. **Almacén / minimarket** (patente comercial; si vende alcohol, patente de alcoholes).
2. **Venta de comida preparada / amasandería** (autorización sanitaria).
3. **Peluquería / estética** (local de servicios).
4. **Trabajo desde la casa** (microempresa familiar).
5. **Taller (mecánico o de oficio)** (zonificación más exigente; posible SEC).

*Qué trámite aplica a cada rubro se confirmará con fuente; esta lista solo define el alcance del piloto.*

## 8. Reglas de contenido

- Solo fuentes oficiales: leychile.cl, diariooficial.interior.gob.cl, sii.cl, sitios .gob.cl de cada institución, y sitio oficial de cada municipalidad.
- Cada dato guarda: enlace, fecha en que se revisó y quién lo revisó.
- Si dos fuentes oficiales no coinciden, se marca **"por confirmar"** y se pregunta a la institución.
- Nunca se promete que un trámite saldrá aprobado.
- Se distingue claramente "obligatorio según la norma" de "recomendado".

## 9. Riesgos y cómo los manejamos

| Riesgo | Cómo lo manejamos |
|---|---|
| Datos desactualizados (costos, ordenanzas) | Fecha de revisión visible en cada ficha; revisión periódica; botón de reporte de errores |
| Que se interprete como asesoría legal | Aviso legal visible; términos de uso; lenguaje de orientación |
| La ventanilla digital del Estado nos haga menos necesarios | Enfocarnos en orden, "antes de arrendar", seguimiento y puente a Matriz Legal |
| Cada comuna funciona distinto | Partir con pocas comunas y confirmar en persona |
| Datos personales de usuarios | Pedir solo lo necesario; cumplir la ley de protección de datos personales vigente (*por confirmar requisitos*) |

## 10. Decisiones

### Tomadas (24-11-2026)
- **Comunas piloto:** Santiago, Maipú y Puente Alto (opción A, Región Metropolitana).
- **Rubros piloto:** los 5 propuestos (almacén/minimarket, comida preparada/amasandería, peluquería/estética, trabajo desde la casa, taller).
- **Versión 1:** sitio web simple; el dueño del proyecto revisa y aprueba.
- **Revisión legal:** sin abogado por ahora → aviso legal y términos quedan marcados **"pendiente de revisión legal"** hasta que un abogado los revise.

### Pendientes
1. Precio aproximado de la carpeta pagada y forma de cobro (pago único vs. suscripción por el seguimiento).
2. ¿Matriz Legal ya tiene usuarios/cuentas? (para planear cómo se conectan).
