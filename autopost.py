#!/usr/bin/env python3
"""
Auto post ke Instagram & Threads guna API rasmi Meta.

Cara kerja:
  1. Baca content/posts.json (senarai post + masa siar).
  2. Untuk setiap post yang dah sampai masa dan belum disiarkan,
     siarkan ke platform yang dipilih (instagram / threads).
  3. Rekod hasil dalam state/posted.json supaya tak post dua kali.

Tiada library luar diperlukan (Python 3.9+ sahaja).

Environment variables (letak dalam GitHub Secrets):
  IG_USER_ID          ID akaun Instagram Business/Creator
  IG_ACCESS_TOKEN     Long-lived token (Facebook Graph API)
  THREADS_USER_ID     ID akaun Threads
  THREADS_ACCESS_TOKEN  Long-lived token Threads API
  IMAGE_BASE_URL      (pilihan) URL awam untuk folder content/images,
                      cth https://raw.githubusercontent.com/<user>/<repo>/main/content/images
  THREADS_VITALIQ_ACCESS_TOKEN  Token Threads akaun kedua (Vitaliq).
  THREADS_VITALIQ_USER_ID       (pilihan) ID akaun Threads Vitaliq, default "me".
  THREADS_FARZ_ACCESS_TOKEN     Token Threads akaun ketiga (@farzglobal).
  THREADS_FARZ_USER_ID          (pilihan) ID akaun Threads FARZ, default "me".

Akaun kedua (Vitaliq) ada fail sendiri: content/vitaliq/posts.json,
content/vitaliq/info.json (harga, link order) dan content/vitaliq/images/.
Akaun FARZ (@farzglobal) sama: content/farz/posts.json, info.json, images/.

Guna:
  python autopost.py            # siar post yang dah sampai masa
  python autopost.py --dry-run  # tengok apa yang akan disiar, tanpa post
"""
import argparse
import json
import re
import os
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent
POSTS_FILE = ROOT / "content" / "posts.json"
STATE_FILE = ROOT / "state" / "posted.json"
# Platform yang dihentikan sementara (post dia tak disiar sampai dibuang dari senarai ni)
PAUSED_PLATFORMS = {"instagram"}
# Platform yang siar teks sahaja (gambar dalam posts.json diabaikan). User minta 15 Dis 2026.
TEXT_ONLY_PLATFORMS = {"threads"}

GRAPH_VERSION = os.getenv("GRAPH_VERSION", "v23.0")
# graph.facebook.com (Facebook Login) atau graph.instagram.com (Instagram Login)
IG_API_HOST = os.getenv("IG_API_HOST", "graph.facebook.com")
FB_GRAPH = f"https://{IG_API_HOST}/{GRAPH_VERSION}"
THREADS_GRAPH = "https://graph.threads.net/v1.0"

# Akaun Threads tambahan. Setiap satu ada fail post, gambar dan token sendiri.
VITALIQ_DIR = ROOT / "content" / "vitaliq"
EXTRA_ACCOUNTS = [
    {
        "name": "vitaliq",
        "posts": VITALIQ_DIR / "posts.json",
        "info": VITALIQ_DIR / "info.json",
        "images_dir": VITALIQ_DIR / "images",
        "images_url_path": "content/vitaliq/images",
        "token_env": "THREADS_VITALIQ_ACCESS_TOKEN",
        "user_env": "THREADS_VITALIQ_USER_ID",
        # Gambar tak ada lagi? Post teks sahaja supaya jadual tak tersangkut.
        "image_optional": True,
        # Post yang terlepas lebih dari ni (jam) tak disiar, supaya tak keluar serentak.
        "max_late_hours": 6,
        # Putaran harian tanpa tarikh tamat: setiap slot ambil post seterusnya dari pool.
        "pool": VITALIQ_DIR / "pool.json",
        "pool_start": "2026-11-30",
        "pool_slots": {
            "07:00": "pagi",
            "07:15": "video_vitaliq",
            "08:10": "video_kopi",
            "08:30": "pagi",
            "09:05": "video_seaoil",
            "10:00": "siang",
            "10:05": "video_vitaliq",
            "11:00": "video_kopi",
            "11:30": "siang",
            "11:55": "video_seaoil",
            "12:50": "video_vitaliq",
            "13:00": "siang",
            "13:45": "video_kopi",
            "14:30": "siang",
            "14:40": "video_seaoil",
            "15:35": "video_vitaliq",
            "16:00": "siang",
            "16:30": "video_kopi",
            "17:25": "video_seaoil",
            "18:00": "siang",
            "18:20": "video_vitaliq",
            "19:15": "video_kopi",
            "20:10": "video_seaoil",
            "20:30": "malam",
            "21:05": "video_vitaliq",
            "22:00": "malam",
            "22:05": "video_kopi",
            "23:00": "video_seaoil",
        },
    },
    {
        "name": "farz",
        "posts": ROOT / "content" / "farz" / "posts.json",
        "info": ROOT / "content" / "farz" / "info.json",
        "images_dir": ROOT / "content" / "farz" / "images",
        "images_url_path": "content/farz/images",
        "token_env": "THREADS_FARZ_ACCESS_TOKEN",
        "user_env": "THREADS_FARZ_USER_ID",
        "image_optional": True,
        "max_late_hours": 6,
        "text_only": True,  # user minta 15 Dis 2026: tiada post gambar
    },
]

THREADS_MAX_CHARS = 500
IG_MAX_CHARS = 2200


# ---------------------------------------------------------------- HTTP utils
def http(method, url, params=None):
    data = None
    if params:
        encoded = urllib.parse.urlencode(params)
        if method == "GET":
            url = f"{url}?{encoded}"
        else:
            data = encoded.encode()
    req = urllib.request.Request(url, data=data, method=method)
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            return json.loads(resp.read().decode())
    except urllib.error.HTTPError as e:
        body = e.read().decode(errors="replace")
        raise RuntimeError(f"HTTP {e.code} {url.split('?')[0]}: {body}") from None


def wait_until_ready(base, container_id, token, label, tries=20, delay=6):
    """Tunggu media container siap diproses sebelum publish."""
    for _ in range(tries):
        info = http("GET", f"{base}/{container_id}",
                    {"fields": "status,status_code" if base == FB_GRAPH else "status,error_message",
                     "access_token": token})
        status = info.get("status_code") or info.get("status")
        if status in ("FINISHED", "PUBLISHED"):
            return
        if status in ("ERROR", "EXPIRED"):
            raise RuntimeError(f"{label}: container gagal diproses: {info}")
        time.sleep(delay)
    raise RuntimeError(f"{label}: container tak siap selepas {tries * delay}s")


# ---------------------------------------------------------------- Instagram
def post_instagram(post):
    user_id = os.environ["IG_USER_ID"]
    token = os.environ["IG_ACCESS_TOKEN"]
    images = post_images(post)
    caption = build_caption(post, "instagram")[:IG_MAX_CHARS]

    if not images:
        raise RuntimeError("Instagram wajib ada sekurang-kurangnya 1 gambar (image).")

    if len(images) == 1:
        c = http("POST", f"{FB_GRAPH}/{user_id}/media",
                 {"image_url": images[0], "caption": caption, "access_token": token})
        creation_id = c["id"]
    else:  # carousel (2-10 gambar)
        children = []
        for url in images[:10]:
            c = http("POST", f"{FB_GRAPH}/{user_id}/media",
                     {"image_url": url, "is_carousel_item": "true", "access_token": token})
            wait_until_ready(FB_GRAPH, c["id"], token, "IG carousel item")
            children.append(c["id"])
        c = http("POST", f"{FB_GRAPH}/{user_id}/media",
                 {"media_type": "CAROUSEL", "children": ",".join(children),
                  "caption": caption, "access_token": token})
        creation_id = c["id"]

    wait_until_ready(FB_GRAPH, creation_id, token, "Instagram")
    res = http("POST", f"{FB_GRAPH}/{user_id}/media_publish",
               {"creation_id": creation_id, "access_token": token})
    return res["id"]


# ---------------------------------------------------------------- Threads
def post_threads(post, user_id=None, token=None, image_base=None, text=None):
    user_id = user_id or os.environ["THREADS_USER_ID"]
    token = token or os.environ["THREADS_ACCESS_TOKEN"]
    images = post_images(post, image_base)
    text = text if text is not None else build_caption(post, "threads")
    if len(text) > THREADS_MAX_CHARS:
        raise RuntimeError(f"Teks Threads {len(text)} aksara, had {THREADS_MAX_CHARS}.")

    video = post.get("video")
    if video:
        urls = [video]
        if not video.startswith(("http://", "https://")):
            base = (image_base if image_base is not None else os.getenv("IMAGE_BASE_URL", "")).rstrip("/")
            urls = [f"{base}/{urllib.parse.quote(video)}"]
            # raw.githubusercontent hantar video sebagai octet-stream; jsDelivr hantar video/mp4
            m = re.match(r"https://raw\.githubusercontent\.com/([^/]+)/([^/]+)/([^/]+)/(.+)$", urls[0])
            if m:
                urls.insert(0, f"https://cdn.jsdelivr.net/gh/{m[1]}/{m[2]}@{m[3]}/{m[4]}")
        last = None
        for url in urls:
            try:
                c = http("POST", f"{THREADS_GRAPH}/{user_id}/threads",
                         {"media_type": "VIDEO", "video_url": url, "text": text,
                          "access_token": token})
                time.sleep(30)
                wait_until_ready(THREADS_GRAPH, c["id"], token, "Threads video", tries=40, delay=10)
                res = http("POST", f"{THREADS_GRAPH}/{user_id}/threads_publish",
                           {"creation_id": c["id"], "access_token": token})
                return res["id"]
            except RuntimeError as e:
                last = e
                print(f"video gagal dengan {url}: {e}", file=sys.stderr)
        raise last
    if not images:
        c = http("POST", f"{THREADS_GRAPH}/{user_id}/threads",
                 {"media_type": "TEXT", "text": text, "access_token": token})
    elif len(images) == 1:
        c = http("POST", f"{THREADS_GRAPH}/{user_id}/threads",
                 {"media_type": "IMAGE", "image_url": images[0], "text": text,
                  "access_token": token})
    else:
        children = []
        for url in images[:20]:
            ch = http("POST", f"{THREADS_GRAPH}/{user_id}/threads",
                      {"media_type": "IMAGE", "image_url": url, "is_carousel_item": "true",
                       "access_token": token})
            children.append(ch["id"])
        time.sleep(10)
        c = http("POST", f"{THREADS_GRAPH}/{user_id}/threads",
                 {"media_type": "CAROUSEL", "children": ",".join(children), "text": text,
                  "access_token": token})

    creation_id = c["id"]
    time.sleep(10 if images else 2)  # Meta cadang tunggu sebelum publish
    try:
        wait_until_ready(THREADS_GRAPH, creation_id, token, "Threads")
    except RuntimeError:
        pass  # sesetengah akaun tak pulangkan status; cuba publish terus
    res = http("POST", f"{THREADS_GRAPH}/{user_id}/threads_publish",
               {"creation_id": creation_id, "access_token": token})
    return res["id"]


# ---------------------------------------------------------------- Helpers
def raw_base_url():
    """URL awam root repo (tanpa /content/images)."""
    base = os.getenv("IMAGE_BASE_URL", "").rstrip("/")
    suffix = "/content/images"
    return base[: -len(suffix)] if base.endswith(suffix) else ""


def post_images(post, base=None):
    base = (base if base is not None else os.getenv("IMAGE_BASE_URL", "")).rstrip("/")
    out = []
    for img in post.get("images", []):
        if img.startswith("http://") or img.startswith("https://"):
            out.append(img)
        elif base:
            out.append(f"{base}/{urllib.parse.quote(img)}")
        else:
            raise RuntimeError(f"Gambar '{img}' bukan URL dan IMAGE_BASE_URL tak diset.")
    return out


def build_caption(post, platform):
    """Caption khas platform jika ada, kalau tak guna caption umum + hashtag."""
    text = post.get(f"caption_{platform}") or post.get("caption", "")
    tags = post.get(f"hashtags_{platform}", post.get("hashtags", []))
    if platform == "threads":
        tags = []  # Threads: tiada tag/topik langsung
    if tags:
        text = text.rstrip() + "\n\n" + " ".join(f"#{t.lstrip('#')}" for t in tags)
    return text


def parse_time(s):
    dt = datetime.fromisoformat(s)
    if dt.tzinfo is None:
        raise ValueError(f"publish_at '{s}' mesti ada zon masa, cth 2026-12-01T09:00:00+08:00")
    return dt


def load_json(path, default):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else default


PUBLISHERS = {"instagram": post_instagram, "threads": post_threads}


def fill_info(text, info):
    """Ganti {HARGA}, {LINK_ORDER} dll. Pulangkan (teks, senarai info yang belum diisi)."""
    missing = []
    for key, val in info.items():
        tag = "{" + key + "}"
        if tag in text:
            if str(val).strip():
                text = text.replace(tag, str(val).strip())
            else:
                missing.append(key)
    return text, missing


def save_state(state):
    STATE_FILE.parent.mkdir(exist_ok=True)
    STATE_FILE.write_text(json.dumps(state, indent=2, ensure_ascii=False), encoding="utf-8")


MYT = timezone(timedelta(hours=8))


def pool_posts(acc, now):
    """Jana post maya untuk semalam & hari ini daripada pool (putaran tanpa henti).
    pool.json = {"pagi": [...], "siang": [...], "malam": [...]}. Setiap kumpulan
    berputar sendiri: slot ke-n kumpulan itu sejak pool_start ambil item n % saiz."""
    pool = load_json(acc["pool"], {}) if acc.get("pool") else {}
    if not pool:
        return []
    start = datetime.fromisoformat(acc["pool_start"]).date()
    slots = acc["pool_slots"]  # {"07:00": "pagi", ...}
    per_day = {}
    for hm, grp in slots.items():
        per_day[grp] = per_day.get(grp, 0) + 1
    today = now.astimezone(MYT).date()
    out = []
    for day in (today - timedelta(days=1), today):
        d = (day - start).days
        if d < 0:
            continue
        seen = {}
        for hm, grp in slots.items():
            items = pool.get(grp) or []
            k = seen.get(grp, 0)
            seen[grp] = k + 1
            if not items:
                continue
            item = items[(d * per_day[grp] + k) % len(items)]
            h, m = map(int, hm.split(":"))
            out.append({
                "id": f"{day.isoformat()}-{hm.replace(':', '')}",
                "pool_id": item.get("id"),
                "publish_at": datetime(day.year, day.month, day.day, h, m,
                                       tzinfo=MYT).isoformat(),
                "images": item.get("images", []),
                "video": item.get("video"),
                "caption": item["caption"],
            })
    return out


def run_extra_account(acc, state, now, args):
    """Siar post akaun Threads tambahan (cth Vitaliq). Pulangkan bilangan gagal."""
    name = acc["name"]
    token = os.getenv(acc["token_env"], "").strip()
    if not token:
        print(f"[{name}] token {acc['token_env']} belum diset, akaun ini dilangkau.")
        return 0
    user_id = os.getenv(acc["user_env"], "").strip() or "me"
    if args.dry_run:  # semak token: pastikan ia akaun yang betul
        try:
            me = http("GET", f"{THREADS_GRAPH}/me",
                      {"fields": "id,username", "access_token": token})
            print(f"[{name}] token OK, akaun @{me.get('username')} (id {me.get('id')})")
        except Exception as e:  # noqa: BLE001
            print(f"[{name}] TOKEN GAGAL: {e}")
    posts = load_json(acc["posts"], []) + pool_posts(acc, now)
    info = {k: v for k, v in load_json(acc["info"], {}).items() if not k.startswith("_")}
    base = raw_base_url()
    image_base = f"{base}/{acc['images_url_path']}" if base else ""
    failures = 0

    for post in posts:
        pid = post["id"]
        if args.only and pid != args.only:
            continue
        key = f"{name}:{pid}:threads"
        if state.get(key, {}).get("media_id"):
            continue
        if not args.only:
            due = parse_time(post["publish_at"])
            if due > now:
                continue
            if (now - due).total_seconds() > acc["max_late_hours"] * 3600:
                continue  # terlepas, tak siar supaya tak bertimbun
        label = f"[{name} {pid}]"
        text, missing_info = fill_info(build_caption(post, "threads"), info)
        if missing_info:
            print(f"{label} MENUNGGU INFO dalam info.json: {', '.join(missing_info)} (dilangkau)")
            continue
        post = dict(post)
        have = [i for i in post.get("images", [])
                if i.startswith(("http://", "https://")) or (acc["images_dir"] / i).exists()]
        if len(have) != len(post.get("images", [])):
            if not acc["image_optional"]:
                print(f"{label} MENUNGGU GAMBAR (dilangkau)")
                continue
            print(f"{label} gambar belum ada, siar teks sahaja")
        post["images"] = [] if acc.get("text_only") else have
        vid = post.get("video")
        if vid and not vid.startswith(("http://", "https://")) and not (acc["images_dir"] / vid).exists():
            print(f"{label} video {vid} belum ada, siar tanpa video")
            post["video"] = None
        if args.dry_run:
            print(f"{label} AKAN DISIAR:\n{text}\ngambar: {have} video: {post.get('video')}\n")
            continue
        try:
            media_id = post_threads(post, user_id, token, image_base, text)
            state[key] = {"media_id": media_id,
                          "posted_at": datetime.now(timezone.utc).isoformat()}
            print(f"{label} BERJAYA, media id {media_id}")
        except Exception as e:  # noqa: BLE001
            failures += 1
            state[key] = {"error": str(e)[:500],
                          "last_try": datetime.now(timezone.utc).isoformat()}
            print(f"{label} GAGAL: {e}", file=sys.stderr)
        save_state(state)
    return failures


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--only", help="siar post id ini sahaja (abaikan masa)")
    args = ap.parse_args()

    posts = load_json(POSTS_FILE, [])
    state = load_json(STATE_FILE, {})
    now = datetime.now(timezone.utc)
    failures = 0

    for post in posts:
        pid = post["id"]
        if args.only and pid != args.only:
            continue
        if not args.only and parse_time(post["publish_at"]) > now:
            continue
        for platform in post.get("platforms", ["instagram", "threads"]):
            if platform in PAUSED_PLATFORMS:
                continue
            key = f"{pid}:{platform}"
            if state.get(key, {}).get("media_id"):
                continue
            label = f"[{pid} -> {platform}]"
            send = dict(post, images=[]) if platform in TEXT_ONLY_PLATFORMS else post
            missing = [i for i in send.get("images", [])
                       if not i.startswith(("http://", "https://"))
                       and not (ROOT / "content" / "images" / i).exists()]
            if missing:
                print(f"{label} MENUNGGU GAMBAR: {', '.join(missing)} (dilangkau)")
                continue
            if args.dry_run:
                print(f"{label} AKAN DISIAR:\n{build_caption(post, platform)}\n"
                      f"gambar: {send.get('images', [])}\n")
                continue
            try:
                media_id = PUBLISHERS[platform](send)
                state[key] = {"media_id": media_id,
                              "posted_at": datetime.now(timezone.utc).isoformat()}
                print(f"{label} BERJAYA, media id {media_id}")
            except Exception as e:  # noqa: BLE001
                failures += 1
                state[key] = {"error": str(e)[:500],
                              "last_try": datetime.now(timezone.utc).isoformat()}
                print(f"{label} GAGAL: {e}", file=sys.stderr)
            save_state(state)

    for acc in EXTRA_ACCOUNTS:
        failures += run_extra_account(acc, state, now, args)

    if failures:
        sys.exit(1)


if __name__ == "__main__":
    main()
