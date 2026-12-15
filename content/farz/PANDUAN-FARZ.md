# Panduan Auto Post Threads FARZ (@farzglobal)

> **15 Dis 2026: POST TEKS SAHAJA.** User tak nak post gambar/kad lagi. `images` mesti `[]`, jangan tambah `card`, jangan jalankan tools/farz_cards.py. autopost.py pun abaikan gambar untuk akaun ni (`text_only`).

Akaun @farzglobal guna sistem yang sama dengan akaun Threads lain, tapi fail dan token dia berasingan.

## Apa yang dah siap

| Fail | Fungsi |
|---|---|
| `content/farz/posts.json` | 5 post sehari (7:30 pg, 11:30 pg, 3:00 ptg, 8:00 mlm, 10:30 mlm), mula 28 Nov 2026, Bahasa Melayu santai gaya KL (korang, kitorang, tak, dah). Claude tambah konten baru tiap minggu (tanpa had). |
| `content/farz/images/` | Gambar kad FARZ (merah, hitam, putih), dijana dari medan `card` dalam posts.json oleh `tools/farz_cards.py` |
| `content/farz/info.json` | Tempat isi info nanti (tarikh launch, link kedai) |

Konten: Bahasa Melayu santai gaya KL (bukan loghat Terengganu lagi, ikut permintaan user 29 Nov 2026). Promote brand FARZ (cerita brand, tanya warna/saiz/fit, teaser first drop, gambar produk sebenar) campur post random untuk tarik perhatian. Hujung minggu Sabtu-Ahad. Tiada hashtag. Tiada harga, bahan kain atau tarikh launch direka.

## Langkah 1: Token Threads @farzglobal (10 minit)

Guna app Meta yang sama, **FARZ Auto Post**.

1. Buka https://developers.facebook.com/apps, pilih **FARZ Auto Post**.
2. **App roles > Roles > Add People > Threads Tester**, taip `farzglobal`.
3. Dalam app Threads (login @farzglobal): **Settings > Account > Website permissions > Invites**, tekan **Accept**.
4. Dashboard app: **Use cases > Access the Threads API > Settings > User Token Generator**, tekan **Generate token** untuk farzglobal. Pastikan `threads_basic` dan `threads_content_publish`.
5. Tukar ke token 60 hari, buka dalam browser (ganti 2 bahagian huruf besar):
   `https://graph.threads.net/access_token?grant_type=th_exchange_token&client_secret=APP_SECRET&access_token=TOKEN_TADI`
   (App secret di **App settings > Basic**.) Salin nilai `access_token`.

## Langkah 2: Letak dalam GitHub (2 minit)

1. https://github.com/FARUQI03/auto-post/settings/secrets/actions
2. **New repository secret**: Name `THREADS_FARZ_ACCESS_TOKEN`, Secret = token 60 hari tadi.

Siap. Bagitahu Claude, Claude akan test dan pastikan post keluar.

## Nota

- Post terlepas lebih 6 jam tak disiar (tak keluar bertimbun).
- Token tamat 60 hari. `refresh_tokens.py` boleh panjangkan semua token Threads sekali.
- Nak tukar caption, tambah gambar produk sebenar atau umum tarikh launch: hantar je pada Claude.
