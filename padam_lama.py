#!/usr/bin/env python3
"""Padam post LAMA @sararaelebgul (Vitaliq/Kopi Lebgul/Sea Oil). Diminta user 2 Jan 2027.

Hanya ID dalam content/vitaliq/padam_lama.json boleh dipadam. Post kuih Raya dan
post manual tak ada dalam senarai tu. Had API 100 sehari, jadi 95 setiap run.
Guna: python padam_lama.py [--dry-run]
"""
import json, os, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

B = "https://graph.threads.net/v1.0/"
T = os.environ["THREADS_VITALIQ_ACCESS_TOKEN"].strip()
DRY = "--dry-run" in sys.argv
MAX = 95
IDS = set(json.loads((Path(__file__).parent / "content/vitaliq/padam_lama.json").read_text()))


def call(method, path, **q):
    q["access_token"] = T
    req = urllib.request.Request(B + path + "?" + urllib.parse.urlencode(q), method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"HTTP {e.code}: {e.read().decode(errors='replace').replace(T, '***')[:300]}") from None


if call("GET", "me", fields="username").get("username") != "sararaelebgul":
    sys.exit("Token bukan akaun sararaelebgul. Berhenti.")
posts, after = [], None
while True:
    q = {"fields": "id,timestamp,permalink,text", "limit": 100}
    if after:
        q["after"] = after
    r = call("GET", "me/threads", **q)
    posts += r.get("data", [])
    after = r.get("paging", {}).get("cursors", {}).get("after")
    if not after or not r.get("data"):
        break
todo = sorted((p for p in posts if p["id"] in IDS), key=lambda p: p["timestamp"])
print(f"Di profil: {len(posts)}. Post lama belum dipadam: {len(todo)}.")
if DRY:
    for p in posts:
        if p["id"] not in IDS:
            print("KEKAL", p["timestamp"][:16], p.get("permalink"), repr((p.get("text") or "")[:160]))
if not todo:
    sys.exit(0)
if "threads_delete" not in call("GET", "debug_token", input_token=T).get("data", {}).get("scopes", []):
    print("Token belum ada izin threads_delete. Tiada apa dipadam.")
    sys.exit(0)
if DRY:
    sys.exit(0)
done = 0
for p in todo[:MAX]:
    try:
        call("DELETE", p["id"])
    except RuntimeError as e:
        print("Berhenti:", e)
        break
    done += 1
    time.sleep(2)
print(f"Dipadam {done}. Baki {len(todo) - done}.")
sys.exit(0 if done else 1)
