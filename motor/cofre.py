"""Guarda as chaves do TikTok, que mudam a cada renovação (desde 01/12/2026 a anterior deixa de valer).

O repositório é público, então nada vai para a pasta estado/: o conteúdo é cifrado (chave derivada do
TIKTOK_CLIENT_SECRET) e fica num anexo de uma release em RASCUNHO, visível só para quem administra o repositório.
A gravação acontece na hora da troca, sem depender do fim da execução.
"""
from __future__ import annotations

import base64
import hashlib
import json
import os
import time

import requests

from .config import env

_API = "https://api.github.com"
_NOME = "cofre-tiktok"
_REPO = "ricardoromanini/robo-luz-sem-susto"


def _h(**extra) -> dict:
    return {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "Accept": "application/vnd.github+json", **extra}


def _url(caminho: str) -> str:
    return f"{_API}/repos/{os.environ.get('GITHUB_REPOSITORY', _REPO)}/{caminho}"


def _cifra():
    from cryptography.fernet import Fernet

    segredo = env("TIKTOK_CLIENT_SECRET", obrigatorio=True)
    return Fernet(base64.urlsafe_b64encode(hashlib.sha256(b"cofre-tiktok:" + segredo.encode()).digest()))


def _release(criar: bool) -> dict | None:
    r = requests.get(_url("releases"), params={"per_page": 100}, headers=_h(), timeout=30)
    r.raise_for_status()
    achada = next((x for x in r.json() if x["name"] == _NOME and x["draft"]), None)
    if achada or not criar:
        return achada
    r = requests.post(_url("releases"), headers=_h(), timeout=30, json={
        "tag_name": _NOME, "name": _NOME, "draft": True, "body": "Cofre cifrado do robô. Não publicar nem apagar."})
    r.raise_for_status()
    return r.json()


def _anexos(rel: dict, pagina_id: str) -> list[dict]:
    r = requests.get(_url(f"releases/{rel['id']}/assets"), params={"per_page": 100}, headers=_h(), timeout=30)
    r.raise_for_status()
    return sorted((a for a in r.json() if a["name"].startswith(pagina_id + ".") and a["state"] == "uploaded"),
                  key=lambda a: a["name"], reverse=True)


def ler(pagina_id: str) -> dict | None:
    rel = _release(criar=False)
    anexos = _anexos(rel, pagina_id) if rel else []
    if not anexos:
        return None
    r = requests.get(_url(f"releases/assets/{anexos[0]['id']}"), headers=_h(Accept="application/octet-stream"), timeout=60)
    r.raise_for_status()
    return json.loads(_cifra().decrypt(r.content))


def gravar(pagina_id: str, dados: dict) -> None:
    """Sobe a versão nova e só depois apaga as antigas: nunca fica sem nenhuma."""
    corpo = _cifra().encrypt(json.dumps(dados).encode())
    for tentativa in range(4):
        try:
            rel = _release(criar=True)
            antigos = _anexos(rel, pagina_id)
            r = requests.post(rel["upload_url"].split("{")[0], params={"name": f"{pagina_id}.{time.time_ns()}.bin"},
                              headers=_h(**{"Content-Type": "application/octet-stream"}), data=corpo, timeout=60)
            r.raise_for_status()
            break
        except requests.RequestException:
            if tentativa == 3:
                raise
            time.sleep(5 * (tentativa + 1))
    for a in antigos:
        requests.delete(_url(f"releases/assets/{a['id']}"), headers=_h(), timeout=30)
