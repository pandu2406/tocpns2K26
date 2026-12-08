---
title: Tryout CAT SKD CPNS 2026
emoji: 📝
colorFrom: blue
colorTo: indigo
sdk: docker
app_port: 7860
pinned: false
---

# Tryout CAT SKD CPNS 2026 — 100 Paket Auto-Flip + Analisis Nilai

Aplikasi web simulasi CAT BKN SKD CPNS 2026 berbasis Node.js 22 ESM murni (tanpa dependency npm eksternal), mendukung deployment ke **Vercel Serverless + Supabase Postgres**, **Hugging Face Spaces (Docker)**, maupun **Server Lokal / LAN Wi-Fi**.

## Fitur Utama
- **100 Paket Lengkap (`11.000` slot soal; `3.380` butir unik)** sesuai **KepmenPANRB No. 674/2026** (`30 TWK`, `35 TIU`, `45 TKP`, 100 menit, skor maks 550), termasuk 8 variasi HOTS TIU 2026 & 18 arketipe Figural SVG.
- **Auto-Flip Kriptografis:** urutan soal & posisi opsi A–E diacak otomatis setiap run.
- **Info Formasi CPNS 2026:** pencarian & Smart Search Rumpun Ilmu untuk 21.786 baris jabatan di 22 instansi serta unduhan Excel/CSV/Panduan.
- **Riwayat & Analisis Nilai:** grafik tren skor, gap Passing Grade, diagnosis 20 sub-materi, peta progres 100 paket, dan ekspor CSV/JSON dengan penyimpanan cloud **Supabase** (`supabase/schema.sql`).

Lihat [DEPLOY_GUIDE.md](./DEPLOY_GUIDE.md) untuk panduan lengkap deploy via Vercel + Supabase maupun Hugging Face Spaces.
