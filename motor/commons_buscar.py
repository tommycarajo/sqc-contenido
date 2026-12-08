"""Busca imágenes y videos en Wikimedia Commons y baja miniaturas de las de dominio público.
BUSQUEDAS: búsquedas separadas por '|'. ARCHIVOS: nombres de archivo exactos separados por '|'. DESTINO: carpeta.
Escribe DESTINO/candidatos.json con licencia, autor, fecha y archivo local."""
import json, os, sys, time, urllib.request, urllib.parse, re
UA = {"User-Agent": "SQCbot/0.2 (https://instagram.com/segunquiencuente; github.com/tommycarajo/sqc-contenido)"}
DEST = os.environ.get("DESTINO", "imagenes_buscadas"); os.makedirs(DEST, exist_ok=True)
def get(u, raw=False):
    for i in range(6):
        try:
            b = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()
            return b if raw else json.loads(b)
        except Exception as e:
            print("reintento", e); time.sleep(5 + i * 10)
    return None
PD = re.compile(r"(public domain|^PD|CC0|dominio p)", re.I)
def info(params):
    base = {"action": "query", "format": "json", "prop": "imageinfo", "iiprop": "url|size|mime|extmetadata", "iiurlwidth": int(os.environ.get("ANCHO") or 1280),
            "iiextmetadatafilter": "LicenseShortName|Artist|DateTimeOriginal|ImageDescription"}
    d = get("https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(dict(base, **params)))
    return list((d or {}).get("query", {}).get("pages", {}).values())
res = []
pages = []
for q in [x for x in os.environ.get("BUSQUEDAS", "").split("|") if x.strip()]:
    for p in info({"generator": "search", "gsrsearch": q, "gsrnamespace": 6, "gsrlimit": 12}): p["_q"] = q; pages.append(p)
    time.sleep(2)
names = [x for x in os.environ.get("ARCHIVOS", "").split("|") if x.strip()]
if names:
    for p in info({"titles": "|".join("File:" + n.replace("File:", "") for n in names)}): p["_q"] = "archivo"; pages.append(p)
for p in pages:
    if "imageinfo" not in p: continue
    ii = p["imageinfo"][0]; m = ii.get("extmetadata") or {}
    if not isinstance(m, dict): m = {}
    lic = m.get("LicenseShortName", {}).get("value", "")
    item = {"busqueda": p["_q"], "titulo": p["title"], "licencia": lic, "ancho": ii["width"], "alto": ii["height"],
            "autor": re.sub("<[^>]+>", "", m.get("Artist", {}).get("value", ""))[:120],
            "fecha": re.sub("<[^>]+>", "", m.get("DateTimeOriginal", {}).get("value", ""))[:40],
            "descripcion": re.sub("<[^>]+>", "", m.get("ImageDescription", {}).get("value", ""))[:200],
            "pagina": ii.get("descriptionurl"), "dominio_publico": bool(PD.search(lic)),
            "mime": ii.get("mime", ""), "bytes": ii.get("size", 0), "url_original": ii.get("url")}
    # Videos de dominio público: se baja el archivo original (máx. 300 MB)
    if item["dominio_publico"] and item["mime"].startswith("video") and item["bytes"] < 300e6:
        vn = re.sub(r"[^A-Za-z0-9._-]+", "_", p["title"].replace("File:", ""))[:90]
        b = get(ii["url"], raw=True)
        if b: open(os.path.join(DEST, vn), "wb").write(b); item["video_local"] = vn
    if item["dominio_publico"] and ii.get("thumburl"):
        fn = re.sub(r"[^A-Za-z0-9._-]+", "_", p["title"].replace("File:", ""))[:80]
        if not fn.lower().endswith((".jpg", ".jpeg", ".png")): fn += ".jpg"
        b = get(ii["thumburl"], raw=True)
        if b: open(os.path.join(DEST, fn), "wb").write(b); item["archivo_local"] = fn
        time.sleep(1)
    res.append(item)
json.dump(res, open(os.path.join(DEST, "candidatos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(len(res), "resultados,", sum(1 for r in res if r.get("archivo_local")), "bajados")
