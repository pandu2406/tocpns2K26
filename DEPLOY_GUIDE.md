# Panduan Deploy Gratis: GitHub + Supabase + Vercel (atau Hugging Face Spaces)

Repositori `https://github.com/pandu2406/tocpns2K26` sudah siap pakai untuk **Vercel + Supabase** (tanpa perlu `npm install` dan tanpa Git LFS).

---

## Langkah 1 — Buat Database Gratis di Supabase

1. Login ke [https://supabase.com/dashboard](https://supabase.com/dashboard) dan klik **New project**.
2. Setelah project siap, buka menu **SQL Editor → New query**.
3. Salin seluruh isi file `supabase/schema.sql` dan klik **Run** (ini membuat tabel `public.tryout_history` beserta index dan Row Level Security).
4. Buka **Project Settings → API** lalu catat 2 nilai berikut:
   - **Project URL** (`https://xxxx.supabase.co`) → untuk env var `SUPABASE_URL`
   - **`service_role` key** (bagian *Project API keys*) → untuk env var `SUPABASE_SERVICE_ROLE_KEY`

---

## Langkah 2 — Deploy Aplikasi ke Vercel (Gratis, Otomatis HTTPS)

1. Buka [https://vercel.com/new](https://vercel.com/new) dan login menggunakan akun GitHub `pandu2406`.
2. Klik **Import** pada repository **`pandu2406/tocpns2K26`**.
3. Pengaturan Build: biarkan default (**Framework Preset: Other**, karena `vercel.json` sudah mengarahkan `outputDirectory: "public"` dan `api/router.mjs`).
4. Buka **Environment Variables**, tambahkan 2 variabel dari Supabase tadi:
   - `SUPABASE_URL` = `https://xxxx.supabase.co`
   - `SUPABASE_SERVICE_ROLE_KEY` = `(paste service_role secret key)`
5. Klik **Deploy** dan tunggu ±1 menit sampai sukses.
6. Verifikasi hasil deploy:
   - Buka `https://<project>.vercel.app/api/health` → pastikan muncul `"ok": true, "packages": 100, "historyBackend": "supabase"`.
   - Subpath `https://<project>.vercel.app/tryoutcpns2026/` juga langsung aktif otomatis!

---

## Langkah 3 — Hubungkan Domain `maulanapandudinata.com/tryoutcpns2026`

- **Jika `maulanapandudinata.com` sudah di-host di Vercel:** tinggal tambahkan rewrite di project web utama Anda ke `https://<project>.vercel.app/tryoutcpns2026/:path*` (atau pasang domain pada Vercel Project → Settings → Domains).
- **Jika `maulanapandudinata.com` di-host di luar Vercel (cPanel/Cloudflare/Netlify):** gunakan snippet di folder `deploy/` (`cloudflare-worker.js`, `netlify.toml`, `nginx-snippet.conf`, atau `htaccess-snippet.txt`) dengan mengganti origin upstream ke URL Vercel Anda (`https://<project>.vercel.app`).

---

## Alternatif: Deploy via Hugging Face Spaces (Docker)
Semua file `Dockerfile`, `README.md`, dan `.dockerignore` juga tetap tersedia jika ingin deploy ke Hugging Face Spaces (tambahkan `SUPABASE_URL` & `SUPABASE_SERVICE_ROLE_KEY` di **Space Settings → Variables and secrets**).
