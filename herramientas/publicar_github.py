#!/usr/bin/env python3
"""Publica el álbum de presentaciones en GitHub por Git Data API.
Crea el repo público PabloArboledai/discoveryweb-presentaciones si no existe
(público porque DiscoveryWeb lo consulta desde el navegador sin token; sin secretos)
y sube todos los archivos del repo local en un commit sobre main, sin force.
Credencial: conector custom.github-token; nunca token en código/argumentos/logs.
Uso: python3 herramientas/publicar_github.py
"""
import base64, json, os, sys, urllib.error, urllib.request

sys.path.insert(0, "/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request, read_json_response

ALLOWED = ["api.github.com", "uploads.github.com"]
API = "https://api.github.com"
OWNER, REPO, BRANCH = "PabloArboledai", "discoveryweb-presentaciones", "main"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *a):
        raise RuntimeError("redirect refused")


def call(method, path, payload=None):
    data = json.dumps(payload).encode() if payload is not None else None
    req = urllib.request.Request(API + path, data=data, method=method)
    req.add_header("Accept", "application/vnd.github+json")
    req.add_header("X-GitHub-Api-Version", "2022-11-28")
    req.add_header("User-Agent", "ricardito-presentaciones")
    if data:
        req.add_header("Content-Type", "application/json")
    add_surrogate_to_request(req, "custom.github-token", allowed_hosts=ALLOWED)
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=60) as r:
            return r.status, read_json_response(r)
    except urllib.error.HTTPError as e:
        try:
            return e.code, read_json_response(e)
        except Exception:
            return e.code, {"message": "unreadable"}


def main():
    status, repo = call("GET", f"/repos/{OWNER}/{REPO}")
    if status == 404:
        status, repo = call("POST", "/user/repos", {
            "name": REPO, "private": False, "auto_init": True,
            "description": "DiscoveryWeb — álbum de presentaciones en imágenes, consultado desde la sección Presentaciones"})
        print(json.dumps({"crear_repo": status, "full_name": repo.get("full_name"),
                          "message": repo.get("message")}))
        if status != 201:
            return 1
    elif status != 200:
        print(json.dumps({"paso": "repo", "status": status, "message": repo.get("message")}))
        return 1

    status, ref = call("GET", f"/repos/{OWNER}/{REPO}/git/ref/heads/{BRANCH}")
    if status != 200:
        print(json.dumps({"paso": "ref", "status": status, "message": ref.get("message")})); return 1
    head = ref["object"]["sha"]
    status, commit = call("GET", f"/repos/{OWNER}/{REPO}/git/commits/{head}")
    base_tree = commit["tree"]["sha"]

    paths = []
    for dirpath, dirs, files in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in (".git", "__pycache__")]
        for f in sorted(files):
            paths.append(os.path.relpath(os.path.join(dirpath, f), ROOT))
    entries = []
    for rel in sorted(paths):
        with open(os.path.join(ROOT, rel), "rb") as fh:
            content = fh.read()
        status, blob = call("POST", f"/repos/{OWNER}/{REPO}/git/blobs",
                            {"content": base64.b64encode(content).decode(), "encoding": "base64"})
        if status != 201:
            print(json.dumps({"paso": "blob", "path": rel, "status": status,
                              "message": blob.get("message")})); return 1
        entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": blob["sha"]})
    print(json.dumps({"blobs": len(entries)}))

    status, tree = call("POST", f"/repos/{OWNER}/{REPO}/git/trees",
                        {"base_tree": base_tree, "tree": entries})
    if status != 201:
        print(json.dumps({"paso": "tree", "status": status, "message": tree.get("message")})); return 1
    status, new = call("POST", f"/repos/{OWNER}/{REPO}/git/commits", {
        "message": "presentaciones: álbum de imágenes DiscoveryWeb (6 libros, 60 imágenes)\n\n"
                   "Portadas y diapositivas JPG 1920x1080 por modo, manifest.json, visor "
                   "index.html pantalla completa, PresentacionesSection.jsx para la barra "
                   "izquierda de DiscoveryWeb y generador regenerable. Bocetos etiquetados, "
                   "no evidencia. Sin secretos.",
        "tree": tree["sha"], "parents": [head]})
    if status != 201:
        print(json.dumps({"paso": "commit", "status": status, "message": new.get("message")})); return 1
    status, upd = call("PATCH", f"/repos/{OWNER}/{REPO}/git/refs/heads/{BRANCH}",
                       {"sha": new["sha"], "force": False})
    print(json.dumps({"status": status, "repo": f"{OWNER}/{REPO}", "branch": BRANCH,
                      "previous_head": head, "new_head": new["sha"], "files": len(entries)}, indent=2))
    return 0 if status == 200 else 1


if __name__ == "__main__":
    raise SystemExit(main())
