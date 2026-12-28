# Instrucciones para Claude — SQC

Antes de producir o publicar cualquier pieza:

1. Leer el manual de marca y línea editorial: https://claude.ai/artifact/VN4a1m8pGMPrUkm7N6sgJh
2. Revisar el tablero de contenidos (estado, verificación, métricas, aprendizajes): https://claude.ai/artifact/9bqsZPDtr8eJN4st4qpJBE

Reglas que no se negocian:

- TODAS LAS VERSIONES (Martín, 16/12/2026, tras el error del tango): si un tema tiene más de una versión entre historiadores o especialistas, la pieza las cuenta TODAS, cada una atribuida ("según X… / según Y…"), con el mismo peso y sin elegir ganadora. Solo si hay una única versión se publica esa. Antes de guionar, buscar explícitamente la versión contraria ("origen X discutido", "teoría alternativa"), anotarla en fuentes.md, y si no se encuentra, dejar escrito que se buscó. El tango (014) contó solo la versión afro de Rodríguez Molas y omitió la hispanista de Carlos Vega: eso NO se repite.

- SIEMPRE ARGENTINA (Martín, 27/12/2026, tras el Reel de los Inocentes que contaba solo Herodes y la Edad Media): cada pieza cuenta curiosidades y distintas versiones de un mismo tema que tenga que ver con Argentina y su cultura. Un tema universal (fechas, costumbres, comidas) entra SOLO por su costado argentino, que tiene que ser el centro de la pieza; lo universal va en una línea como contexto. Antes de guionar, preguntarse: ¿qué tiene que ver esto con Argentina? Si la respuesta es una sola frase al final, el enfoque está mal.

- Texto del posteo: máximo 2.200 caracteres (límite de Instagram; 021 falló por 2.429). Medir antes de commitear.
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

## Línea editorial (decisión de Martín, 6/12/2026)
- Se DESCARTA la sección de chequeo de actualidad. No se hace política actual ni chequeo de noticias/gobiernos.
- La cuenta se dedica a: historia, curiosidades, dilemas y versiones de cosas de Argentina, tanto históricas como actuales (sociedad, costumbres, lenguaje, ciencia), y también cultura argentina (música, tango y folklore, cine, literatura, comida, fútbol y deporte, fiestas y tradiciones, personajes populares), pero nunca política actual.
- El material del chequeo (marca/chequeo/, borrador del FAL) queda archivado y no se publica.
- Lunes vuelven a ser días de contenido normal. Formatos: Reels para relatos; carruseles para datos para guardar.
- Comentarios (Martín, 2/12/2026): responder TODO, siempre con respeto y sin generar más polémica. Política completa en comentarios/politica.md. Flujo: workflow "Comentarios de Instagram" (modo leer → comentarios/pendientes.json; escribir comentarios/respuestas.json; modo responder). Solo se ocultan spam, estafas y discurso de odio.
- Aprobación (Martín, 7/12/2026): las piezas del calendario ya aprobado se producen y publican sin que Martín las revise antes. Se le manda el link (y el video/texto para TikTok) una vez publicadas. Cualquier tema nuevo o cambio de tema sí se consulta.
- Historias (corregido 8/12, Martín reclamó que faltaban): CADA día de posteo, 1 historia por API (dato extra, 30 min después del posteo) y, 2 veces por semana, 1 historia interactiva (encuesta/quiz/pregunta) que sube Martín ~2 h antes del posteo. Claude le manda el archivo y el sticker 10 min antes. Se producen junto con el caso, en casos/NNN/historias/.
- Rutina de Martín: viernes 18:00 aprueba el lote de la semana siguiente; 2 historias con sticker por semana a mano; lunes lee el reporte; una vez por mes baja música de Pixabay.
- Formato animado (Martín, 9/12/2026): se suma la animación gráfica como formato a probar (prueba: casos/ideas/motion/). Según el tema, puede tener personajes. Personajes de personas reales: recortes animados de retratos de dominio público (Commons, licencia anotada) o ilustración plana/caricatura claramente no realista; nunca imágenes realistas generadas. 9/12: Martín aprobó el estilo y pidió personajes animados recreando las escenas (motor/anim_base.py + motor/titeres.py). Vucetich se publicó animado; Moreno (10/12) pasó de carrusel a Reel animado con personajes. Los personajes ilustrados se aclaran en el texto ("no son retratos reales").
- Reels de prueba (Martín, 12/12/2026): cada día de posteo se hacen DOS versiones del mismo tema (animado y tablero), misma hora: una al feed y la otra como reel de prueba (trial_params MANUAL; `"prueba": true` en publicar.json), alternando cuál va al feed. Por defecto no se toca nada después; solo si la de prueba gana claramente (retención, compartidos y guardados cada 100 de alcance) se le avisa a Martín para archivar la del feed y pasar la de prueba al feed desde la app (la API no lo permite). Primera prueba: radio animada (12/12) RECHAZADA: Instagram exige un mínimo de seguidores para reels de prueba (error 2207081); el plan queda en pausa hasta llegar al mínimo. Música: 4 pistas generadas en ElevenLabs (misterio, tango, folklore, curioso), pendientes de bajar.
- Pedido de seguir (Martín, 15/12/2026, porque no se ganan seguidores): TODAS las piezas cierran con "Seguinos para más casos como este" dicho por la misma voz (casos/_cta-carlos|_cta-melanie, `cta()` + `extra=` en anim_base.render), botón rojo SEGUINOS + @segunquiencuente en el cierre (`cierre(...)` lo trae por defecto) y una línea en el texto: "Seguinos en @segunquiencuente para más casos…". Además, cada 20 s aparece un cartelito tipo YouTube abajo a la izquierda (pop_seguir: entra con sonido, pasa a SIGUIENDO y se va en 3 s); sale solo en render (seguir_cada=20), nunca encima del cierre.
- Música (Martín, 21/12/2026: "la música muy alta, la gente se está molestando"): render mezcla la música relativa a la voz (nivel=0.16 ≈ 16 dB por debajo en pausas; ducking 0.75 al hablar). No subirla.
- Estilo v2 (Martín, 16/12/2026, aprobado: "ahí me gusta más"): los animados nuevos usan motor/titeres2.py (personajes vectoriales con volumen, sombras, ojos con brillo) y motor/escenarios.py (cielo, skyline, fachadas, calle, autos, palmeras, viñeta), con escenario completo de borde a borde, paralaje y títulos grandes con borde. Nada de fondo beige vacío. Primer caso: 016 Fangio.
