"""Busca voces argentinas en la biblioteca de ElevenLabs y genera la misma frase con cada una."""
import json, os, urllib.request, urllib.parse
KEY = os.environ["XI"]; H = {"xi-api-key": KEY}
FRASE = os.environ.get("FRASE") or "El veintisiete de agosto de mil novecientos veinte, cuatro jóvenes transmitieron la ópera Parsifal, desde la azotea del Teatro Coliseo. Los llamaron los locos de la azotea."
N = int(os.environ.get("CANTIDAD", "4"))
def req(url, data=None, raw=False):
    r = urllib.request.Request(url, data=json.dumps(data).encode() if data is not None else None,
                               headers=dict(H, **({"Content-Type": "application/json"} if data is not None else {})),
                               method="POST" if data is not None else "GET")
    try:
        b = urllib.request.urlopen(r, timeout=120).read()
    except urllib.error.HTTPError as e:
        print("ERROR", e.code, e.read().decode()[:500]); raise
    return b if raw else json.loads(b)
q = urllib.parse.urlencode({"language": "es", "accent": "argentine", "page_size": 30, "sort": "usage_character_count_1y"})
voces = req(f"https://api.elevenlabs.io/v1/shared-voices?{q}").get("voices", [])
print(len(voces), "voces argentinas encontradas")
for v in voces[:15]:
    print("-", v["name"], "|", v.get("gender"), v.get("age"), v.get("use_case"), "|", v.get("descriptive"), "|", v["voice_id"])
try:
    mias = {v["name"]: v["voice_id"] for v in req("https://api.elevenlabs.io/v1/voices")["voices"]}
except Exception:
    mias = {}
os.makedirs("muestras/voces", exist_ok=True); hechas = []
ELEGIDAS = [x for x in os.environ.get("VOCES", "").split(",") if x]
if ELEGIDAS: voces = [v for v in voces if v["voice_id"] in ELEGIDAS]
def tts(vid):
    return req(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}?output_format=mp3_44100_128",
                {"text": FRASE, "model_id": "eleven_multilingual_v2",
                 "voice_settings": {"stability": 0.5, "similarity_boost": 0.75, "style": 0.2, "speed": 0.95}}, raw=True)
for v in voces[:N]:
    nombre = "SQC " + v["name"][:20]
    try:
        vid = mias.get(nombre, v["voice_id"]); audio = tts(vid)
    except Exception:
        vid = req(f"https://api.elevenlabs.io/v1/voices/add/{v['public_owner_id']}/{v['voice_id']}", {"new_name": nombre})["voice_id"]
        audio = tts(vid)
    archivo = f"muestras/voces/{len(hechas)+1}_{v['name'].split()[0].lower()}.mp3"
    open(archivo, "wb").write(audio)
    hechas.append({"archivo": archivo, "nombre": v["name"], "voice_id": vid, "genero": v.get("gender"), "edad": v.get("age"), "descripcion": v.get("description", "")[:200]})
    print("ok", archivo)
json.dump(hechas, open("muestras/voces/voces.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
