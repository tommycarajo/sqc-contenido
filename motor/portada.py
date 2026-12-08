"""Portada (carátula) de un caso para que se reconozca el tema en el feed.
Uso: python3 motor/portada.py casos/NNN-tema   (lee caso.json -> "portada")
"portada": {"img": "imagenes/x.jpg", "titulo": ["¿LA BIROME", "ES *ARGENTINA*?"], "foco": [0.5, 0.4]}
Las palabras entre *asteriscos* van en rojo. Sale 1080x1920; todo lo importante
queda dentro del recorte 3:4 de la grilla (y 240..1680) y lejos de los botones del Reel."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageOps, ImageFilter, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__))
FUENTES = [os.path.join(AQUI, "fuentes-tipograficas"), "/home/claude/reel/fonts"]
def fuente(nombre, tam):
    for d in FUENTES:
        p = os.path.join(d, nombre)
        if os.path.exists(p): return ImageFont.truetype(p, tam)
    raise FileNotFoundError(nombre)

W, H = 1080, 1920
ROJO, CREMA = (200, 30, 30), (244, 236, 220)

def portada(caso_dir):
    c = json.load(open(os.path.join(caso_dir, "caso.json")))
    p = c["portada"]
    im = Image.open(os.path.join(caso_dir, p["img"])).convert("RGB")
    fx, fy = p.get("foco", [0.5, 0.4])
    im = ImageOps.fit(im, (W, H), Image.LANCZOS, centering=(fx, fy))
    # Blanco y negro con tono sepia y algo de contraste
    g = ImageEnhance.Contrast(ImageOps.grayscale(im)).enhance(1.15)
    im = ImageOps.colorize(g, (20, 16, 12), (236, 224, 200))
    # Degradé oscuro abajo para el título
    grad = Image.new("L", (1, H))
    for y in range(H):
        t = max(0, (y - 600) / (H - 600))
        grad.putpixel((0, y), int(245 * min(1, t * 1.6) ** 0.9))
    negro = Image.new("RGB", (W, H), (10, 8, 6))
    im = Image.composite(negro, im, grad.resize((W, H)))
    d = ImageDraw.Draw(im)

    # Sello rojo "CASO N.º NNN" arriba, dentro del recorte 3:4
    sello = f"CASO N.º {int(c['numero']):03d}" if c.get("numero") else "CASO SQC"
    f = fuente("Anton-Regular.ttf", 64)
    tw = int(f.getlength(sello)); sw, sh = tw + 60, 110
    s = Image.new("RGBA", (sw, sh), (0, 0, 0, 0)); sd = ImageDraw.Draw(s)
    sd.rectangle([4, 4, sw - 4, sh - 4], outline=ROJO + (255,), width=7)
    sd.text((30, 14), sello, font=f, fill=ROJO + (255,))
    s = s.rotate(-4, expand=True, resample=Image.BICUBIC)
    im.paste(s, (70, 290), s)

    # Título: líneas grandes, palabras *rojas*
    lineas = p["titulo"]
    tam = p.get("tam", 150)
    f = fuente("Anton-Regular.ttf", tam)
    while max(f.getlength(l.replace("*", "")) for l in lineas) > W - 140:
        tam -= 6; f = fuente("Anton-Regular.ttf", tam)
    alto = int(tam * 1.08)
    y = 1600 - alto * len(lineas)
    for l in lineas:
        x = (W - f.getlength(l.replace("*", ""))) / 2
        rojo = False
        for i, trozo in enumerate(l.split("*")):
            if trozo:
                d.text((x + 4, y + 5), trozo, font=f, fill=(0, 0, 0))
                d.text((x, y), trozo, font=f, fill=ROJO if rojo else CREMA)
                x += f.getlength(trozo)
            rojo = not rojo
        y += alto

    # Logo SQC chico abajo a la derecha (dentro del 3:4)
    logo_p = os.path.join(AQUI, "..", "marca", "sqc_logo_estencil.png")
    if os.path.exists(logo_p):
        lg = Image.open(logo_p).convert("RGBA"); lg.thumbnail((150, 150))
        im.paste(lg, (W - lg.width - 60, 270), lg)

    out = os.path.join(caso_dir, "salida", "portada.jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, quality=92)
    # Vista de cómo se ve en la grilla (recorte 3:4)
    im.crop((0, 240, W, 1680)).resize((540, 720)).save(os.path.join(caso_dir, "salida", "portada_grilla.jpg"), quality=88)
    return out

if __name__ == "__main__":
    for d in sys.argv[1:]: print(portada(d))
