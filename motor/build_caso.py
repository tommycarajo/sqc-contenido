"""Arma el tablero (board.jpg + layout.json) de un caso a partir de caso.json.
Ranuras: folder, painting (foto1), note1 (nota), mules (foto2 o ficha), chron (ficha2), kdka (ficha3), sticky (post-it)."""
import json
from PIL import Image, ImageDraw
import bb_base as B
from bb_base import font, shadowed_paste, polaroid, index_card, pin, string
C = json.load(open("caso.json", encoding="utf-8"))
def folder_label():
    w, h = 1500, 520
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 60, w, h], 18, fill=(214, 186, 128, 255)); d.rounded_rectangle([0, 0, 520, 120], 18, fill=(214, 186, 128, 255))
    d.text((60, 150), "EXPEDIENTE", fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 70))
    t = C["carpeta"]["titulo"]; size = 140
    while d.textlength(t, font=font("Anton-Regular.ttf", size)) > w - 120: size -= 6
    d.text((60, 235), t, fill=(25, 20, 15), font=font("Anton-Regular.ttf", size))
    d.text((60, 430), C["carpeta"]["sub"], fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 52))
    return c
board = B.cork().convert("RGBA"); L = {}
L["folder"] = shadowed_paste(board, folder_label(), 760, 260, 2)
f1 = C["foto1"]; L["painting"] = shadowed_paste(board, polaroid(f1["img"], f1.get("ancho", 1350), f1["pie"]), 240, 1000, -3)
n = C["nota"]; L["note1"] = shadowed_paste(board, index_card(n["lineas"], title=n["titulo"]), 1720, 2150, 4)
f2 = C.get("foto2")
if f2: L["mules"] = shadowed_paste(board, polaroid(f2["img"], f2.get("ancho", 950), f2["pie"]), 260, 2650, 3)
else:
    e = C["ficha_extra"]; L["mules"] = shadowed_paste(board, index_card(e["lineas"], title=e["titulo"], w=1150), 200, 2750, 3)
c2 = C["ficha2"]; L["chron"] = shadowed_paste(board, index_card(c2["lineas"], title=c2["titulo"]), 1500, 3050, -3)
c3 = C["ficha3"]; L["kdka"] = shadowed_paste(board, index_card(c3["lineas"], title=c3["titulo"], w=1000), 1650, 3950, 2)
def top(k, dx=0, dy=40): return (L[k][0] + dx, L[k][1] - L[k][3] // 2 + dy)
pins = {"folder": top("folder", -560, 70), "painting": top("painting", 500), "note1": top("note1", 0, 30),
        "mules": top("mules", -60), "chron": top("chron", 0, 30), "kdka": top("kdka", 0, 30)}
sticky = Image.new("RGBA", (640, 520), (247, 222, 92, 255))
ImageDraw.Draw(sticky).text((50, 90), C["postit"], fill=(30, 30, 30), font=font("PermanentMarker-Regular.ttf", 110))
L["sticky"] = shadowed_paste(board, sticky, 2150, 1250, 6)
for a, b in [("folder", "painting"), ("painting", "note1"), ("note1", "mules"), ("mules", "chron"), ("chron", "kdka")]: string(board, pins[a], pins[b])
for p in pins.values(): pin(board, *p)
board.convert("RGB").save("board.jpg", quality=92)
json.dump({"items": L, "pins": pins, "size": [B.W, B.H]}, open("layout.json", "w"))
board.convert("RGB").resize((600, 1000)).save("board_small.jpg")
