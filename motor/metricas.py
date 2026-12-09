"""Captura las métricas de cada posteo publicado (Reels y carruseles) y de la cuenta.
Escribe metricas/posteos.csv (una fila por posteo, se reescribe) y metricas/cuenta.csv (una fila por día)."""
import csv, glob, json, os, urllib.request, urllib.parse, urllib.error, datetime
API = "https://graph.facebook.com/v24.0"
TOKEN = os.environ["TOKEN"]; IG = os.environ["IG_ID"]
def get(path, **q):
    q["access_token"] = TOKEN
    try:
        with urllib.request.urlopen(f"{API}/{path}?{urllib.parse.urlencode(q)}", timeout=60) as r: return json.load(r)
    except urllib.error.HTTPError as e:
        return {"error": json.loads(e.read() or b"{}").get("error", {})}
def insights(mid, metrics, **extra):
    out = {}
    for m in metrics:  # de a una, para que una métrica no disponible no tire abajo las otras
        r = get(f"{mid}/insights", metric=m, **extra)
        if "data" in r and r["data"]:
            d = r["data"][0]
            out[m] = d.get("values", [{}])[0].get("value", d.get("total_value", {}).get("value"))
        else:
            out[m] = ""
    return out
def no_seguidores(mid):
    r = get(f"{mid}/insights", metric="reach", breakdown="follow_type")
    try:
        for b in r["data"][0]["total_value"]["breakdowns"][0]["results"]:
            if b["dimension_values"][0].upper() in ("NON_FOLLOWER", "NON_FOLLOWERS"): return b["value"]
    except Exception: pass
    return ""
filas = []
for p in sorted(glob.glob("casos/*/publicar.json")):
    cfg = json.load(open(p))
    if not cfg.get("publicado") or not cfg.get("media_id"): continue
    mid = cfg["media_id"]; caso = os.path.basename(os.path.dirname(p))
    info = get(mid, fields="media_type,media_product_type,timestamp,like_count,comments_count,permalink")
    tipo = "Reel" if info.get("media_product_type") == "REELS" else ("Carrusel" if info.get("media_type") == "CAROUSEL_ALBUM" else info.get("media_type", ""))
    m = insights(mid, ["reach", "views", "saved", "shares", "total_interactions", "follows", "profile_visits", "ig_reels_avg_watch_time"])
    nf = no_seguidores(mid)
    ts = info.get("timestamp", "")
    try: local = (datetime.datetime.strptime(ts[:19], "%Y-%m-%dT%H:%M:%S") - datetime.timedelta(hours=3)).strftime("%Y-%m-%d %H:%M")
    except Exception: local = ts
    filas.append({"caso": caso, "publicado": local, "formato": tipo, "alcance": m["reach"], "alcance_no_seguidores": nf,
                  "reproducciones": m["views"], "me_gusta": info.get("like_count", ""), "comentarios": info.get("comments_count", ""),
                  "guardados": m["saved"], "compartidos": m["shares"], "seguidores_ganados": m["follows"],
                  "visitas_perfil": m["profile_visits"], "retencion_prom_s": round(m["ig_reels_avg_watch_time"] / 1000, 1) if m["ig_reels_avg_watch_time"] not in ("", None) else "",
                  "link": info.get("permalink", cfg.get("permalink", "")), "capturado": datetime.datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC")})
    print(caso, filas[-1])
os.makedirs("metricas", exist_ok=True)
if filas:
    with open("metricas/posteos.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(filas[0])); w.writeheader(); w.writerows(filas)
acc = get(IG, fields="followers_count,media_count")
hoy = (datetime.datetime.utcnow() - datetime.timedelta(hours=3)).strftime("%Y-%m-%d")
nuevo = not os.path.exists("metricas/cuenta.csv")
filas_c = list(csv.DictReader(open("metricas/cuenta.csv"))) if not nuevo else []
filas_c = [r for r in filas_c if r["fecha"] != hoy] + [{"fecha": hoy, "seguidores": acc.get("followers_count", ""), "posteos": acc.get("media_count", "")}]
with open("metricas/cuenta.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["fecha", "seguidores", "posteos"]); w.writeheader(); w.writerows(filas_c)
print("cuenta", filas_c[-1])
