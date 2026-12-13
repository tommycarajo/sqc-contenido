"""Publica en Instagram los casos aprobados cuya hora ya llegó.
Lee casos/*/publicar.json. Usa graph.facebook.com y la subida reanudable (no necesita alojar el video)."""
import json, os, sys, time, glob, urllib.request, urllib.parse, datetime

API = "https://graph.facebook.com/v24.0"
TOKEN = os.environ["TOKEN"]; IG = os.environ["IG_ID"]
FORZAR = os.environ.get("FORZAR_CASO", "").strip()

def call(method, url, data=None, headers=None, body=None):
    if data is not None:
        data = dict(data, access_token=TOKEN)
        if method == "GET":
            url += "?" + urllib.parse.urlencode(data); payload = None
        else:
            payload = urllib.parse.urlencode(data).encode()
    else:
        payload = body
    req = urllib.request.Request(url, data=payload, method=method, headers=headers or {})
    try:
        return json.load(urllib.request.urlopen(req, timeout=300))
    except urllib.error.HTTPError as e:
        print("ERROR", e.code, e.read().decode()[:800]); raise

def publicar_reel(carpeta, cfg):
    texto = open(os.path.join(carpeta, cfg["texto"]), encoding="utf-8").read().strip()
    video = os.path.join(carpeta, cfg["video"]); size = os.path.getsize(video)
    repo = os.environ.get("GITHUB_REPOSITORY", "tommycarajo/sqc-contenido")
    vurl = f"https://raw.githubusercontent.com/{repo}/main/{carpeta}/{cfg['video']}"
    datos = {"media_type": "REELS", "video_url": vurl, "caption": texto,
             "share_to_feed": "true", "thumb_offset": str(cfg.get("thumb_offset_ms", 0))}
    if cfg.get("portada"):  # carátula propia para el feed
        datos["cover_url"] = f"https://raw.githubusercontent.com/{repo}/main/{carpeta}/{cfg['portada']}"
        datos.pop("thumb_offset")
    if cfg.get("prueba"):  # reel de prueba: se muestra primero a no seguidores
        datos["trial_params"] = json.dumps({"graduation_strategy": cfg.get("prueba_graduacion", "MANUAL")})
        datos.pop("share_to_feed", None)
    c = call("POST", f"{API}/{IG}/media", datos)
    cid = c["id"]; print("contenedor", cid, "desde", vurl)
    for _ in range(60):
        st = call("GET", f"{API}/{cid}", {"fields": "status_code,status"})
        print("estado", st.get("status_code"), st.get("status", ""))
        if st.get("status_code") == "FINISHED": break
        if st.get("status_code") in ("ERROR", "EXPIRED"): sys.exit("falló el procesamiento")
        time.sleep(10)
    else:
        sys.exit("tardó demasiado")
    pub = call("POST", f"{API}/{IG}/media_publish", {"creation_id": cid})
    info = call("GET", f"{API}/{pub['id']}", {"fields": "permalink,timestamp"})
    return pub["id"], info.get("permalink")

def esperar(cid):
    for _ in range(60):
        st = call("GET", f"{API}/{cid}", {"fields": "status_code"})
        if st.get("status_code") == "FINISHED": return
        if st.get("status_code") in ("ERROR", "EXPIRED"): sys.exit(f"falló: {st}")
        time.sleep(5)
    sys.exit("tardó demasiado")

def publicar_historia(carpeta, cfg):
    repo = os.environ.get("GITHUB_REPOSITORY", "tommycarajo/sqc-contenido")
    url = f"https://raw.githubusercontent.com/{repo}/main/{carpeta}/{cfg['imagen']}"
    c = call("POST", f"{API}/{IG}/media", {"media_type": "STORIES", "image_url": url})
    esperar(c["id"])
    pub = call("POST", f"{API}/{IG}/media_publish", {"creation_id": c["id"]})
    return pub["id"], None

def publicar_carrusel(carpeta, cfg):
    repo = os.environ.get("GITHUB_REPOSITORY", "tommycarajo/sqc-contenido")
    texto = open(os.path.join(carpeta, cfg["texto"]), encoding="utf-8").read().strip()
    hijos = []
    for img in cfg["imagenes"]:
        url = f"https://raw.githubusercontent.com/{repo}/main/{carpeta}/{img}"
        h = call("POST", f"{API}/{IG}/media", {"image_url": url, "is_carousel_item": "true"}); esperar(h["id"]); hijos.append(h["id"])
    c = call("POST", f"{API}/{IG}/media", {"media_type": "CAROUSEL", "children": ",".join(hijos), "caption": texto})
    esperar(c["id"])
    pub = call("POST", f"{API}/{IG}/media_publish", {"creation_id": c["id"]})
    info = call("GET", f"{API}/{pub['id']}", {"fields": "permalink"})
    return pub["id"], info.get("permalink")

ahora = datetime.datetime.now(datetime.timezone.utc)
hechos = 0
for f in sorted(glob.glob("casos/**/publicar.json", recursive=True)):
    carpeta = os.path.dirname(f); cfg = json.load(open(f, encoding="utf-8"))
    nombre = os.path.relpath(carpeta, "casos")
    if cfg.get("publicado"): continue
    if FORZAR and FORZAR != nombre: continue
    if not FORZAR:
        if not cfg.get("aprobado"): continue
        if datetime.datetime.fromisoformat(cfg["fecha_hora"]) > ahora: continue
    print("publicando", nombre, cfg["formato"])
    if cfg["formato"] == "REELS": mid, link = publicar_reel(carpeta, cfg)
    elif cfg["formato"] == "STORIES": mid, link = publicar_historia(carpeta, cfg)
    elif cfg["formato"] == "CAROUSEL": mid, link = publicar_carrusel(carpeta, cfg)
    else: print("formato no soportado todavía:", cfg["formato"]); continue
    cfg.update(publicado=True, media_id=mid, permalink=link, publicado_en=ahora.isoformat())
    json.dump(cfg, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("PUBLICADO", nombre, link); hechos += 1
print("listo,", hechos, "publicaciones")
