import json
import os
import re
import statistics
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "raw")
DATA_DIR = os.path.join(BASE_DIR, "public", "data")
os.makedirs(DATA_DIR, exist_ok=True)

LETTERS = ["A", "B", "C", "D", "E"]

PACKAGE_META = [
    ("paket-01", "Paket 01", "Fondasi Kebangsaan & Logika Dasar", "Dasar",
     "Fokus pada dasar kebangsaan (Sumpah Pemuda, Budi Utomo), Pancasila Sila 1–2, UUD Pasal 1–6, EYD V dasar, silogisme kategoris, serta etika layanan publik dasar."),
    ("paket-02", "Paket 02", "Standar CAT BKN: Tata Negara & Analitis", "Dasar",
     "Membahas BPUPKI/PPKI, anti-gratifikasi, Sishankamrata, Pancasila Sila 3–4, kalimat efektif SPOK, silogisme kondisional, jadwal shift, dan layanan kelompok rentan."),
    ("paket-03", "Paket 03", "Penguatan Pilar Negara & Penalaran Data", "Menengah",
     "Mengupas diplomasi kemerdekaan, transparansi anggaran, ZEE, Pancasila Sila 5, tanda baca EYD V, silogisme sebagian/negasi, serta konflik peran tim dan keamanan data."),
    ("paket-04", "Paket 04", "Demokrasi, HAM & Pemecahan Masalah", "Menengah",
     "Latihan integrasi bangsa, netralitas ASN dalam pemilu, UUD Pasal 23–28J (APBN, kehakiman, HAM), ide pokok paragraf, silogisme rantai, dan penanganan gangguan server."),
    ("paket-05", "Paket 05", "Reformasi Birokrasi & Literasi Digital", "Menengah",
     "Memuat KAA & politik bebas aktif, UU ASN 20/2023 & whistleblowing, bela negara siber, UUD Pasal 29–37, ekuivalensi logika, serta pemanfaatan AI/otomasi etis."),
    ("paket-06", "Paket 06", "HOTS Kebangsaan & Penalaran Induktif", "Menengah",
     "Menekankan nasionalisme inklusif, 9 nilai antikorupsi, kesiapsiagaan bencana, hierarki UU 12/2011, kohesi paragraf, induktif UMKM, serta layanan tanggap bencana."),
    ("paket-07", "Paket 07", "Tantangan Globalisasi & Etika ASN", "HOTS",
     "Berisi moderasi beragama, LHKPN & gaya hidup sederhana, bela negara perbatasan, otonomi daerah & lembaga tinggi negara, serta integrasi data lintas instansi."),
    ("paket-08", "Paket 08", "Evaluasi Kritis & Studi Kasus Lapangan", "HOTS",
     "Menghadirkan Deklarasi Djuanda, pengadaan transparan, amandemen UUD I–IV, penulisan gelar/akronim EYD V, silogisme kompleks, serta penanganan calo & TTE."),
    ("paket-09", "Paket 09", "Prediksi HOTS SKD 2026 (Seri A)", "Prediksi 2026",
     "Simulasi HOTS ekonomi digital, BerAKHLAK, bela negara inovasi teknologi, penyuntingan naskah dinas, penalaran panjang, dan kolaborasi krisis antar-OPD."),
    ("paket-10", "Paket 10", "Simulasi Final Prediksi HOTS 2026 (Seri B)", "Prediksi 2026",
     "Uji tuntas akhir mencakup diplomasi budaya Gen-Z, audit sistemik, bela negara multidimensi, penyuntingan menyeluruh EYD V, dan resiliensi target strategis."),
]

EXPECTED_TWK = {
    "Nasionalisme": 6,
    "Integritas": 6,
    "Bela Negara": 6,
    "Empat Konsensus Kebangsaan": 6,
    "Bahasa Indonesia": 6,
}

EXPECTED_TIU = {
    "Verbal - Silogisme": 4,
    "Verbal - Penalaran Induktif": 3,
    "Verbal - Penalaran Analitis": 3,
    "Numerik - Berhitung": 5,
    "Numerik - Deret Angka": 5,
    "Numerik - Perbandingan Kuantitatif": 5,
    "Numerik - Soal Cerita": 5,
    "Figural - Serial Gambar": 3,
    "Figural - Penalaran Matriks": 2,
}

EXPECTED_TKP = {
    "Pelayanan Publik": 8,
    "Jejaring Kerja": 8,
    "Sosial Budaya": 7,
    "Teknologi Informasi dan Komunikasi": 7,
    "Profesionalisme": 8,
    "Antiradikalisme": 7,
}

SOURCE_BY_CATEGORY = {
    ("TWK", "Nasionalisme"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TWK Nasionalisme)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "Analitica", "url": "https://analitica.id"},
            {"label": "PintuASN", "url": "https://pintuasn.com"},
        ],
    },
    ("TWK", "Integritas"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026, UU No. 20/2023 ASN & referensi TWK Integritas)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "PintuASN", "url": "https://pintuasn.com"},
            {"label": "BelajarBro", "url": "https://belajarbro.id"},
        ],
    },
    ("TWK", "Bela Negara"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026, UU No. 3/2002 Pertahanan Negara & referensi TWK)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "SinauCPNS", "url": "https://sinaucpns.com"},
            {"label": "Dealls", "url": "https://dealls.com"},
        ],
    },
    ("TWK", "Empat Konsensus Kebangsaan"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026, Pancasila, UUD NRI 1945 & referensi TWK)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "Drillo", "url": "https://drillo.id"},
            {"label": "Scribd", "url": "https://www.scribd.com"},
        ],
    },
    ("TWK", "Bahasa Indonesia"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026, Pedoman EYD V & KBBI Daring serta referensi TWK)",
        "links": [
            {"label": "EYD V Kemendikbud", "url": "https://ejaan.kemdikbud.go.id"},
            {"label": "KBBI Daring", "url": "https://kbbi.kemdikbud.go.id"},
            {"label": "Analitica", "url": "https://analitica.id"},
            {"label": "BelajarBro", "url": "https://belajarbro.id"},
        ],
    },
    ("TIU", "Verbal - Silogisme"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TIU Silogisme)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "JadiASN", "url": "https://jadiasn.id"},
            {"label": "CPNSDaily", "url": "https://cpnsdaily.id"},
        ],
    },
    ("TIU", "Verbal - Penalaran Induktif"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TIU Penalaran Induktif)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "JadiASN", "url": "https://jadiasn.id"},
            {"label": "CPNSDaily", "url": "https://cpnsdaily.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
    ("TIU", "Verbal - Penalaran Analitis"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TIU Penalaran Analitis)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "SkillAcademy", "url": "https://www.skillacademy.com"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
    ("TIU", "Numerik - Berhitung"): {
        "text": "Soal Orisinal Terverifikasi Python (Mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TIU Numerik)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "SmartCASN", "url": "https://smartcasn.com"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
    ("TIU", "Numerik - Deret Angka"): {
        "text": "Soal Orisinal Terverifikasi Python (Mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TIU Deret)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "Drillo", "url": "https://drillo.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
    ("TIU", "Numerik - Perbandingan Kuantitatif"): {
        "text": "Soal Orisinal Terverifikasi Python (Mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TIU Kuantitatif)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "SkillAcademy", "url": "https://www.skillacademy.com"},
            {"label": "SoalCPNS2026", "url": "https://soalcpns2026.com"},
        ],
    },
    ("TIU", "Numerik - Soal Cerita"): {
        "text": "Soal Orisinal Terverifikasi Python (Mengacu pada KepmenPANRB No. 674/2026 & referensi latihan TIU Soal Cerita)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "SkillAcademy", "url": "https://www.skillacademy.com"},
            {"label": "SmartCASN", "url": "https://smartcasn.com"},
        ],
    },
    ("TIU", "Figural - Serial Gambar"): {
        "text": "Soal SVG Orisinal (18 Arketipe Visual mengacu pada KepmenPANRB No. 674/2026 & referensi TIU Figural BKN)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
    ("TIU", "Figural - Penalaran Matriks"): {
        "text": "Soal SVG Orisinal (Matriks Raven / 3×3 mengacu pada KepmenPANRB No. 674/2026 & referensi TIU Figural)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "SuratPlus", "url": "https://suratplus.com"},
        ],
    },
    ("TKP", "Pelayanan Publik"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi modul TKP Pelayanan Publik)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
    ("TKP", "Jejaring Kerja"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi modul TKP Jejaring Kerja)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "SoalCPNS2026", "url": "https://soalcpns2026.com"},
        ],
    },
    ("TKP", "Sosial Budaya"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi modul TKP Sosial Budaya)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
    ("TKP", "Teknologi Informasi dan Komunikasi"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi modul TKP TIK)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
        ],
    },
    ("TKP", "Profesionalisme"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi modul TKP Profesionalisme)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "SoalCPNS2026", "url": "https://soalcpns2026.com"},
        ],
    },
    ("TKP", "Antiradikalisme"): {
        "text": "Soal Orisinal (Disusun mengacu pada KepmenPANRB No. 674/2026 & referensi modul TKP Antiradikalisme)",
        "links": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
        ],
    },
}

MANIFEST_SOURCES = [
    {
        "group": "Regulasi, Portal Resmi & Pedoman Bahasa",
        "items": [
            "Keputusan Menteri PANRB Nomor 674 Tahun 2026 (Jumlah 110 soal, bobot TWK/TIU 5/0, TKP 1–5, durasi 100 menit, nilai ambang batas Umum/Khusus)",
            "UUD NRI 1945 (Pasal 1–37 & Amandemen I–IV), Pancasila, UU No. 20/2023 (ASN), UU No. 3/2002 (Pertahanan Negara), UU No. 12/2011, EYD V & KBBI Daring",
        ],
        "links": [
            {"label": "CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "SSCASN BKN", "url": "https://sscasn.bkn.go.id"},
            {"label": "EYD V Kemendikbud", "url": "https://ejaan.kemdikbud.go.id"},
            {"label": "KBBI Daring", "url": "https://kbbi.kemdikbud.go.id"},
        ],
    },
    {
        "group": "Portal Edukasi SKD (Referensi Pola & Topik)",
        "items": [
            "Seluruh 1.100 soal pada aplikasi ini DISUSUN ORISINAL (bukan salin-tempel mentah dari 1 PDF/situs), dengan memadukan kisi-kisi terbaru dan pola latihan dari portal edukasi CPNS berikut:",
        ],
        "links": [
            {"label": "Analitica", "url": "https://analitica.id"},
            {"label": "BelajarBro", "url": "https://belajarbro.id"},
            {"label": "JadiASN", "url": "https://jadiasn.id"},
            {"label": "CPNSDaily", "url": "https://cpnsdaily.id"},
            {"label": "MisiPNS", "url": "https://misipns.com"},
            {"label": "RuangTes", "url": "https://ruangtes.id"},
            {"label": "SkillAcademy", "url": "https://www.skillacademy.com"},
            {"label": "SmartCASN", "url": "https://smartcasn.com"},
            {"label": "PintuASN", "url": "https://pintuasn.com"},
            {"label": "SinauCPNS", "url": "https://sinaucpns.com"},
            {"label": "Drillo", "url": "https://drillo.id"},
        ],
    },
    {
        "group": "Metodologi Penyusunan & Verifikasi Lokal",
        "items": [
            "Setiap soal diberi ID internal (mis. P04-TWK-26) untuk keperluan pengacakan Auto-Flip dan pengecekan bebas duplikasi lintas paket.",
            "200 soal TIU Numerik & 50 soal TIU Figural SVG (18 arketipe visual) dihitung dengan aritmetika eksak Python dan dijamin memiliki 5 opsi unik.",
            "Panjang karakter opsi TKP, TWK, dan TIU Verbal diseimbangkan agar tidak ada pola 'jawaban terpanjang pasti benar'.",
        ],
        "links": [],
    },
]


def normalize_text(s):
    s = re.sub(r"<[^>]+>", " ", s or "")
    s = re.sub(r"\W+", " ", s.lower()).strip()
    return s


def word_ngrams(text, n=5):
    words = normalize_text(text).split()
    if len(words) < n:
        return set(words)
    return {tuple(words[i : i + n]) for i in range(len(words) - n + 1)}


def validate_question(q, pkg_code, errors):
    required = ["subtest", "kategori", "soal", "opsi", "kunci", "pembahasan"]
    for field in required:
        if field not in q:
            errors.append(f"[{pkg_code}] Missing field '{field}' in question {q.get('id', '?')}")
            return

    if not isinstance(q["soal"], str) or len(q["soal"].strip()) < 10:
        errors.append(f"[{pkg_code}] Invalid/too short soal: {q.get('soal', '')[:40]}")

    opsi = q["opsi"]
    if not isinstance(opsi, dict) or set(opsi.keys()) != set(LETTERS):
        errors.append(f"[{pkg_code}] Options must have exact keys A-E in {q.get('soal', '')[:40]}")
        return

    vals = [str(opsi[l]).strip() for l in LETTERS]
    if any(len(v) == 0 for v in vals):
        errors.append(f"[{pkg_code}] Empty option in {q['soal'][:40]}")
    if len(set(vals)) != 5:
        errors.append(f"[{pkg_code}] Duplicate option values in {q['soal'][:40]}")

    if q["kunci"] not in LETTERS:
        errors.append(f"[{pkg_code}] Invalid kunci '{q['kunci']}' in {q['soal'][:40]}")

    if q.get("svg"):
        if "<svg" not in q["svg"] or "</svg>" not in q["svg"]:
            errors.append(f"[{pkg_code}] Invalid prompt SVG in {q['soal'][:40]}")

    if q["subtest"] == "TKP":
        skor = q.get("skor")
        if not isinstance(skor, dict) or set(skor.keys()) != set(LETTERS):
            errors.append(f"[{pkg_code}] TKP missing valid skor map in {q['soal'][:40]}")
            return
        if sorted(skor.values()) != [1, 2, 3, 4, 5]:
            errors.append(f"[{pkg_code}] TKP skor values must be permutation of 1..5, got {skor} in {q['soal'][:40]}")
        if skor.get(q["kunci"]) != 5:
            errors.append(f"[{pkg_code}] TKP kunci '{q['kunci']}' does not have score 5 in {q['soal'][:40]}")
    else:
        if q.get("skor") is not None:
            errors.append(f"[{pkg_code}] Non-TKP question has non-null skor in {q['soal'][:40]}")

    if not isinstance(q["pembahasan"], str) or len(q["pembahasan"].strip()) < 10:
        errors.append(f"[{pkg_code}] Missing/too short pembahasan in {q['soal'][:40]}")


def main():
    errors = []
    manifest_packages = []
    all_stems = []  # (pkg_id, q_id, subtest, kategori, stem_norm, ngrams)

    for idx, (pkg_id, code, title, difficulty, desc) in enumerate(PACKAGE_META, start=1):
        prefix = f"p{idx:02d}"
        files = {
            "twk": os.path.join(RAW_DIR, f"{prefix}_twk.json"),
            "tiu_v": os.path.join(RAW_DIR, f"{prefix}_tiu_v.json"),
            "tiu_mf": os.path.join(RAW_DIR, f"{prefix}_tiu_mf.json"),
            "tkp": os.path.join(RAW_DIR, f"{prefix}_tkp.json"),
        }
        missing = [k for k, p in files.items() if not os.path.exists(p)]
        if missing:
            errors.append(f"[{code}] Missing raw files: {missing}")
            continue

        with open(files["twk"], "r", encoding="utf-8") as f:
            twk = json.load(f)
        with open(files["tiu_v"], "r", encoding="utf-8") as f:
            tiu_v = json.load(f)
        with open(files["tiu_mf"], "r", encoding="utf-8") as f:
            tiu_mf = json.load(f)
        with open(files["tkp"], "r", encoding="utf-8") as f:
            tkp = json.load(f)

        if len(twk) != 30:
            errors.append(f"[{code}] Expected 30 TWK, got {len(twk)}")
        if len(tiu_v) != 10:
            errors.append(f"[{code}] Expected 10 TIU Verbal, got {len(tiu_v)}")
        if len(tiu_mf) != 25:
            errors.append(f"[{code}] Expected 25 TIU Numerik/Figural, got {len(tiu_mf)}")
        if len(tkp) != 45:
            errors.append(f"[{code}] Expected 45 TKP, got {len(tkp)}")

        tiu = tiu_v + tiu_mf
        combined = []

        # Assign canonical IDs & source attribution
        for i, q in enumerate(twk, start=1):
            q["id"] = f"P{idx:02d}-TWK-{i:02d}"
            q["subtest"] = "TWK"
            src = SOURCE_BY_CATEGORY.get(("TWK", q.get("kategori")))
            q["sumber"] = src["text"] if src else "Soal Orisinal (KepmenPANRB No. 674/2026)"
            q["sumberLinks"] = src["links"] if src else []
            combined.append(q)
        for i, q in enumerate(tiu, start=1):
            q["id"] = f"P{idx:02d}-TIU-{i:02d}"
            q["subtest"] = "TIU"
            src = SOURCE_BY_CATEGORY.get(("TIU", q.get("kategori")))
            q["sumber"] = src["text"] if src else "Soal Orisinal (KepmenPANRB No. 674/2026)"
            q["sumberLinks"] = src["links"] if src else []
            combined.append(q)
        for i, q in enumerate(tkp, start=1):
            q["id"] = f"P{idx:02d}-TKP-{i:02d}"
            q["subtest"] = "TKP"
            src = SOURCE_BY_CATEGORY.get(("TKP", q.get("kategori")))
            q["sumber"] = src["text"] if src else "Soal Orisinal (KepmenPANRB No. 674/2026)"
            q["sumberLinks"] = src["links"] if src else []
            combined.append(q)

        # Category count validation
        twk_cats = {}
        for q in twk:
            twk_cats[q.get("kategori")] = twk_cats.get(q.get("kategori"), 0) + 1
        if twk_cats != EXPECTED_TWK:
            errors.append(f"[{code}] TWK category mismatch: {twk_cats} != {EXPECTED_TWK}")

        tiu_cats = {}
        for q in tiu:
            tiu_cats[q.get("kategori")] = tiu_cats.get(q.get("kategori"), 0) + 1
        if tiu_cats != EXPECTED_TIU:
            errors.append(f"[{code}] TIU category mismatch: {tiu_cats} != {EXPECTED_TIU}")

        tkp_cats = {}
        for q in tkp:
            tkp_cats[q.get("kategori")] = tkp_cats.get(q.get("kategori"), 0) + 1
        if tkp_cats != EXPECTED_TKP:
            errors.append(f"[{code}] TKP category mismatch: {tkp_cats} != {EXPECTED_TKP}")

        for q in combined:
            validate_question(q, code, errors)
            # Only check similarity for prose questions (not templated figural/math stems)
            is_templated = q["kategori"].startswith("Figural") or q["kategori"] in (
                "Numerik - Berhitung",
                "Numerik - Deret Angka",
                "Numerik - Perbandingan Kuantitatif",
            )
            norm = normalize_text(q["soal"])
            if q.get("svg"):
                norm += " ||svg:" + str(hash(q["svg"]))
            ng = word_ngrams(q["soal"], 5) if not is_templated else set()
            all_stems.append((pkg_id, q["id"], q["subtest"], q["kategori"], norm, ng, is_templated))

        out_file = f"{pkg_id}.json"
        pkg_payload = {
            "id": pkg_id,
            "code": code,
            "title": title,
            "difficulty": difficulty,
            "description": desc,
            "durationMinutes": 100,
            "counts": {"TWK": len(twk), "TIU": len(tiu), "TKP": len(tkp), "total": len(combined)},
            "questions": combined,
        }
        with open(os.path.join(DATA_DIR, out_file), "w", encoding="utf-8") as f:
            json.dump(pkg_payload, f, ensure_ascii=False)

        manifest_packages.append({
            "id": pkg_id,
            "code": code,
            "title": title,
            "difficulty": difficulty,
            "description": desc,
            "file": out_file,
            "durationMinutes": 100,
            "counts": pkg_payload["counts"],
        })

    # Exact duplicate check across all 1,100 questions
    seen_exact = {}
    for pkg_id, qid, sub, kat, norm, ng, is_tpl in all_stems:
        if norm in seen_exact:
            prev_id = seen_exact[norm]
            errors.append(f"EXACT DUPLICATE STEM: {qid} matches {prev_id}")
        else:
            seen_exact[norm] = qid

    # Cross-package 5-gram Jaccard similarity check for authored prose questions
    prose_stems = [s for s in all_stems if not s[6] and len(s[5]) >= 5]
    for i in range(len(prose_stems)):
        p1, id1, sub1, _, _, ng1, _ = prose_stems[i]
        for j in range(i + 1, len(prose_stems)):
            p2, id2, sub2, _, _, ng2, _ = prose_stems[j]
            if sub1 != sub2:
                continue
            inter = len(ng1 & ng2)
            if inter == 0:
                continue
            union = len(ng1 | ng2)
            jacc = inter / union
            if jacc > 0.65:
                errors.append(f"HIGH SIMILARITY ({jacc:.2f}): {id1} vs {id2}")

    # Option-length bias gates across all packages (TKP, TWK, TIU Verbal)
    length_stats = {}
    for label, sub_filter, max_lk_pct, max_diff in [
        ("TKP", lambda q: q["subtest"] == "TKP", 0.30, 12.0),
        ("TWK", lambda q: q["subtest"] == "TWK", 0.32, 12.0),
        ("TIU-Verbal", lambda q: q["subtest"] == "TIU" and q["kategori"].startswith("Verbal"), 0.35, 14.0),
    ]:
        pool = []
        for p_meta in manifest_packages:
            with open(os.path.join(DATA_DIR, p_meta["file"]), "r", encoding="utf-8") as f:
                pool.extend(q for q in json.load(f)["questions"] if sub_filter(q))
        lk = sum(1 for q in pool if len(q["opsi"][q["kunci"]]) == max(len(v) for v in q["opsi"].values()))
        pct = lk / len(pool)
        avg_best = statistics.mean(len(q["opsi"][q["kunci"]]) for q in pool)
        avg_other = statistics.mean(len(v) for q in pool for k, v in q["opsi"].items() if k != q["kunci"])
        diff = abs(avg_best - avg_other)
        length_stats[label] = (lk, len(pool), pct, avg_best, avg_other, diff)
        if pct > max_lk_pct:
            errors.append(f"LENGTH BIAS ({label}): longest==kunci is {lk}/{len(pool)} ({pct*100:.1f}% > {max_lk_pct*100:.0f}%)")
        if diff > max_diff:
            errors.append(f"LENGTH BIAS ({label}): avg_best={avg_best:.1f} vs avg_other={avg_other:.1f} (diff {diff:.1f} > {max_diff})")

    manifest_path = os.path.join(DATA_DIR, "manifest.json")
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(
            {
                "title": "Tryout SKD CPNS 2026 — 10 Paket CAT Auto-Flip",
                "regulation": "KepmenPANRB No. 674 Tahun 2026",
                "totalPackages": len(manifest_packages),
                "totalQuestions": sum(p["counts"]["total"] for p in manifest_packages),
                "sources": MANIFEST_SOURCES,
                "packages": manifest_packages,
            },
            f,
            ensure_ascii=False,
            indent=2,
        )

    for label, (lk, tot, pct, ab, ao, df) in length_stats.items():
        print(f"Length balance [{label}]: longest==kunci {lk}/{tot} ({pct*100:.1f}%), avg_best={ab:.1f} vs avg_other={ao:.1f} (diff={df:.1f})")

    if errors:
        print(f"VALIDATION FAILED with {len(errors)} error(s):")
        for err in errors[:60]:
            print(" -", err)
        if len(errors) > 60:
            print(f" ... and {len(errors) - 60} more.")
        sys.exit(1)

    total_q = sum(p["counts"]["total"] for p in manifest_packages)
    print(f"ALL {total_q} QUESTIONS PASSED across {len(manifest_packages)} packages!")


if __name__ == "__main__":
    main()
