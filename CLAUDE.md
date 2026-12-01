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
