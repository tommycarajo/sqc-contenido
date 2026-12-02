"""Comentarios de Instagram.
MODO=leer: baja comentarios sin respuesta de la cuenta y los guarda en comentarios/pendientes.json
MODO=responder: lee comentarios/respuestas.json ([{"id":..., "accion":"responder"|"ocultar", "texto":...}]),
   ejecuta y registra en comentarios/historial.jsonl; luego vacía respuestas.json."""
import json, os, sys, urllib.request, urllib.parse, datetime
API = "https://graph.facebook.com/v24.0"; T = os.environ["TOKEN"]; IG = os.environ["IG_ID"]; MODO = os.environ.get("MODO", "leer")
def call(method, path, params):
    params = dict(params, access_token=T); data = None; url = f"{API}/{path}"
    if method == "GET": url += "?" + urllib.parse.urlencode(params)
    else: data = urllib.parse.urlencode(params).encode()
    try: return json.load(urllib.request.urlopen(urllib.request.Request(url, data=data, method=method), timeout=60))
    except urllib.error.HTTPError as e: print("ERROR", e.code, e.read().decode()[:400]); raise
ahora = datetime.datetime.now(datetime.timezone.utc).isoformat()
if MODO == "leer":
    yo = call("GET", IG, {"fields": "username"})["username"]
    medias = call("GET", f"{IG}/media", {"fields": "id,caption,permalink,timestamp", "limit": 30}).get("data", [])
    pend = []
    for m in medias:
        cs = call("GET", f"{m['id']}/comments", {"fields": "id,text,username,timestamp,hidden,replies{username,text}", "limit": 100}).get("data", [])
        for c in cs:
            if c.get("username") == yo or c.get("hidden"): continue
            if any(r.get("username") == yo for r in c.get("replies", {}).get("data", [])): continue
            pend.append({"id": c["id"], "usuario": c.get("username"), "texto": c.get("text"), "fecha": c.get("timestamp"),
                         "posteo": (m.get("caption") or "")[:120], "link": m.get("permalink")})
    json.dump({"actualizado": ahora, "pendientes": pend}, open("comentarios/pendientes.json", "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(len(pend), "comentarios sin responder")
else:
    resp = json.load(open("comentarios/respuestas.json", encoding="utf-8")) if os.path.exists("comentarios/respuestas.json") else []
    with open("comentarios/historial.jsonl", "a", encoding="utf-8") as h:
        for r in resp:
            if r["accion"] == "responder": out = call("POST", f"{r['id']}/replies", {"message": r["texto"]})
            elif r["accion"] == "ocultar": out = call("POST", r["id"], {"hide": "true"})
            else: continue
            h.write(json.dumps(dict(r, resultado=out, fecha=ahora), ensure_ascii=False) + "\n"); print("ok", r["accion"], r["id"])
    json.dump([], open("comentarios/respuestas.json", "w"))
