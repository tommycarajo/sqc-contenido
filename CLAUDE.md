# Instrucciones para Claude — SQC

Antes de producir o publicar cualquier pieza:

1. Leer el manual de marca y línea editorial: https://claude.ai/artifact/VN4a1m8pGMPrUkm7N6sgJh
2. Revisar el tablero de contenidos (estado, verificación, métricas, aprendizajes): https://claude.ai/artifact/9bqsZPDtr8eJN4st4qpJBE

Reglas que no se negocian:

- Cada dato con al menos dos fuentes independientes, listadas en `casos/NNN/fuentes.md` y en el texto del posteo.
- Interpretaciones siempre atribuidas ("según X"). Nunca "falso" a secas.
- Imágenes: dominio público con licencia verificada en Wikimedia Commons (usar `motor/bajar_commons.py`, que muestra la licencia; anotarla en `fuentes.md`). Nada realista generado de personas reales.
- Identidad: escritorio de detective (corcho, hilo rojo, fichas a máquina, sellos rojos). Tipografías en `motor/fuentes-tipograficas/`.
- Nunca guardar tokens ni claves en este repositorio: van en los secretos de GitHub.

Producción de un caso: `motor/build_board.py` (tablero) → `motor/render.py` (Reel) → `motor/carousel.py` (carrusel). La voz (Piper `es_AR-daniela-high`) se descarga aparte y no se sube.

## Conexión con Instagram (verificada el 1/12/2026)
- Host de la API: `graph.facebook.com` (token de usuario del sistema, sin vencimiento). `graph.instagram.com` NO acepta este token.
- ID de la cuenta @segunquiencuente: `17841479937209687`.
- Token en el secreto de GitHub `INSTAGRAM_ACCESS_TOKEN`. Permisos: instagram_basic, instagram_content_publish, instagram_manage_comments, instagram_manage_insights, pages_read_engagement, pages_show_list.
- App de Meta: "SQC Publicador" (ID 2043104496378050), portfolio "Segun Quien Cuente", usuario del sistema "SQC Publicador Bot".

## Decisiones (2/12/2026)
- Bio (opción A): "Te contaron la historia argentina… ¿pero quién te la contó? 🗂 / Mitos, verdades y chismes con fuentes / Vos sacá tus conclusiones 👇". Nombre: "Según Quién Cuente | Historia argentina". Cuenta de empresa.
- Logo: sello estencil de aerosol (marca/sqc_logo_estencil.png) para cierres; perfil: fondo negro, SQC blanco, anillo rojo (marca/perfil_negro_2.jpg).
- Voces ElevenLabs rotando: Carlos Pro y Melanie (`motor/voz_eleven.py`, workflow "Voz del caso"). Tono informativo ("Caso N: ..."), no tono charla (descartado).
- Música: Pixabay, teatral (caso 001: "Opera of Masks and Oaths", djovan). Martín baja la pista; Claude no puede bajar de Pixabay sin Chrome.
- Emojis: pocos y con función (🗂 veredicto, 👇 comentarios, uno del tema).
- Historias: el día de cada posteo, 1–2 complementarias. Las de stickers las sube Martín a mano; Claude le recuerda unos minutos antes con archivo, hora y sticker. Las demás se publican por API (`publicar.json` con formato STORIES).
- Guiones futuros: apuntar a 35–45 s.

## Sección nueva: chequeo de actualidad (aprobada 2/12/2026, prueba de 4 semanas, 1 por semana)
- Una noticia contada por medios de distintas veredas + el documento original (Boletín Oficial, proyecto, INDEC, fallo).
- Veredicto en escala de tres, siempre con la prueba a la vista (qué lo afirma, qué lo pone en duda, qué lo niega): CONFIRMADO / AMBIGUO / NO SE SOSTIENE. Nunca "falso" sin mostrar el documento.
- Mismas reglas y misma dureza para cualquier gobierno o partido. Sin adjetivos ni opinión. No se acusa a personas: solo documentos y lo publicado, atribuido.
- Identidad visual propia, distinta de la de investigación histórica (tablero de detective). El sello SQC es el ancla común.
- Propuesta de temas (lista semanal): solo la afirmación atribuida + el documento primario a consultar (link al documento, nunca a una nota) + por qué importa. Sin veredictos ni "veredictos probables" y sin adelantar qué dice el documento: el veredicto sale recién después de leer el documento original. Los medios son la afirmación; el documento es la prueba.
- Estética de chequeos (aprobada 2/12/2026): "Expediente oficial" (marca/chequeo/bocetos_B.jpg, código en marca/chequeo/boceto.py). Papel rayado con membrete negro "SEGÚN QUIÉN CUENTE · CHEQUEO N.º NNN · FOJA n/N", artículo de ley "escaneado" subrayado en rojo, tipografías Old Standard + IBM Plex Mono + Anton. Veredictos en sellos: CONFIRMADO verde, AMBIGUO amarillo, NO SE SOSTIENE rojo. Cierre con "Guardalo" + sello SQC. El texto del posteo lleva aviso: "Es lo que dice la ley en general; ante un caso concreto, consultá con un abogado laboralista o tu gremio" (adaptar al tema).
- Chequeo #1 (lunes 7/12): Fondo de Asistencia Laboral / indemnizaciones. Abre con "lo que cambió y lo que no" (art. 51) porque es lo que más se pregunta la gente. Tema del gas (Lanús) descartado por Martín.
- Comentarios (Martín, 2/12/2026): responder TODO, siempre con respeto y sin generar más polémica. Política completa en comentarios/politica.md. Flujo: workflow "Comentarios de Instagram" (modo leer → comentarios/pendientes.json; escribir comentarios/respuestas.json; modo responder). Solo se ocultan spam, estafas y discurso de odio.
- Rutina de Martín: jueves elige tema de chequeo; viernes 18:00 aprueba el lote de la semana siguiente; 2 historias con sticker por semana a mano; lunes lee el reporte; una vez por mes baja música de Pixabay.
