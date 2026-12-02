import json, re, subprocess, sys
src = sys.argv[1]; FR = []
lines = [l.strip() for l in open("script.txt", encoding="utf-8") if l.strip()]
for i in range(1, len(lines) + 1):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{src}/l{i}.mp3", "-ac", "1", "-ar", "22050", f"audio/l{i}.wav"], check=True)
    al = json.load(open(f"{src}/l{i}.json", encoding="utf-8"))
    ch, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
    txt = "".join(ch); fr = []
    for m in re.finditer(r"[^,.:?¿]*[¿]?[^,.:?]*[,.:?]*", txt):
        a, b = m.start(), m.end()
        seg = txt[a:b].strip()
        if not seg: continue
        a2 = a + (len(txt[a:b]) - len(txt[a:b].lstrip()))
        fr.append((round(st[a2], 3), round(en[b - 1], 3), seg))
    FR.append(fr); print(i, [f[2] for f in fr])
json.dump(FR, open("frases.json", "w", encoding="utf-8"), ensure_ascii=False)
