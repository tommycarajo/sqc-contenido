"""Genera la voz de un caso con ElevenLabs, línea por línea, con tiempos por carácter (para subtítulos exactos)."""
import json, os, sys, base64, urllib.request
KEY = os.environ["XI"]; CASO = os.environ["CASO"]; VOZ = os.environ["VOZ"]
VOCES = {"melanie": "bN1bDXgDIGX5lw0rtY2B", "carlos": "gBTPbHzRd0ZmV75Z5Zk4"}
vid = VOCES.get(VOZ.lower(), VOZ)
carpeta = f"casos/{CASO}"; out = f"{carpeta}/voz"; os.makedirs(out, exist_ok=True)
lineas = [l.strip() for l in open(f"{carpeta}/guion.txt", encoding="utf-8") if l.strip()]
for i, txt in enumerate(lineas, 1):
    prev = lineas[i - 2] if i > 1 else None; nxt = lineas[i] if i < len(lineas) else None
    body = {"text": txt, "model_id": "eleven_multilingual_v2", "language_code": "es",
            "voice_settings": {"stability": 0.4, "similarity_boost": 0.75, "style": 0.35, "speed": 1.0},
            "previous_text": prev, "next_text": nxt}
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{vid}/with-timestamps?output_format=mp3_44100_128",
                               data=json.dumps(body).encode(), headers={"xi-api-key": KEY, "Content-Type": "application/json"})
    try:
        d = json.load(urllib.request.urlopen(r, timeout=180))
    except urllib.error.HTTPError as e:
        print("ERROR", e.code, e.read().decode()[:500]); raise
    open(f"{out}/l{i}.mp3", "wb").write(base64.b64decode(d["audio_base64"]))
    json.dump(d["alignment"], open(f"{out}/l{i}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print("ok línea", i)
json.dump({"voz": VOZ, "voice_id": vid}, open(f"{out}/voz.json", "w"))
