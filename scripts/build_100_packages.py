import copy
import json
import math
import os
import random
import statistics
import sys
from fractions import Fraction

SCRIPTS_DIR = os.path.dirname(os.path.abspath(__file__))
BASE_DIR = os.path.dirname(SCRIPTS_DIR)
RAW_DIR = os.path.join(BASE_DIR, "raw")
DATA_DIR = os.path.join(BASE_DIR, "public", "data")
sys.path.insert(0, SCRIPTS_DIR)

from assemble_and_validate import (
    EXPECTED_TIU,
    EXPECTED_TKP,
    EXPECTED_TWK,
    LETTERS,
    MANIFEST_SOURCES,
    PACKAGE_META,
    SOURCE_BY_CATEGORY,
    validate_question,
)
from figural_archetypes import generate_package_figural
from generate_tiu_math_figural import fmt_num, fmt_rp, pack_options
from tiu_hots_2026 import (
    ARGUMEN_POOL,
    gen_deret_tabel_3x3,
    gen_estimasi_pecahan,
    gen_kelengkapan_data,
    gen_optimalisasi_biaya,
    gen_pasangan_perkalian_sama,
    gen_pola_tabel_3kolom,
    gen_pola_tabel_suku,
)

SERIES_NAMES = {
    2: "Penguatan Konsep Inti",
    3: "Eksplorasi Penalaran HOTS",
    4: "Simulasi Ketepatan Waktu",
    5: "Pemantapan Tengah Program",
    6: "Latihan Intensif Lintas Materi",
    7: "Uji Ketahanan Berpikir Kritis",
    8: "Simulasi Standar CAT BKN",
    9: "Gladi Pra-Final SKD 2026",
    10: "Tantangan Final 100 Paket",
}

TEMA_POOL = [
    "Nasionalisme, Numerik & Layanan Publik",
    "Integritas ASN, Silogisme & Jejaring Kerja",
    "Bela Negara, Deret Angka & Profesionalisme",
    "Konsensus Kebangsaan, Kuantitatif & TIK",
    "Bahasa Indonesia EYD V, Induktif & Sosial Budaya",
    "Tata Negara, Soal Cerita & Antiradikalisme",
    "Etika Birokrasi, Figural SVG & Analitis",
    "Reformasi Layanan, Pecahan & Kebangsaan",
    "Transformasi Digital, Matriks & Ketelitian",
    "Evaluasi Terpadu TWK, TIU & TKP",
]

DIFFICULTY_CYCLE = ["Dasar", "Menengah", "Menengah", "HOTS", "HOTS", "Prediksi 2026"]

CITIES = [
    ("Jakarta", "Bandung"),
    ("Semarang", "Yogyakarta"),
    ("Surabaya", "Malang"),
    ("Medan", "Pematangsiantar"),
    ("Palembang", "Prabumulih"),
    ("Jambi", "Muara Bulian"),
    ("Padang", "Bukittinggi"),
    ("Makassar", "Parepare"),
    ("Denpasar", "Singaraja"),
    ("Balikpapan", "Samarinda"),
    ("Pontianak", "Singkawang"),
    ("Manado", "Bitung"),
]

NAMES = [
    ("Andi", "Budi"),
    ("Citra", "Dewi"),
    ("Eko", "Fajar"),
    ("Gita", "Hendra"),
    ("Intan", "Joko"),
    ("Kartika", "Lukman"),
    ("Maya", "Nadia"),
    ("Oka", "Putri"),
    ("Rama", "Sinta"),
    ("Taufik", "Umar"),
    ("Vina", "Wahyu"),
    ("Yusuf", "Zahra"),
]


def attach_source(q):
    if not q.get("sumber"):
        src = SOURCE_BY_CATEGORY.get((q["subtest"], q["kategori"]))
        q["sumber"] = src["text"] if src else "Soal Orisinal (KepmenPANRB No. 674/2026)"
        q["sumberLinks"] = src["links"] if src else []
    return q


def unique_distractors(ans_str, candidate_strs):
    picked = []
    for c in candidate_strs:
        if c != ans_str and c not in picked:
            picked.append(c)
        if len(picked) == 4:
            break
    step = 1
    while len(picked) < 4:
        fallback = f"{ans_str} ({step})"
        if fallback not in picked and fallback != ans_str:
            picked.append(fallback)
        step += 1
    return picked


# ---------------------------------------------------------
# Classic TIU Numerik Subset Builders for Paket 11..100
# (Paired with the 6 new HOTS 2026 Numerik items -> 20 total)
# ---------------------------------------------------------

def gen_berhitung_classic_3(pkg_idx, rng, seen_stems):
    items = []

    # 1. Pecahan + Persentase Campuran
    while True:
        pct = rng.choice([12, 15, 20, 24, 25, 30, 35, 40, 45, 50, 60, 75, 80])
        frac = rng.choice([
            Fraction(1, 4), Fraction(2, 5), Fraction(3, 4), Fraction(3, 5),
            Fraction(1, 2), Fraction(3, 8), Fraction(5, 8), Fraction(2, 3),
            Fraction(4, 5), Fraction(5, 6), Fraction(7, 8), Fraction(1, 5),
        ])
        b1 = rng.choice([40, 50, 60, 80, 100, 120, 140, 150, 160, 180, 200, 240, 250])
        b2 = frac.denominator * rng.randint(8, 35)
        c = rng.randint(5, 65)
        stem = f"Hasil dari {pct}% × {b1} + ({frac.numerator}/{frac.denominator}) × {b2} - {c} adalah ..."
        if stem in seen_stems:
            continue
        val = Fraction(pct, 100) * b1 + frac * b2 - c
        ans = fmt_num(val)
        d_cands = [fmt_num(val + d) for d in [4, -4, 6, -6, 8, -8, 12, -10]]
        dists = unique_distractors(ans, d_cands)
        seen_stems.add(stem)
        opsi, kunci = pack_options(ans, dists, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Berhitung",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Hitung per suku:\n"
                f"• {pct}% × {b1} = {fmt_num(Fraction(pct, 100) * b1)}\n"
                f"• ({frac.numerator}/{frac.denominator}) × {b2} = {fmt_num(frac * b2)}\n"
                f"• Total akhir: {fmt_num(Fraction(pct, 100) * b1)} + {fmt_num(frac * b2)} - {c} = {ans}."
            ),
        }))
        break

    # 2. Aljabar Selisih Kuadrat (a^2 - b^2)
    while True:
        a = rng.randint(110, 320)
        b = rng.randint(45, a - 15)
        k_mul = rng.randint(2, 6)
        use_plus_den = rng.choice([True, False])
        if use_plus_den:
            offset = rng.randint(10, 80)
            stem = f"Nilai dari {k_mul} × ({a}² - {b}²) / ({a} + {b}) + {offset} adalah ..."
            val = k_mul * (a - b) + offset
            expl = f"Gunakan identitas (a² - b²) = (a - b)(a + b), sehingga menjadi {k_mul} × ({a} - {b}) + {offset} = {val}."
        else:
            offset = rng.randint(10, 75)
            stem = f"Nilai dari {k_mul} × ({a}² - {b}²) / ({a} - {b}) - {offset} adalah ..."
            val = k_mul * (a + b) - offset
            expl = f"Gunakan identitas (a² - b²) = (a - b)(a + b), sehingga menjadi {k_mul} × ({a} + {b}) - {offset} = {val}."
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = str(val)
        dists = unique_distractors(ans, [str(val + 10), str(val - 10), str(val + 2 * b), str(val - 20), str(val + 30)])
        opsi, kunci = pack_options(ans, dists, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Berhitung",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": expl,
        }))
        break

    # 3. Rotate Akar/Kubik vs Persentase Bertingkat
    if pkg_idx % 2 == 1:
        while True:
            x = rng.randint(12, 35)
            y = rng.randint(3, 12)
            m = rng.randint(2, 5)
            n = rng.randint(2, 6)
            z = rng.randint(4, 15)
            stem = f"Hasil dari {m} × √{x*x} + {n} × ∛{y**3} - {z}² adalah ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            val = m * x + n * y - z * z
            ans = str(val)
            dists = unique_distractors(ans, [str(val + 4), str(val - 4), str(val + 9), str(val - 9), str(val + 12)])
            opsi, kunci = pack_options(ans, dists, rng)
            items.append(attach_source({
                "subtest": "TIU",
                "kategori": "Numerik - Berhitung",
                "soal": stem,
                "svg": None,
                "opsi": opsi,
                "kunci": kunci,
                "skor": None,
                "pembahasan": (
                    f"• √{x*x} = {x}, ∛{y**3} = {y}, {z}² = {z*z}\n"
                    f"• Hitung: ({m} × {x}) + ({n} × {y}) - {z*z} = {m*x} + {n*y} - {z*z} = {val}."
                ),
            }))
            break
    else:
        while True:
            p1 = rng.choice([10, 20, 25, 30, 40, 50, 60, 75, 80])
            p2 = rng.choice([15, 20, 25, 30, 40, 50, 60, 80])
            base = rng.choice([400, 500, 600, 800, 1000, 1200, 1500, 1600, 2000, 2400])
            bonus = rng.randint(15, 95)
            stem = f"Nilai dari {p1}% dari ({p2}% dari {base}) + {bonus} adalah ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            val = Fraction(p1 * p2, 10000) * base + bonus
            ans = fmt_num(val)
            dists = unique_distractors(ans, [fmt_num(val + d) for d in [10, -10, 15, -15, 20, -25]])
            opsi, kunci = pack_options(ans, dists, rng)
            items.append(attach_source({
                "subtest": "TIU",
                "kategori": "Numerik - Berhitung",
                "soal": stem,
                "svg": None,
                "opsi": opsi,
                "kunci": kunci,
                "skor": None,
                "pembahasan": (
                    f"• {p2}% × {base} = {fmt_num(Fraction(p2, 100) * base)}\n"
                    f"• {p1}% × {fmt_num(Fraction(p2, 100) * base)} + {bonus} = {ans}."
                ),
            }))
            break

    return items


def gen_deret_classic_2(pkg_idx, rng, seen_stems):
    items = []

    # 1. Aritmetika Bertingkat or Kuadrat/Kubik Bergeser
    if pkg_idx % 2 == 1:
        while True:
            a0 = rng.randint(2, 25)
            d0 = rng.randint(2, 9)
            dd = rng.randint(2, 6)
            seq = [a0]
            for i in range(6):
                seq.append(seq[-1] + d0 + i * dd)
            shown = ", ".join(str(x) for x in seq[:-1])
            stem = f"Tentukan angka berikutnya pada barisan bilangan berikut:\n{shown}, ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = str(seq[-1])
            dists = unique_distractors(ans, [str(seq[-1] + x) for x in [-dd, dd, -2, 4, -6, 8]])
            opsi, kunci = pack_options(ans, dists, rng)
            diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 2)]
            items.append(attach_source({
                "subtest": "TIU",
                "kategori": "Numerik - Deret Angka",
                "soal": stem,
                "svg": None,
                "opsi": opsi,
                "kunci": kunci,
                "skor": None,
                "pembahasan": (
                    f"Selisih antar-suku membentuk pola bertingkat (+{dd} tiap langkah): {', '.join('+' + str(d) for d in diffs)}.\n"
                    f"Selisih berikutnya = +{d0 + 5 * dd}, sehingga {seq[-2]} + {d0 + 5 * dd} = {ans}."
                ),
            }))
            break
    else:
        while True:
            n0 = rng.randint(1, 8)
            use_cube = rng.choice([False, False, True])
            const_k = rng.randint(-12, 18)
            seq = [((n0 + i) ** (3 if use_cube else 2)) + const_k for i in range(6)]
            shown = ", ".join(str(x) for x in seq[:-1])
            stem = f"Lanjutan yang tepat untuk barisan bilangan berikut adalah ...\n{shown}, ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = str(seq[-1])
            dists = unique_distractors(ans, [str(seq[-1] + x) for x in [-4, 4, -7, 7, 11, -9]])
            opsi, kunci = pack_options(ans, dists, rng)
            pow_txt = "n³" if use_cube else "n²"
            c_txt = f"+ {const_k}" if const_k >= 0 else f"- {abs(const_k)}"
            items.append(attach_source({
                "subtest": "TIU",
                "kategori": "Numerik - Deret Angka",
                "soal": stem,
                "svg": None,
                "opsi": opsi,
                "kunci": kunci,
                "skor": None,
                "pembahasan": f"Setiap suku mengikuti rumus {pow_txt} {c_txt} untuk n mulai {n0}. Suku ke-6 (n = {n0+5}): {seq[-1]}.",
            }))
            break

    # 2. Dua Larik Selang-Seling
    while True:
        x0 = rng.randint(8, 38)
        dx = rng.randint(3, 12)
        y0 = rng.randint(60, 120)
        dy = -rng.randint(2, 9)
        seq = []
        for i in range(4):
            seq.append(x0 + i * dx)
            seq.append(y0 + i * dy)
        shown = ", ".join(str(x) for x in seq[:-2])
        stem = f"Tentukan dua angka lanjutan dari pola deret berikut:\n{shown}, ..., ..."
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = f"{seq[-2]}, {seq[-1]}"
        dists = unique_distractors(ans, [
            f"{seq[-2] + 2}, {seq[-1] - 2}",
            f"{seq[-2] - dx}, {seq[-1] + abs(dy)}",
            f"{seq[-2] + dx}, {seq[-1]}",
            f"{seq[-2] - 1}, {seq[-1] + 2}",
            f"{seq[-2] + 3}, {seq[-1] + 3}",
        ])
        opsi, kunci = pack_options(ans, dists, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Deret Angka",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Dua larik selang-seling:\n"
                f"• Larik ganjil selalu +{dx} → {seq[-4]} + {dx} = {seq[-2]}\n"
                f"• Larik genap selalu {dy} → {seq[-3]} {dy} = {seq[-1]}"
            ),
        }))
        break

    return items


def pack_xy_relation(x_val, y_val, rng, undetermined=False):
    if undetermined:
        ans = "Hubungan X dan Y tidak dapat ditentukan"
    elif x_val > y_val:
        ans = "X > Y"
    elif x_val < y_val:
        ans = "X < Y"
    else:
        ans = "X = Y"

    fourth = "2X = 3Y" if undetermined or (2 * x_val != 3 * y_val) else "X + Y = 0"
    if not undetermined and fourth == "X + Y = 0" and x_val + y_val == 0:
        fourth = "X = 2Y + 5"
    opts = ["X > Y", "X < Y", "X = Y", fourth, "Hubungan X dan Y tidak dapat ditentukan"]
    rng.shuffle(opts)
    opsi = {LETTERS[i]: opts[i] for i in range(5)}
    kunci = LETTERS[opts.index(ans)]
    return opsi, kunci, ans


def gen_perbandingan_classic_4(rng, seen_stems):
    items = []

    # 1. Persentase vs Pecahan
    while True:
        pct = rng.choice([15, 20, 25, 30, 35, 40, 45, 50, 60, 75, 80])
        bx = rng.choice([120, 160, 200, 240, 280, 320, 360, 400, 480, 500])
        den = rng.choice([4, 5, 8, 10])
        num = rng.randint(1, den - 1)
        by = den * rng.randint(15, 85)
        stem = f"Diketahui X = {pct}% dari {bx} dan Y = ({num}/{den}) dari {by}. Hubungan yang tepat antara X dan Y adalah ..."
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        x = Fraction(pct, 100) * bx
        y = Fraction(num, den) * by
        opsi, kunci, rel = pack_xy_relation(x, y, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": f"X = {fmt_num(x)} dan Y = {fmt_num(y)}, sehingga {rel}.",
        }))
        break

    # 2. Persamaan Linear (ax + b = c vs y)
    while True:
        a = rng.randint(2, 9)
        x_sol = rng.randint(4, 30)
        b = rng.randint(3, 25)
        c = a * x_sol + b
        delta = rng.choice([-4, -2, 0, 2, 4, 6])
        y_val = x_sol + delta
        stem = f"Jika {a}X + {b} = {c} dan Y = {y_val}, maka hubungan antara X dan Y adalah ..."
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        opsi, kunci, rel = pack_xy_relation(Fraction(x_sol), Fraction(y_val), rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": f"Dari {a}X + {b} = {c} diperoleh X = ({c} - {b}) / {a} = {x_sol}. Karena Y = {y_val}, maka {rel}.",
        }))
        break

    # 3. Geometri Luas / Keliling
    while True:
        s = rng.randint(8, 36)
        dw = rng.randint(1, 5)
        dh = rng.randint(1, 6)
        w = s - dw
        h = s + dh
        if w <= 2:
            continue
        stem = f"X adalah luas persegi dengan sisi {s} cm, sedangkan Y adalah luas persegi panjang {w} cm × {h} cm. Hubungan X dan Y adalah ..."
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        x = s * s
        y = w * h
        opsi, kunci, rel = pack_xy_relation(x, y, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": f"Luas persegi X = {s}² = {x} cm², luas persegi panjang Y = {w} × {h} = {y} cm², sehingga {rel}.",
        }))
        break

    # 4. Rasio Kecepatan Jarak Waktu
    while True:
        t1 = rng.choice([2, 3, 4, 5])
        v1 = rng.randint(40, 80)
        d1 = t1 * v1
        d2 = rng.choice([120, 150, 180, 210, 240, 270, 300, 360])
        t2 = rng.choice([2, 3, 4, 5, 6])
        if d2 % t2 != 0:
            continue
        v2 = d2 // t2
        stem = (
            f"Sebuah kendaraan X menempuh jarak {d1} km dalam {t1} jam, sedangkan kendaraan Y "
            f"menempuh jarak {d2} km dalam {t2} jam. Perbandingan kecepatan rata-rata X dan Y adalah ..."
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        opsi, kunci, rel = pack_xy_relation(v1, v2, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": f"Kecepatan X = {d1}/{t1} = {v1} km/jam dan kecepatan Y = {d2}/{t2} = {v2} km/jam, sehingga {rel}.",
        }))
        break

    return items


def gen_soal_cerita_classic_4(rng, seen_stems):
    items = []

    # 1. Kecepatan Berpapasan
    while True:
        cA, cB = rng.choice(CITIES)
        nA, nB = rng.choice(NAMES)
        va = rng.choice([40, 45, 50, 55, 60, 65, 70, 75])
        vb = rng.choice([40, 45, 50, 55, 60, 65, 70])
        vsum = va + vb
        t_quarters = rng.randint(4, 14)
        if (vsum * t_quarters) % 4 != 0:
            continue
        dist = (vsum * t_quarters) // 4
        t_min = t_quarters * 15
        start_hr = rng.randint(6, 10)
        m_hr, m_mn = divmod(start_hr * 60 + t_min, 60)
        stem = (
            f"Jarak antara Kota {cA} dan Kota {cB} adalah {dist} km. {nA} berangkat dari Kota {cA} pukul {start_hr:02d}.00 WIB "
            f"dengan kecepatan {va} km/jam, dan pada waktu sama {nB} berangkat dari Kota {cB} menuju Kota {cA} dengan kecepatan {vb} km/jam. "
            f"Pukul berapa mereka berpapasan?"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = f"{m_hr:02d}.{m_mn:02d} WIB"
        d_list = []
        for delta in [-30, -15, 15, 30, 45]:
            dh, dm = divmod(start_hr * 60 + t_min + delta, 60)
            d_list.append(f"{dh:02d}.{dm:02d} WIB")
        dists = unique_distractors(ans, d_list)
        opsi, kunci = pack_options(ans, dists, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": f"Waktu berpapasan t = {dist} / ({va} + {vb}) jam = {t_min} menit. Jadi mereka bertemu pukul {ans}.",
        }))
        break

    # 2. Perbandingan Berbalik Nilai (Tambahan Pekerja)
    while True:
        rem_real = rng.choice([6, 8, 9, 10, 12, 14, 15, 16, 18, 20])
        stop_days = rng.randint(2, 6)
        done_days = rng.randint(3, 10)
        rem_plan = rem_real + stop_days
        total_days = done_days + rem_plan
        g = math.gcd(rem_plan, rem_real)
        base_w = rem_real // g
        mult_w = rng.randint(2, 6)
        workers = base_w * mult_w
        if workers < 6 or workers > 60:
            continue
        new_workers = (workers * rem_plan) // rem_real
        added = new_workers - workers
        if added <= 0:
            continue
        proj = rng.choice([
            "pembangunan jembatan penghubung",
            "renovasi gedung pelayanan publik",
            "perbaikan jaringan irigasi",
            "pembangunan ruang arsip terpadu",
            "pengaspalan jalan akses kecamatan",
            "pemeliharaan gedung sekolah negeri",
        ])
        stem = (
            f"Proyek {proj} ditargetkan selesai dalam {total_days} hari oleh {workers} pekerja. "
            f"Setelah dikerjakan {done_days} hari, proyek terhenti {stop_days} hari karena kendala cuaca. "
            f"Berapa tambahan pekerja yang dibutuhkan agar proyek selesai tepat waktu?"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = f"{added} orang"
        dists = unique_distractors(ans, [f"{added + 2} orang", f"{max(1, added - 1)} orang", f"{added + 4} orang", f"{new_workers} orang", f"{added + 6} orang"])
        opsi, kunci = pack_options(ans, dists, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Sisa target = {rem_plan} hari ({workers} pekerja), sisa efektif = {rem_real} hari.\n"
                f"Pekerja total dibutuhkan = ({workers} × {rem_plan}) / {rem_real} = {new_workers} → tambahan = {added} orang."
            ),
        }))
        break

    # 3. Aritmatika Sosial (Diskon Ganda)
    while True:
        barang = rng.choice([
            "laptop kerja", "printer kantor", "kursi ergonomis", "meja arsip",
            "sepatu dinas", "tas ransel lapangan", "jaket kerja", "proyektor ruangan",
        ])
        harga_awal = rng.randint(4, 24) * 50000
        d1 = rng.choice([10, 15, 20, 25, 30])
        d2 = rng.choice([10, 15, 20, 25])
        if (harga_awal * (100 - d1) * (100 - d2)) % 10000 != 0:
            continue
        harga_akhir = (harga_awal * (100 - d1) * (100 - d2)) // 10000
        stem = (
            f"Harga banderol sebuah {barang} adalah {fmt_rp(harga_awal)}. Toko memberikan diskon ganda {d1}% + {d2}%. "
            f"Berapa harga yang harus dibayar pembeli?"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = fmt_rp(harga_akhir)
        wrong_naive = fmt_rp(harga_awal * (100 - d1 - d2) // 100)
        dists = unique_distractors(ans, [
            wrong_naive,
            fmt_rp(harga_akhir + 15000),
            fmt_rp(max(10000, harga_akhir - 15000)),
            fmt_rp(harga_akhir + 25000),
            fmt_rp(harga_akhir + 35000),
        ])
        opsi, kunci = pack_options(ans, dists, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"• Setelah diskon {d1}%: {fmt_rp(harga_awal * (100 - d1) // 100)}\n"
                f"• Setelah diskon tambahan {d2}%: {ans}."
            ),
        }))
        break

    # 4. Rata-Rata Gabungan
    while True:
        n1 = rng.randint(12, 32)
        n2 = rng.randint(8, 24)
        avg1 = rng.randint(68, 86)
        avg2 = rng.randint(72, 92)
        if avg1 == avg2:
            continue
        total_n = n1 + n2
        total_sum = n1 * avg1 + n2 * avg2
        if total_sum % total_n != 0:
            continue
        avg_all = total_sum // total_n
        stem = (
            f"Nilai rata-rata tryout {n1} peserta di Kelas A adalah {avg1}, sedangkan rata-rata {n2} peserta di Kelas B adalah {avg2}. "
            f"Berapa rata-rata gabungan seluruh {total_n} peserta tersebut?"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = str(avg_all)
        dists = unique_distractors(ans, [str(avg_all + 1), str(avg_all - 1), str(avg_all + 2), str(avg_all - 2), str((avg1 + avg2) // 2 + 3)])
        opsi, kunci = pack_options(ans, dists, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": f"Rata-rata gabungan = ({n1}×{avg1} + {n2}×{avg2}) / ({n1}+{n2}) = {total_sum} / {total_n} = {avg_all}.",
        }))
        break

    return items


# ---------------------------------------------------------
# Baseline Loader (Idempotent from raw/p01..p10)
# ---------------------------------------------------------

def load_raw_master_baseline():
    masters = []
    for idx, (pkg_id, code, title, difficulty, desc) in enumerate(PACKAGE_META, start=1):
        prefix = f"p{idx:02d}"
        with open(os.path.join(RAW_DIR, f"{prefix}_twk.json"), "r", encoding="utf-8") as f:
            twk = json.load(f)
        with open(os.path.join(RAW_DIR, f"{prefix}_tiu_v.json"), "r", encoding="utf-8") as f:
            tiu_v = json.load(f)
        with open(os.path.join(RAW_DIR, f"{prefix}_tiu_mf.json"), "r", encoding="utf-8") as f:
            tiu_mf = json.load(f)
        with open(os.path.join(RAW_DIR, f"{prefix}_tkp.json"), "r", encoding="utf-8") as f:
            tkp = json.load(f)

        for i, q in enumerate(twk, start=1):
            q["id"] = f"P{idx:02d}-TWK-{i:02d}"
            q["subtest"] = "TWK"
            attach_source(q)
        for i, q in enumerate(tiu_v, start=1):
            q["id"] = f"P{idx:02d}-TIU-{i:02d}"
            q["subtest"] = "TIU"
            attach_source(q)
        for i, q in enumerate(tiu_mf, start=11):
            q["id"] = f"P{idx:02d}-TIU-{i:02d}"
            q["subtest"] = "TIU"
            attach_source(q)
        for i, q in enumerate(tkp, start=1):
            q["id"] = f"P{idx:02d}-TKP-{i:02d}"
            q["subtest"] = "TKP"
            attach_source(q)

        masters.append({
            "pkg_idx": idx,
            "id": pkg_id,
            "code": code,
            "title": title,
            "difficulty": difficulty,
            "description": desc,
            "twk": twk,
            "tiu_v": tiu_v,
            "tiu_mf": tiu_mf,
            "tkp": tkp,
        })
    return masters


def build_prose_pools(masters):
    pools = {}
    for m in masters:
        for q in m["twk"] + m["tiu_v"] + m["tkp"]:
            key = (q["subtest"], q["kategori"])
            pools.setdefault(key, []).append(q)
    return pools


def pick_balanced(pool, quota, pkg_idx, tracker, rng):
    candidates = list(pool)
    rng.shuffle(candidates)
    candidates.sort(key=lambda q: (tracker[q["id"]]["count"], tracker[q["id"]]["last_pkg"]))
    picked = candidates[:quota]
    for q in picked:
        tracker[q["id"]]["count"] += 1
        tracker[q["id"]]["last_pkg"] = pkg_idx
    return picked


def main():
    masters = load_raw_master_baseline()
    prose_pools = build_prose_pools(masters)

    # Trackers
    tracker = {}
    for items in prose_pools.values():
        for q in items:
            tracker[q["id"]] = {"count": 0, "last_pkg": 0}

    arg_tracker = {i: {"count": 0, "last_pkg": 0} for i in range(len(ARGUMEN_POOL))}
    seen_math_stems = set()

    def pick_argumen_item(pkg_idx, rng):
        idxs = list(range(len(ARGUMEN_POOL)))
        rng.shuffle(idxs)
        idxs.sort(key=lambda i: (arg_tracker[i]["count"], arg_tracker[i]["last_pkg"]))
        chosen_idx = idxs[0]
        arg_tracker[chosen_idx]["count"] += 1
        arg_tracker[chosen_idx]["last_pkg"] = pkg_idx
        qc = copy.deepcopy(ARGUMEN_POOL[chosen_idx])
        qc["masterId"] = f"ARG-{chosen_idx + 1:02d}"
        return qc

    manifest_packages = []

    # 1. Build Paket 01..10 (Master Inti + 8 new TIU HOTS 2026 variations)
    for m in masters:
        pkg_idx = m["pkg_idx"]
        rng = random.Random(20269900 + pkg_idx * 7919)

        # Pick 2 existing Analitis + 1 Memperkuat/Memperlemah Argumen
        silogisme = [copy.deepcopy(q) for q in m["tiu_v"] if q["kategori"] == "Verbal - Silogisme"]
        induktif = [copy.deepcopy(q) for q in m["tiu_v"] if q["kategori"] == "Verbal - Penalaran Induktif"]
        analitis_raw = [copy.deepcopy(q) for q in m["tiu_v"] if q["kategori"] == "Verbal - Penalaran Analitis"]
        analitis_kept = analitis_raw[:2] + [pick_argumen_item(pkg_idx, rng)]

        # Slice existing TIU Numerik & replace exact slots with the 7 new HOTS 2026 types
        mf = m["tiu_mf"]
        ber_raw = [copy.deepcopy(q) for q in mf if q["kategori"] == "Numerik - Berhitung"]
        der_raw = [copy.deepcopy(q) for q in mf if q["kategori"] == "Numerik - Deret Angka"]
        perb_raw = [copy.deepcopy(q) for q in mf if q["kategori"] == "Numerik - Perbandingan Kuantitatif"]
        cer_raw = [copy.deepcopy(q) for q in mf if q["kategori"] == "Numerik - Soal Cerita"]
        fig_raw = [copy.deepcopy(q) for q in mf if q["kategori"].startswith("Figural")]

        for q in ber_raw[:3] + der_raw[:2] + perb_raw[:4] + cer_raw[:4]:
            seen_math_stems.add(q["soal"])

        ber_all = ber_raw[:3] + [
            gen_estimasi_pecahan(rng, seen_math_stems),
            gen_pasangan_perkalian_sama(rng, seen_math_stems),
        ]
        der_all = der_raw[:2] + [
            gen_pola_tabel_3kolom(pkg_idx, rng, seen_math_stems),
            gen_pola_tabel_suku(pkg_idx, rng, seen_math_stems),
            gen_deret_tabel_3x3(pkg_idx, rng, seen_math_stems),
        ]
        perb_all = perb_raw[:4] + [gen_kelengkapan_data(pkg_idx, rng, seen_math_stems)]
        cer_all = cer_raw[:4] + [gen_optimalisasi_biaya(pkg_idx, rng, seen_math_stems)]

        tiu_list = silogisme + induktif + analitis_kept + ber_all + der_all + perb_all + cer_all + fig_raw

        combined = []
        for i, q in enumerate(copy.deepcopy(m["twk"]), start=1):
            q["id"] = f"P{pkg_idx:02d}-TWK-{i:02d}"
            q["subtest"] = "TWK"
            attach_source(q)
            combined.append(q)
        for i, q in enumerate(tiu_list, start=1):
            q["id"] = f"P{pkg_idx:02d}-TIU-{i:02d}"
            q["subtest"] = "TIU"
            attach_source(q)
            combined.append(q)
        for i, q in enumerate(copy.deepcopy(m["tkp"]), start=1):
            q["id"] = f"P{pkg_idx:02d}-TKP-{i:02d}"
            q["subtest"] = "TKP"
            attach_source(q)
            combined.append(q)

        pkg_obj = {
            "id": m["id"],
            "code": m["code"],
            "title": m["title"],
            "difficulty": m["difficulty"],
            "tier": "master",
            "series": 1,
            "description": m["description"],
            "durationMinutes": 100,
            "counts": {"TWK": 30, "TIU": 35, "TKP": 45, "total": 110},
            "questions": combined,
        }
        with open(os.path.join(DATA_DIR, f"{m['id']}.json"), "w", encoding="utf-8") as f:
            json.dump(pkg_obj, f, ensure_ascii=False, indent=2)

        manifest_packages.append({
            "id": m["id"],
            "code": m["code"],
            "title": m["title"],
            "difficulty": m["difficulty"],
            "tier": "master",
            "series": 1,
            "description": m["description"],
            "file": f"{m['id']}.json",
            "durationMinutes": 100,
            "counts": {"TWK": 30, "TIU": 35, "TKP": 45, "total": 110},
        })

    # 2. Build Paket 11..100 (Latihan Lintas Bank + 100% Brand-New Numerik/Figural + 8 HOTS 2026 Variations)
    for pkg_idx in range(11, 101):
        pkg_id = f"paket-{pkg_idx:02d}"
        code = f"Paket {pkg_idx:02d}"
        series = ((pkg_idx - 1) // 10) + 1
        series_name = SERIES_NAMES[series]
        tema = TEMA_POOL[(pkg_idx - 1) % len(TEMA_POOL)]
        title = f"{series_name}: {tema}"
        difficulty = DIFFICULTY_CYCLE[(pkg_idx - 1) % len(DIFFICULTY_CYCLE)]
        desc = (
            f"Seri {series} ({code}) memuat 20 soal TIU Numerik baru (termasuk Estimasi, Perkalian Sama, Kelengkapan Data, Tabel Pola & Optimalisasi), "
            f"5 Figural SVG, Penalaran Memperkuat/Memperlemah Argumen, serta TWK & TKP terkurasi KepmenPANRB No. 674/2026."
        )

        rng = random.Random(20260000 + pkg_idx * 104729)

        twk_list = []
        for kat, quota in EXPECTED_TWK.items():
            for q in pick_balanced(prose_pools[("TWK", kat)], quota, pkg_idx, tracker, rng):
                qc = copy.deepcopy(q)
                qc["masterId"] = q["id"]
                twk_list.append(qc)

        tiu_v_list = []
        for kat, quota in EXPECTED_TIU.items():
            if kat == "Verbal - Penalaran Analitis":
                for q in pick_balanced(prose_pools[("TIU", kat)], 2, pkg_idx, tracker, rng):
                    qc = copy.deepcopy(q)
                    qc["masterId"] = q["id"]
                    tiu_v_list.append(qc)
                tiu_v_list.append(pick_argumen_item(pkg_idx, rng))
            elif kat.startswith("Verbal"):
                for q in pick_balanced(prose_pools[("TIU", kat)], quota, pkg_idx, tracker, rng):
                    qc = copy.deepcopy(q)
                    qc["masterId"] = q["id"]
                    tiu_v_list.append(qc)

        tkp_list = []
        for kat, quota in EXPECTED_TKP.items():
            for q in pick_balanced(prose_pools[("TKP", kat)], quota, pkg_idx, tracker, rng):
                qc = copy.deepcopy(q)
                qc["masterId"] = q["id"]
                tkp_list.append(qc)

        # 20 Brand-new TIU Numerik = 13 classic + 7 new HOTS 2026 variations
        tiu_num_list = (
            gen_berhitung_classic_3(pkg_idx, rng, seen_math_stems)
            + [gen_estimasi_pecahan(rng, seen_math_stems), gen_pasangan_perkalian_sama(rng, seen_math_stems)]
            + gen_deret_classic_2(pkg_idx, rng, seen_math_stems)
            + [
                gen_pola_tabel_3kolom(pkg_idx, rng, seen_math_stems),
                gen_pola_tabel_suku(pkg_idx, rng, seen_math_stems),
                gen_deret_tabel_3x3(pkg_idx, rng, seen_math_stems),
            ]
            + gen_perbandingan_classic_4(rng, seen_math_stems)
            + [gen_kelengkapan_data(pkg_idx, rng, seen_math_stems)]
            + gen_soal_cerita_classic_4(rng, seen_math_stems)
            + [gen_optimalisasi_biaya(pkg_idx, rng, seen_math_stems)]
        )
        tiu_fig_list = [attach_source(q) for q in generate_package_figural(pkg_idx, rng)]

        tiu_list = tiu_v_list + tiu_num_list + tiu_fig_list

        combined = []
        for i, q in enumerate(twk_list, start=1):
            q["id"] = f"P{pkg_idx:02d}-TWK-{i:02d}"
            q["subtest"] = "TWK"
            combined.append(q)
        for i, q in enumerate(tiu_list, start=1):
            q["id"] = f"P{pkg_idx:02d}-TIU-{i:02d}"
            q["subtest"] = "TIU"
            combined.append(q)
        for i, q in enumerate(tkp_list, start=1):
            q["id"] = f"P{pkg_idx:02d}-TKP-{i:02d}"
            q["subtest"] = "TKP"
            combined.append(q)

        pkg_obj = {
            "id": pkg_id,
            "code": code,
            "title": title,
            "difficulty": difficulty,
            "tier": "latihan",
            "series": series,
            "description": desc,
            "durationMinutes": 100,
            "counts": {"TWK": 30, "TIU": 35, "TKP": 45, "total": 110},
            "questions": combined,
        }
        with open(os.path.join(DATA_DIR, f"{pkg_id}.json"), "w", encoding="utf-8") as f:
            json.dump(pkg_obj, f, ensure_ascii=False, indent=2)

        manifest_packages.append({
            "id": pkg_id,
            "code": code,
            "title": title,
            "difficulty": difficulty,
            "tier": "latihan",
            "series": series,
            "description": desc,
            "file": f"{pkg_id}.json",
            "durationMinutes": 100,
            "counts": {"TWK": 30, "TIU": 35, "TKP": 45, "total": 110},
        })

    # Write manifest.json
    manifest_sources = copy.deepcopy(MANIFEST_SOURCES)
    manifest_sources[1]["items"] = [
        "Bank soal memuat 100 paket (11.000 slot butir soal) terdiri dari 3.380 butir unik: Paket 01–10 (Inti + variasi TIU HOTS 2026) dan Paket 11–100 (TIU Numerik, Pola Tabel/3×3, Kelengkapan Data, Optimalisasi Biaya, Figural SVG & Memperkuat/Memperlemah Argumen baru), mengacu portal edukasi CPNS:"
    ]
    manifest_sources[1]["links"].extend([
        {"label": "Latsolia", "url": "https://latsolia.com"},
        {"label": "BerkarirASN", "url": "https://berkarirasn.id"},
    ])
    manifest = {
        "title": "Tryout SKD CPNS 2026 — 100 Paket CAT Auto-Flip",
        "regulation": "KepmenPANRB No. 674 Tahun 2026",
        "totalPackages": 100,
        "totalQuestions": 11000,
        "uniqueOriginals": 3380,
        "sources": manifest_sources,
        "packages": manifest_packages,
    }
    with open(os.path.join(DATA_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    # Comprehensive validation across ALL 100 packages (11,000 questions)
    errors = []
    signatures = set()
    tkp_total = 0
    tkp_longest_5 = 0
    arg_total = 0
    arg_longest_k = 0
    all_numerik_keys = set()

    for idx in range(1, 101):
        pkg_id = f"paket-{idx:02d}"
        fp = os.path.join(DATA_DIR, f"{pkg_id}.json")
        if not os.path.exists(fp):
            errors.append(f"Missing {fp}")
            continue
        with open(fp, "r", encoding="utf-8") as f:
            pkg = json.load(f)
        qs = pkg.get("questions", [])
        if len(qs) != 110:
            errors.append(f"[{pkg_id}] Expected 110 questions, got {len(qs)}")
            continue

        twk_c, tiu_c, tkp_c = {}, {}, {}
        sig_ids = []
        for q in qs:
            validate_question(q, pkg_id, errors)
            sub = q["subtest"]
            kat = q["kategori"]
            sig_ids.append(q.get("masterId") or q["id"])
            if sub == "TWK":
                twk_c[kat] = twk_c.get(kat, 0) + 1
            elif sub == "TIU":
                tiu_c[kat] = tiu_c.get(kat, 0) + 1
                if kat.startswith("Numerik"):
                    all_numerik_keys.add((q["soal"], q.get("svg") or "", tuple(sorted(q["opsi"].values()))))
                if str(q.get("masterId", "")).startswith("ARG-"):
                    arg_total += 1
                    lens = {l: len(q["opsi"][l]) for l in LETTERS}
                    if lens[q["kunci"]] == max(lens.values()):
                        arg_longest_k += 1
            elif sub == "TKP":
                tkp_c[kat] = tkp_c.get(kat, 0) + 1
                tkp_total += 1
                lens = {l: len(q["opsi"][l]) for l in LETTERS}
                if lens[q["kunci"]] == max(lens.values()):
                    tkp_longest_5 += 1

        if twk_c != EXPECTED_TWK:
            errors.append(f"[{pkg_id}] TWK mismatch: {twk_c}")
        if tiu_c != EXPECTED_TIU:
            errors.append(f"[{pkg_id}] TIU mismatch: {tiu_c}")
        if tkp_c != EXPECTED_TKP:
            errors.append(f"[{pkg_id}] TKP mismatch: {tkp_c}")

        sig = tuple(sorted(sig_ids))
        if sig in signatures:
            errors.append(f"[{pkg_id}] Duplicate package composition signature!")
        signatures.add(sig)

    arg_usages = [v["count"] for v in arg_tracker.values()]
    print(f"Manifest packages: {len(manifest_packages)}")
    print(f"Unique TIU Numerik items across ALL 100 packages: {len(all_numerik_keys)} / 2000")
    print(f"ARGUMEN_POOL usage across 100 packages: min={min(arg_usages)}, max={max(arg_usages)}, longest==key: {arg_longest_k}/{arg_total} ({arg_longest_k/arg_total*100:.1f}%)")
    print(f"TKP longest==5 rate across 100 packages: {tkp_longest_5}/{tkp_total} ({tkp_longest_5/tkp_total*100:.1f}%)")

    if len(all_numerik_keys) != 2000:
        errors.append(f"Expected 2000 unique TIU Numerik items across 100 packages, got {len(all_numerik_keys)}")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:25]:
            print(" -", e)
        sys.exit(1)

    print("ALL 100 PACKAGES (11,000 QUESTIONS) WITH 8 HOTS 2026 VARIATIONS VALIDATED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
