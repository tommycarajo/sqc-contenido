import json, random
from PIL import Image, ImageDraw
import bb_base as B
from bb_base import font, shadowed_paste, polaroid, index_card, pin, string

def folder_label():
    w, h = 1500, 520
    c = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
    d.rounded_rectangle([0, 60, w, h], 18, fill=(214, 186, 128, 255))
    d.rounded_rectangle([0, 0, 520, 120], 18, fill=(214, 186, 128, 255))
    d.text((60, 150), "EXPEDIENTE", fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 70))
    d.text((60, 235), "¿LA PRIMERA RADIO?", fill=(25, 20, 15), font=font("Anton-Regular.ttf", 140))
    d.text((60, 430), "Buenos Aires · Teatro Coliseo · 1920", fill=(70, 50, 30), font=font("SpecialElite-Regular.ttf", 52))
    return c

board = B.cork().convert("RGBA")
L = {}
L["folder"] = shadowed_paste(board, folder_label(), 760, 260, 2)
L["painting"] = shadowed_paste(board, polaroid("img/radio/locos.jpg", 1350, "Los locos de la azotea"), 240, 1000, -3)
L["note1"] = shadowed_paste(board, index_card(["27 de agosto de 1920.", "Azotea del Coliseo.", "Ópera: Parsifal."], title="NOTA"), 1720, 2150, 4)
L["mules"] = shadowed_paste(board, polaroid("img/radio/melba.jpg", 950, "Nellie Melba"), 260, 2650, 3)
L["chron"] = shadowed_paste(board, index_card(["Nov. 1919: La Haya,", "emisiones de PCGG.", "15/6/1920: Melba", "canta desde Inglaterra."], title="ANTES"), 1500, 3050, -3)
L["kdka"] = shadowed_paste(board, index_card(["2/11/1920: KDKA,", "Pittsburgh, EE. UU."], title="DESPUÉS", w=1000), 1650, 3950, 2)
def top(k, dx=0, dy=40): return (L[k][0] + dx, L[k][1] - L[k][3] // 2 + dy)
pins = {"folder": top("folder", -560, 70), "painting": top("painting", 500), "note1": top("note1", 0, 30),
        "mules": top("mules", -60), "chron": top("chron", 0, 30), "kdka": top("kdka", 0, 30)}
sticky = Image.new("RGBA", (640, 520), (247, 222, 92, 255))
ImageDraw.Draw(sticky).text((50, 90), "¿y los\notros?", fill=(30, 30, 30), font=font("PermanentMarker-Regular.ttf", 110))
L["sticky"] = shadowed_paste(board, sticky, 2150, 1250, 6)
for a, b in [("folder", "painting"), ("painting", "note1"), ("note1", "mules"), ("mules", "chron"), ("chron", "kdka")]:
    string(board, pins[a], pins[b])
for p in pins.values(): pin(board, *p)
board.convert("RGB").save("board.jpg", quality=92)
json.dump({"items": L, "pins": pins, "size": [B.W, B.H]}, open("layout.json", "w"))
board.convert("RGB").resize((600, 1000)).save("/tmp/board_small.jpg")
print(L)
