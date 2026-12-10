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
from hots_tiu_verbal_bank import HOTS_TIU_VERBAL_BANK
from hots_tkp_bank import HOTS_TKP_BANK
from hots_twk_bank import HOTS_TWK_BANK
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
    2: "Penguatan Analisis Kritis",
    3: "Eksplorasi Penalaran HOTS",
    4: "Simulasi Ketepatan Waktu",
    5: "Pemantapan HOTS Berjenjang",
    6: "Latihan Intensif Lintas Materi",
    7: "Uji Ketahanan Berpikir Kritis",
    8: "Simulasi Standar CAT BKN",
    9: "Gladi Pra-Final SKD 2026",
    10: "Tantangan Final HOTS 2026",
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
    "Evaluasi Terpadu HOTS TWK, TIU & TKP",
]

DIFFICULTY_CYCLE = ["Menengah", "HOTS", "HOTS", "HOTS+", "HOTS+", "Prediksi 2026"]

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

def gen_berhitung_hots_3(pkg_idx, rng, seen_stems):
    """3 soal Berhitung HOTS per paket (aljabar kubik/kuadrat, pecahan bersarang, eksponen/akar)."""
    items = []

    # 1. Operasi Pecahan-Persentase Bersarang & Desimal
    while True:
        f1 = rng.choice([Fraction(3, 4), Fraction(2, 5), Fraction(5, 8), Fraction(3, 8), Fraction(5, 6), Fraction(7, 8)])
        f2 = rng.choice([Fraction(1, 3), Fraction(2, 3), Fraction(3, 5), Fraction(4, 5), Fraction(1, 4)])
        p1 = rng.choice([15, 20, 25, 30, 35, 40, 45, 60, 75])
        b1 = f1.denominator * rng.randint(10, 36)
        b2 = f2.denominator * rng.randint(8, 28)
        b3 = rng.choice([120, 160, 200, 240, 280, 320, 400, 480])
        div_k = rng.choice([2, 3, 4, 5])
        num_total = f1 * b1 - f2 * b2 + Fraction(p1, 100) * b3
        if num_total <= 0 or num_total.denominator != 1 or int(num_total) % div_k != 0:
            continue
        val = int(num_total) // div_k
        stem = f"Hasil dari [({f1.numerator}/{f1.denominator}) × {b1} - ({f2.numerator}/{f2.denominator}) × {b2} + {p1}% × {b3}] : {div_k} adalah ..."
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = str(val)
        trap_plus = int(f1 * b1 + f2 * b2 + Fraction(p1, 100) * b3) // div_k
        dists = unique_distractors(ans, [str(val + d) for d in [-6, 6, -4, 4, 9]] + [str(trap_plus)])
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
                f"Hitung tiap komponen dalam kurung siku lebih dahulu:\n"
                f"• ({f1.numerator}/{f1.denominator}) × {b1} = {f1 * b1}; ({f2.numerator}/{f2.denominator}) × {b2} = {f2 * b2}; {p1}% × {b3} = {Fraction(p1, 100) * b3}\n"
                f"• Total dalam kurung = {num_total}, lalu dibagi {div_k} menghasilkan {ans}."
            ),
        }))
        break

    # 2. Identitas Aljabar Kompleks ((a^3 - b^3)/(a^2+ab+b^2) atau (a+b)^2 - (a-b)^2)
    while True:
        if rng.choice([True, False]):
            a = rng.randint(48, 125)
            b = rng.randint(15, a - 12)
            c = rng.randint(25, 85)
            d = rng.randint(8, c - 5)
            k_mul = rng.randint(2, 5)
            stem = f"Nilai dari {k_mul} × ({a}³ - {b}³) / ({a}² + {a}×{b} + {b}²) - ({c}² - {d}²) / ({c} - {d}) adalah ..."
            if stem in seen_stems:
                continue
            val = k_mul * (a - b) - (c + d)
            expl = (
                f"Gunakan identitas aljabar (a³ - b³)/(a² + ab + b²) = (a - b) dan (c² - d²)/(c - d) = (c + d):\n"
                f"= {k_mul} × ({a} - {b}) - ({c} + {d}) = {k_mul * (a - b)} - {c + d} = {val}."
            )
        else:
            a = rng.randint(14, 42)
            b = rng.randint(6, a - 3)
            c = rng.randint(20, 120)
            stem = f"Jika P = ({a} + {b})² - ({a} - {b})² - {c}, maka nilai P adalah ..."
            if stem in seen_stems:
                continue
            val = 4 * a * b - c
            expl = f"Gunakan identitas (a + b)² - (a - b)² = 4ab, sehingga P = 4 × {a} × {b} - {c} = {4 * a * b} - {c} = {val}."
        seen_stems.add(stem)
        ans = str(val)
        dists = unique_distractors(ans, [str(val + 12), str(val - 12), str(val + 2 * b), str(val - 24), str(val + 18)])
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

    # 3. Eksponen Basis Sama & Kombinasi Akar
    if pkg_idx % 2 == 1:
        while True:
            p = rng.randint(4, 11)
            q = rng.randint(2, 6)
            r = rng.randint(1, 4)
            net_exp = p + 2 * q - 3 * r
            if not (3 <= net_exp <= 9):
                continue
            k_add = rng.randint(15, 95) * rng.choice([1, -1])
            sign = "+" if k_add >= 0 else "-"
            stem = f"Hasil dari (2^{p} × 4^{q}) / 8^{r} {sign} {abs(k_add)} adalah ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            val = (2 ** net_exp) + k_add
            ans = str(val)
            dists = unique_distractors(ans, [str(val + 8), str(val - 8), str((2 ** (net_exp - 1)) + k_add), str(val + 16), str(val - 16)])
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
                    f"Ubah ke basis 2: 4^{q} = 2^{2*q} dan 8^{r} = 2^{3*r}.\n"
                    f"Pangkat akhir = {p} + {2*q} - {3*r} = {net_exp} → 2^{net_exp} = {2**net_exp}, "
                    f"lalu {2**net_exp} {sign} {abs(k_add)} = {val}."
                ),
            }))
            break
    else:
        while True:
            x = rng.randint(14, 34)
            y = rng.randint(4, 11)
            m = rng.randint(2, 5)
            n = rng.randint(2, 5)
            d_div = rng.choice([2, 3, 4, 5])
            inner = m * x - n * y
            if inner <= 10 or (inner * inner) % d_div != 0:
                continue
            k_off = rng.randint(10, 60)
            val = (inner * inner) // d_div + k_off
            stem = f"Nilai dari ({m}×√{x*x} - {n}×∛{y**3})² / {d_div} + {k_off} adalah ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = str(val)
            dists = unique_distractors(ans, [str(val + 10), str(val - 10), str(val + 25), str(val - 20), str(val + 15)])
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
                    f"• √{x*x} = {x} dan ∛{y**3} = {y}, sehingga {m}×{x} - {n}×{y} = {inner}.\n"
                    f"• ({inner}²) / {d_div} + {k_off} = {inner*inner // d_div} + {k_off} = {val}."
                ),
            }))
            break

    return items


def gen_deret_hots_2(pkg_idx, rng, seen_stems):
    """2 soal Deret Angka HOTS per paket (3-tingkat / Fibonacci-geser / operasi berselang + dua larik non-linear)."""
    items = []

    # 1. Single-sequence HOTS (rotate 3 families)
    fam = pkg_idx % 3
    if fam == 0:
        # Shifted Fibonacci: U(k) = U(k-1) + U(k-2) + c
        while True:
            u1 = rng.randint(2, 12)
            u2 = rng.randint(u1 + 1, u1 + 14)
            c = rng.choice([-3, -2, -1, 1, 2, 3, 4])
            seq = [u1, u2]
            for _ in range(5):
                seq.append(seq[-1] + seq[-2] + c)
            if seq[-1] > 450 or min(seq) <= 0:
                continue
            shown = ", ".join(str(x) for x in seq[:-1])
            stem = f"Tentukan suku berikutnya yang tepat pada barisan bilangan berikut:\n{shown}, ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = str(seq[-1])
            dists = unique_distractors(ans, [str(seq[-1] + d) for d in [-c if c != 0 else -2, 2, -3, 5, -5, 8]])
            opsi, kunci = pack_options(ans, dists, rng)
            c_txt = f"+ {c}" if c > 0 else f"- {abs(c)}"
            items.append(attach_source({
                "subtest": "TIU",
                "kategori": "Numerik - Deret Angka",
                "soal": stem,
                "svg": None,
                "opsi": opsi,
                "kunci": kunci,
                "skor": None,
                "pembahasan": (
                    f"Pola penjumlahan dua suku sebelumnya dengan konstanta geser ({c_txt}): U(k) = U(k-1) + U(k-2) {c_txt}.\n"
                    f"Maka suku berikutnya = {seq[-2]} + {seq[-3]} {c_txt} = {ans}."
                ),
            }))
            break
    elif fam == 1:
        # Alternating multiply-m ± d: U_{i+1} = m*U_i + (+d on even i, -d on odd i)
        while True:
            u0 = rng.randint(2, 24)
            m_fac = rng.choice([2, 2, 3])
            d = rng.randint(1, 9)
            seq = [u0]
            for i in range(5):
                nxt = m_fac * seq[-1] + (d if i % 2 == 0 else -d)
                seq.append(nxt)
            if seq[-1] > 1200:
                continue
            shown = ", ".join(str(x) for x in seq[:-1])
            stem = f"Lanjutan paling tepat dari deret operasi berselang berikut adalah ...\n{shown}, ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = str(seq[-1])
            dists = unique_distractors(ans, [str(m_fac * seq[-2] + d), str(seq[-1] - 2), str(seq[-1] + 4), str(seq[-1] - 4), str(seq[-1] + 2 * d)])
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
                    f"Pola bergantian tiap langkah: (×{m_fac} + {d}), lalu (×{m_fac} - {d}), berulang konsisten.\n"
                    f"Langkah terakhir adalah ×{m_fac} + {d} (indeks genap 4) → {m_fac}×{seq[-2]} + {d} = {ans}."
                ),
            }))
            break
    else:
        # 3rd-order constant difference (7 terms shown, ask 8th)
        while True:
            a0 = rng.randint(2, 16)
            d1 = rng.randint(2, 6)
            dd1 = rng.randint(1, 4)
            ddd = rng.choice([1, 2])
            seq = [a0]
            cur_d = d1
            cur_dd = dd1
            for _ in range(7):
                seq.append(seq[-1] + cur_d)
                cur_d += cur_dd
                cur_dd += ddd
            if seq[-1] > 480:
                continue
            shown = ", ".join(str(x) for x in seq[:-1])
            stem = f"Tentukan bilangan lanjutan dari barisan bertingkat berikut:\n{shown}, ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = str(seq[-1])
            dists = unique_distractors(ans, [str(seq[-1] + d) for d in [-ddd, ddd, -4, 4, -7, 8]])
            opsi, kunci = pack_options(ans, dists, rng)
            d_list = [seq[i + 1] - seq[i] for i in range(len(seq) - 2)]
            items.append(attach_source({
                "subtest": "TIU",
                "kategori": "Numerik - Deret Angka",
                "soal": stem,
                "svg": None,
                "opsi": opsi,
                "kunci": kunci,
                "skor": None,
                "pembahasan": (
                    f"Selisih tingkat ke-1 adalah {', '.join('+'+str(x) for x in d_list)}; "
                    f"selisih tingkat ke-2 bertambah konstan +{ddd} pada tiap langkah (bertingkat 3).\n"
                    f"Dengan meneruskan beda tingkat ke-3 (+{ddd}), suku ke-8 = {ans}."
                ),
            }))
            break

    # 2. Dua Larik Non-Linear (larik ganjil bertingkat kuadratik, larik genap selisih/geometri turun)
    while True:
        x0 = rng.randint(3, 18)
        dx = rng.randint(2, 6)
        ddx = rng.randint(2, 4)
        lx = [x0]
        step_x = dx
        for _ in range(3):
            lx.append(lx[-1] + step_x)
            step_x += ddx

        y0 = rng.randint(90, 180)
        dy = rng.randint(5, 13)
        ly = [y0 - i * dy for i in range(4)]
        if min(ly) <= 5:
            continue
        seq = []
        for i in range(4):
            seq.append(lx[i])
            seq.append(ly[i])
        shown = ", ".join(str(x) for x in seq[:-2])
        stem = f"Tentukan dua angka lanjutan yang tepat dari pola dua larik berikut:\n{shown}, ..., ..."
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = f"{seq[-2]}, {seq[-1]}"
        dists = unique_distractors(ans, [
            f"{seq[-2] - ddx}, {seq[-1]}",
            f"{seq[-2] + 2}, {seq[-1] - dy}",
            f"{seq[-2] - dx}, {seq[-1] + dy}",
            f"{seq[-2] + ddx}, {seq[-1] - 2}",
            f"{seq[-2]}, {seq[-1] - dy}",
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
                f"Dua larik saling bebas:\n"
                f"• Larik ganjil berpola selisih bertingkat (+{ddx} tiap lompatan): {', '.join(str(z) for z in lx[:3])} → +{step_x - ddx} = {seq[-2]}.\n"
                f"• Larik genap turun konstan (-{dy}): {ly[2]} - {dy} = {seq[-1]}."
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


def gen_perbandingan_hots_4(rng, seen_stems):
    """4 soal Perbandingan Kuantitatif HOTS (pertidaksamaan berjebakan, persen berantai, bentuk akar/eksponen, kecepatan rata-rata harmonik)."""
    items = []

    # 1. Pertidaksamaan Kuadrat & Kasus Tak Dapat Ditentukan (45% undetermined, 55% constrained positive)
    while True:
        is_undetermined = rng.random() < 0.45
        if is_undetermined:
            a = rng.randint(3, 24)
            c = rng.randint(-a + 2, a - 1) if a > 3 else 1
            mode = rng.choice(["gt", "eq"])
            if mode == "gt":
                stem = f"Diketahui bilangan real x memenuhi x² > {a * a}. Jika X = x dan Y = {c}, maka hubungan X dan Y adalah ..."
                expl = f"Dari x² > {a*a}, nilai x bisa positif (x > {a} > {c} → X > Y) atau negatif (x < -{a} < {c} → X < Y). Maka hubungan tidak dapat ditentukan."
            else:
                shift_y = c + rng.randint(1, max(2, a - 1))
                stem = f"Diketahui (x - {c})² = {a * a} untuk x bilangan real. Jika X = x dan Y = {shift_y}, maka hubungan antara X dan Y adalah ..."
                expl = f"Akarnya adalah x = {c + a} (> {shift_y}) atau x = {c - a} (< {shift_y}), sehingga X > Y atau X < Y sama-sama mungkin (tidak dapat ditentukan)."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            opsi, kunci, rel = pack_xy_relation(0, 0, rng, undetermined=True)
        else:
            r1 = rng.randint(4, 15)
            delta = rng.randint(2, 6)
            r2 = -rng.randint(2, 9)
            b_coef = -(r1 + r2)
            c_coef = r1 * r2
            y_val = r1 + rng.choice([-2, 0, 2, 3])
            b_str = f"- {abs(b_coef)}x" if b_coef < 0 else f"+ {b_coef}x"
            stem = f"Untuk x > 0 yang memenuhi x² {b_str} - {abs(c_coef)} = 0, tetapkan X = x dan Y = {y_val}. Hubungan X dan Y adalah ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            opsi, kunci, rel = pack_xy_relation(r1, y_val, rng, undetermined=False)
            expl = f"Faktorisasi (x - {r1})(x + {abs(r2)}) = 0 memberi x = {r1} (memenuhi syarat x > 0) atau x = {r2} (ditolak). Jadi X = {r1}, Y = {y_val} → {rel}."
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": expl,
        }))
        break

    # 2. Persentase Berantai (+p% lalu -q% vs Perubahan Langsung)
    while True:
        base = rng.choice([80, 100, 120, 140, 150, 160, 180, 200, 240, 250, 280, 300, 320, 360, 400, 450, 500, 600])
        p_up = rng.choice([10, 15, 20, 25, 30, 35, 40])
        p_dn = rng.choice([10, 15, 20, 25, 30])
        y_adj = p_up - p_dn + rng.choice([-4, -2, 0, 2, 4])
        stem = (
            f"Nilai X diperoleh setelah bilangan {base} dinaikkan {p_up}% lalu hasilnya diturunkan {p_dn}%. "
            f"Sementara nilai Y adalah hasil perubahan langsung sebesar {'+' if y_adj >= 0 else ''}{y_adj}% dari {base}. "
            f"Hubungan yang tepat antara X dan Y adalah ..."
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        x = Fraction(base * (100 + p_up) * (100 - p_dn), 10000)
        y = Fraction(base * (100 + y_adj), 100)
        opsi, kunci, rel = pack_xy_relation(x, y, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Ingat perubahan berantai bersifat multiplikatif: X = {base} × (1 + {p_up}/100) × (1 - {p_dn}/100) = {fmt_num(x)}. "
                f"Sedangkan Y = {fmt_num(y)}, sehingga {rel}."
            ),
        }))
        break

    # 3. Perbandingan Bentuk Akar & Eksponen Tak Sekala
    while True:
        if rng.random() < 0.72:
            a = rng.randint(3, 35)
            b = rng.randint(3, 37)
            if a == b or int(math.isqrt(a)) ** 2 == a or int(math.isqrt(b)) ** 2 == b:
                continue
            exact_sq = (math.sqrt(a) + math.sqrt(b)) ** 2
            c = int(round(exact_sq)) + rng.choice([-4, -3, -2, 2, 3, 4])
            if c <= a + b:
                continue
            lhs_cmp = 4 * a * b
            rhs_cmp = (c - a - b) ** 2
            if lhs_cmp == rhs_cmp:
                continue
            stem = f"Diketahui X = √{a} + √{b} dan Y = √{c}. Hubungan antara X dan Y adalah ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            opsi, kunci, rel = pack_xy_relation(lhs_cmp, rhs_cmp, rng)
            expl = (
                f"Kuadratkan kedua ruas (karena keduanya positif): X² = {a} + {b} + 2√{a*b} = {a+b} + √{4*a*b}, sedangkan Y² = {c} = {a+b} + {c-a-b}.\n"
                f"Bandingkan 4×{a}×{b} = {lhs_cmp} dengan ({c-a-b})² = {rhs_cmp}, sehingga {rel}."
            )
        else:
            k_exp = rng.randint(2, 16)
            pair = rng.choice([(2, 3, 3, 2), (2, 4, 5, 2), (3, 3, 5, 2), (2, 5, 3, 3), (4, 3, 7, 2), (3, 2, 2, 3), (5, 2, 3, 3)])
            b1, e1, b2, e2 = pair
            v1 = b1 ** e1
            v2 = b2 ** e2
            stem = f"Diketahui X = {b1}^{e1 * k_exp} dan Y = {b2}^{e2 * k_exp}. Hubungan yang benar antara X dan Y adalah ..."
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            opsi, kunci, rel = pack_xy_relation(v1, v2, rng)
            expl = f"Sederhanakan pangkat ke eksponen sama ({k_exp}): X = ({b1}^{e1})^{k_exp} = {v1}^{k_exp} dan Y = ({b2}^{e2})^{k_exp} = {v2}^{k_exp}, sehingga {rel}."
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": expl,
        }))
        break

    # 4. Kecepatan Rata-Rata Pulang-Pergi (Harmonik) vs Aritmetika
    while True:
        v_pool = [24, 30, 32, 36, 40, 42, 45, 48, 50, 54, 56, 60, 64, 70, 72, 75, 80, 84, 90, 96, 100, 108, 120]
        v1 = rng.choice(v_pool)
        v2 = rng.choice(v_pool)
        if v1 == v2:
            continue
        x_harm = Fraction(2 * v1 * v2, v1 + v2)
        near_half = Fraction(int(round(float(x_harm) * 2)), 2)
        y_cands = [
            Fraction(v1 + v2, 2),
            near_half + Fraction(rng.choice([-2, -1, 0, 1, 2])),
            x_harm if x_harm.denominator in (1, 2) else near_half + Fraction(1, 2),
        ]
        y_val = rng.choice(y_cands)
        if y_val <= 0 or y_val.denominator not in (1, 2):
            continue
        stem = (
            f"Mobil X menempuh perjalanan pulang-pergi pada rute sama: berangkat dengan kecepatan {v1} km/jam dan pulang {v2} km/jam. "
            f"Jika P adalah kecepatan rata-rata total perjalanan PP mobil tersebut dan Q = {fmt_num(y_val)} km/jam, hubungan P dan Q (ditulis X dan Y pada opsi) adalah ..."
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        opsi, kunci, rel = pack_xy_relation(x_harm, y_val, rng)
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Untuk jarak pulang-pergi sama, kecepatan rata-rata menggunakan rata-rata harmonik (bukan rata-rata aritmetika biasa):\n"
                f"P = 2×{v1}×{v2} / ({v1} + {v2}) = {fmt_num(x_harm)} km/jam, sementara Q = {fmt_num(y_val)} km/jam → {rel}."
            ),
        }))
        break

    return items


def gen_soal_cerita_hots_4(rng, seen_stems):
    """4 soal Soal Cerita HOTS per paket (susul-menyusul+istirahat, kerja tim 2-fase, mark-up pasca-diskon, rata-rata berbobot perubahan)."""
    items = []

    # 1. Kecepatan Menyusul dengan Jeda Istirahat
    while True:
        cA, cB = rng.choice(CITIES)
        nA, nB = rng.choice(NAMES)
        va = rng.choice([40, 48, 50, 54, 60])
        vb = rng.choice([60, 72, 75, 80, 90])
        if vb <= va:
            continue
        lead_min = rng.choice([30, 45, 60])
        rest_min = rng.choice([15, 30])
        if rest_min >= lead_min:
            continue
        # Let nB travel t_b minutes until catch-up: vb * t_b == va * (t_b + lead_min - rest_min)
        eff_lead = lead_min - rest_min
        if (va * eff_lead) % (vb - va) != 0:
            continue
        tb_min = (va * eff_lead) // (vb - va)
        if tb_min < 30 or tb_min > 240 or tb_min % 5 != 0:
            continue
        start_a_hr = rng.randint(6, 9)
        start_b_tot = start_a_hr * 60 + lead_min
        catch_tot = start_b_tot + tb_min
        sb_hr, sb_mn = divmod(start_b_tot, 60)
        ch_hr, ch_mn = divmod(catch_tot, 60)
        stem = (
            f"{nA} berangkat dari Kota {cA} menuju Kota {cB} pukul {start_a_hr:02d}.00 WIB dengan kecepatan konstan {va} km/jam. "
            f"Di tengah jalan, {nA} berhenti istirahat selama {rest_min} menit. {nB} berangkat dari Kota {cA} mengikuti rute sama pada pukul {sb_hr:02d}.{sb_mn:02d} WIB "
            f"dengan kecepatan {vb} km/jam tanpa berhenti. Pukul berapa {nB} tepat menyusul {nA}?"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = f"{ch_hr:02d}.{ch_mn:02d} WIB"
        # Naive trap forgetting rest_min
        naive_min = (va * lead_min) // (vb - va)
        d_cands = [f"{divmod(start_b_tot + naive_min, 60)[0]:02d}.{divmod(start_b_tot + naive_min, 60)[1]:02d} WIB"]
        for d in [-30, -15, 15, 30, 45]:
            dh, dm = divmod(catch_tot + d, 60)
            d_cands.append(f"{dh:02d}.{dm:02d} WIB")
        dists = unique_distractors(ans, d_cands)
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
                f"Kurangi keunggulan waktu {nA} ({lead_min} menit) dengan waktu istirahat ({rest_min} menit) → selisih gerak efektif = {eff_lead} menit.\n"
                f"Waktu kejar {nB} = ({va} × {eff_lead} menit) / ({vb} - {va}) = {tb_min} menit setelah pukul {sb_hr:02d}.{sb_mn:02d} → {ans}."
            ),
        }))
        break

    # 2. Kerja Gabungan 2 Fase (Berhenti di Tengah)
    while True:
        t_a, t_b = rng.choice([(12, 18), (15, 30), (12, 24), (10, 15), (20, 30), (18, 36), (16, 24)])
        together_days = rng.randint(3, min(t_a, t_b) // 2)
        done_frac = together_days * (Fraction(1, t_a) + Fraction(1, t_b))
        if done_frac >= 1:
            continue
        rem_frac = 1 - done_frac
        rem_b = rem_frac * t_b
        if rem_b.denominator != 1 or rem_b <= 0:
            continue
        rem_days = int(rem_b)
        nA, nB = rng.choice(NAMES)
        task = rng.choice(["menyelesaikan modul pelatihan", "menginput audit arsip", "menyusun laporan teknis", "mengepak logistik ujian"])
        stem = (
            f"{nA} dapat {task} sendirian dalam {t_a} hari, sedangkan {nB} mampu menyelesaikannya dalam {t_b} hari. "
            f"Mereka bekerja bersama selama {together_days} hari, kemudian {nA} dipindahkan ke tugas lain sehingga sisanya diselesaikan {nB} sendirian. "
            f"Berapa total hari seluruhnya sejak awal hingga pekerjaan tersebut selesai?"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        tot_days = together_days + rem_days
        ans = f"{tot_days} hari"
        dists = unique_distractors(ans, [f"{rem_days} hari", f"{tot_days + 2} hari", f"{max(2, tot_days - 2)} hari", f"{tot_days + 4} hari", f"{tot_days + 1} hari"])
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
                f"Porsi terselesaikan bersama dalam {together_days} hari = {together_days}×(1/{t_a} + 1/{t_b}) = {done_frac}.\n"
                f"Sisa pekerjaan = {rem_frac}, dikerjakan {nB} dalam ({rem_frac}) × {t_b} = {rem_days} hari. Total waktu = {together_days} + {rem_days} = {ans}."
            ),
        }))
        break

    # 3. Aritmatika Sosial: Penetapan Harga Label Agar Untung u% Setelah Diskon d%
    while True:
        barang = rng.choice(["perangkat pengukur", "laptop kantor", "printer laser", "kamera dokumentasi", "proyektor rapat", "kursi rapat ergonomis"])
        modal = rng.randint(4, 20) * 100000
        u_pct = rng.choice([20, 25, 30, 35, 40])
        d_pct = rng.choice([10, 20, 25])
        if (modal * (100 + u_pct)) % (100 - d_pct) != 0:
            continue
        banderol = (modal * (100 + u_pct)) // (100 - d_pct)
        stem = (
            f"Sebuah koperasi membeli {barang} dengan modal {fmt_rp(modal)}. "
            f"Pengurus ingin memasang harga banderol sedemikian rupa sehingga meskipun pembeli diberi diskon {d_pct}%, "
            f"koperasi tetap memperoleh keuntungan bersih {u_pct}% dari modal. Berapa harga banderol yang harus ditetapkan?"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)
        ans = fmt_rp(banderol)
        naive_trap = fmt_rp((modal * (100 + u_pct + d_pct)) // 100)
        dists = unique_distractors(ans, [
            naive_trap,
            fmt_rp(banderol + 50000),
            fmt_rp(max(100000, banderol - 50000)),
            fmt_rp(banderol + 100000),
            fmt_rp(max(100000, banderol - 100000)),
        ])
        opsi, kunci = pack_options(ans, dists, rng)
        target_jual = (modal * (100 + u_pct)) // 100
        items.append(attach_source({
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Harga jual bersih yang ditargetkan = {100 + u_pct}% × {fmt_rp(modal)} = {fmt_rp(target_jual)}.\n"
                f"Karena harga jual = {100 - d_pct}% dari harga banderol, maka banderol = {fmt_rp(target_jual)} / {100 - d_pct}% = {ans}."
            ),
        }))
        break

    # 4. Rata-Rata Berbobot Perubahan Subkelompok / Kombinatorik Panitia
    if rng.choice([True, False]):
        while True:
            n_tot = rng.randint(18, 36)
            k_out = rng.randint(3, 8)
            n_rem = n_tot - k_out
            avg_all = rng.randint(72, 85)
            avg_rem = avg_all - rng.choice([-4, -3, -2, 2, 3, 4])
            diff_sum = n_tot * avg_all - n_rem * avg_rem
            if diff_sum % k_out != 0:
                continue
            avg_out = diff_sum // k_out
            if avg_out <= 35 or avg_out > 100:
                continue
            stem = (
                f"Nilai rata-rata ujian {n_tot} peserta bimbel adalah {avg_all}. Ketika nilai {k_out} peserta berprestasi/susulan dikeluarkan dari perhitungan, "
                f"rata-rata {n_rem} peserta tersisa berubah menjadi {avg_rem}. Berapa rata-rata nilai {k_out} peserta yang dikeluarkan tersebut?"
            )
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = str(avg_out)
            dists = unique_distractors(ans, [str(avg_out + 2), str(avg_out - 2), str(avg_out + 4), str(avg_out - 4), str(avg_all + avg_rem - avg_out if avg_all + avg_rem - avg_out > 0 else avg_out + 6)])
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
                    f"Total nilai awal = {n_tot}×{avg_all} = {n_tot*avg_all}; total nilai sisa = {n_rem}×{avg_rem} = {n_rem*avg_rem}.\n"
                    f"Jumlah nilai {k_out} peserta = {diff_sum} → rata-ratanya = {diff_sum}/{k_out} = {ans}."
                ),
            }))
            break
    else:
        while True:
            n_pria = rng.randint(4, 7)
            n_wanita = rng.randint(4, 7)
            pick_p = rng.randint(2, 3)
            pick_w = rng.randint(2, 3)
            if pick_p > n_pria or pick_w > n_wanita:
                continue
            ways = math.comb(n_pria, pick_p) * math.comb(n_wanita, pick_w)
            stem = (
                f"Dari {n_pria} auditor pria dan {n_wanita} auditor wanita akan dibentuk tim pengawas beranggotakan "
                f"{pick_p + pick_w} orang dengan syarat tepat {pick_p} pria dan {pick_w} wanita. "
                f"Ada berapa banyak susunan tim berbeda yang dapat dibentuk?"
            )
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            ans = f"{ways} cara"
            dists = unique_distractors(ans, [
                f"{math.comb(n_pria + n_wanita, pick_p + pick_w)} cara",
                f"{math.comb(n_pria, pick_p) + math.comb(n_wanita, pick_w)} cara",
                f"{ways + 15} cara",
                f"{max(5, ways - 20)} cara",
                f"{ways + 30} cara",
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
                "pembahasan": f"Gunakan aturan perkalian kombinasi: C({n_pria},{pick_p}) × C({n_wanita},{pick_w}) = {math.comb(n_pria, pick_p)} × {math.comb(n_wanita, pick_w)} = {ans}.",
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
    hots_pools = {}
    for kat, lst in HOTS_TWK_BANK.items():
        key = ("TWK", kat)
        for idx, q in enumerate(lst, start=1):
            qc = copy.deepcopy(q)
            qc["id"] = f"HOTS-TWK-{kat[:4].upper()}-{idx:02d}"
            attach_source(qc)
            hots_pools.setdefault(key, []).append(qc)
    for kat, lst in HOTS_TIU_VERBAL_BANK.items():
        key = ("TIU", kat)
        for idx, q in enumerate(lst, start=1):
            qc = copy.deepcopy(q)
            qc["id"] = f"HOTS-TIUV-{kat[-4:].upper()}-{idx:02d}"
            attach_source(qc)
            hots_pools.setdefault(key, []).append(qc)
    for kat, lst in HOTS_TKP_BANK.items():
        key = ("TKP", kat)
        for idx, q in enumerate(lst, start=1):
            qc = copy.deepcopy(q)
            qc["id"] = f"HOTS-TKP-{kat[:4].upper()}-{idx:02d}"
            attach_source(qc)
            hots_pools.setdefault(key, []).append(qc)

    hard_raw_pools = {}
    for m in masters:
        if m["pkg_idx"] < 6:
            continue
        for q in m["twk"] + m["tiu_v"] + m["tkp"]:
            key = (q["subtest"], q["kategori"])
            hard_raw_pools.setdefault(key, []).append(q)

    return hots_pools, hard_raw_pools


def pick_balanced(pool, quota, pkg_idx, tracker, rng, used_stems=None):
    candidates = [q for q in pool if used_stems is None or q["soal"].strip() not in used_stems]
    rng.shuffle(candidates)
    candidates.sort(key=lambda q: (tracker[q["id"]]["count"], tracker[q["id"]]["last_pkg"]))
    picked = candidates[:quota]
    for q in picked:
        tracker[q["id"]]["count"] += 1
        tracker[q["id"]]["last_pkg"] = pkg_idx
        if used_stems is not None:
            used_stems.add(q["soal"].strip())
    return picked


MASTER_DIFFICULTY_MAP = {
    1: "Menengah",
    2: "Menengah",
    3: "HOTS",
    4: "HOTS",
    5: "HOTS",
    6: "HOTS+",
    7: "HOTS+",
    8: "HOTS+",
    9: "Prediksi 2026",
    10: "Prediksi 2026",
}


def main():
    masters = load_raw_master_baseline()
    hots_pools, hard_raw_pools = build_prose_pools(masters)

    # Trackers
    tracker = {}
    for pools in (hots_pools, hard_raw_pools):
        for items in pools.values():
            for q in items:
                tracker[q["id"]] = {"count": 0, "last_pkg": 0}

    arg_tracker = {i: {"count": 0, "last_pkg": 0} for i in range(len(ARGUMEN_POOL))}
    seen_math_stems = set()

    def pick_argumen_item(pkg_idx, rng, used_stems):
        idxs = [i for i in range(len(ARGUMEN_POOL)) if ARGUMEN_POOL[i]["soal"].strip() not in used_stems]
        rng.shuffle(idxs)
        idxs.sort(key=lambda i: (arg_tracker[i]["count"], arg_tracker[i]["last_pkg"]))
        chosen_idx = idxs[0]
        arg_tracker[chosen_idx]["count"] += 1
        arg_tracker[chosen_idx]["last_pkg"] = pkg_idx
        qc = copy.deepcopy(ARGUMEN_POOL[chosen_idx])
        qc["masterId"] = f"ARG-{chosen_idx + 1:02d}"
        used_stems.add(qc["soal"].strip())
        return qc

    def assemble_package_questions(pkg_idx, rng):
        used_stems = set()
        twk_list = []
        for kat, quota in EXPECTED_TWK.items():
            # 5 HOTS + 1 hard raw
            h_q = 5
            r_q = quota - h_q
            for q in pick_balanced(hots_pools[("TWK", kat)], h_q, pkg_idx, tracker, rng, used_stems):
                qc = copy.deepcopy(q)
                qc["masterId"] = q["id"]
                twk_list.append(qc)
            for q in pick_balanced(hard_raw_pools[("TWK", kat)], r_q, pkg_idx, tracker, rng, used_stems):
                qc = copy.deepcopy(q)
                qc["masterId"] = q["id"]
                twk_list.append(qc)

        tiu_v_list = []
        for kat, quota in EXPECTED_TIU.items():
            if kat == "Verbal - Silogisme":
                for q in pick_balanced(hots_pools[("TIU", kat)], 3, pkg_idx, tracker, rng, used_stems):
                    qc = copy.deepcopy(q)
                    qc["masterId"] = q["id"]
                    tiu_v_list.append(qc)
                for q in pick_balanced(hard_raw_pools[("TIU", kat)], 1, pkg_idx, tracker, rng, used_stems):
                    qc = copy.deepcopy(q)
                    qc["masterId"] = q["id"]
                    tiu_v_list.append(qc)
            elif kat == "Verbal - Penalaran Induktif":
                for q in pick_balanced(hots_pools[("TIU", kat)], 2, pkg_idx, tracker, rng, used_stems):
                    qc = copy.deepcopy(q)
                    qc["masterId"] = q["id"]
                    tiu_v_list.append(qc)
                for q in pick_balanced(hard_raw_pools[("TIU", kat)], 1, pkg_idx, tracker, rng, used_stems):
                    qc = copy.deepcopy(q)
                    qc["masterId"] = q["id"]
                    tiu_v_list.append(qc)
            elif kat == "Verbal - Penalaran Analitis":
                for q in pick_balanced(hots_pools[("TIU", kat)], 2, pkg_idx, tracker, rng, used_stems):
                    qc = copy.deepcopy(q)
                    qc["masterId"] = q["id"]
                    tiu_v_list.append(qc)
                tiu_v_list.append(pick_argumen_item(pkg_idx, rng, used_stems))

        tkp_list = []
        for kat, quota in EXPECTED_TKP.items():
            h_q = 6 if quota == 8 else 5
            r_q = quota - h_q
            for q in pick_balanced(hots_pools[("TKP", kat)], h_q, pkg_idx, tracker, rng, used_stems):
                qc = copy.deepcopy(q)
                qc["masterId"] = q["id"]
                tkp_list.append(qc)
            for q in pick_balanced(hard_raw_pools[("TKP", kat)], r_q, pkg_idx, tracker, rng, used_stems):
                qc = copy.deepcopy(q)
                qc["masterId"] = q["id"]
                tkp_list.append(qc)

        # 20 Brand-new HOTS TIU Numerik = 13 multi-step + 7 SVG/Data HOTS variations
        tiu_num_list = (
            gen_berhitung_hots_3(pkg_idx, rng, seen_math_stems)
            + [gen_estimasi_pecahan(rng, seen_math_stems), gen_pasangan_perkalian_sama(rng, seen_math_stems)]
            + gen_deret_hots_2(pkg_idx, rng, seen_math_stems)
            + [
                gen_pola_tabel_3kolom(pkg_idx, rng, seen_math_stems),
                gen_pola_tabel_suku(pkg_idx, rng, seen_math_stems),
                gen_deret_tabel_3x3(pkg_idx, rng, seen_math_stems),
            ]
            + gen_perbandingan_hots_4(rng, seen_math_stems)
            + [gen_kelengkapan_data(pkg_idx, rng, seen_math_stems)]
            + gen_soal_cerita_hots_4(rng, seen_math_stems)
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
        return combined

    manifest_packages = []

    # 1. Build Paket 01..10 (Master Inti upgraded to full HOTS)
    for m in masters:
        pkg_idx = m["pkg_idx"]
        rng = random.Random(20269900 + pkg_idx * 7919)
        difficulty = MASTER_DIFFICULTY_MAP[pkg_idx]
        desc = (
            f"Seri 1 ({m['code']}) ditingkatkan ke level {difficulty}: memuat 80%+ soal TWK & TKP dilema HOTS baru, "
            f"100% Analitis & Argumen Kritis tervalidasi, 20 TIU Numerik HOTS multi-langkah unik, serta 5 Figural SVG multi-aturan."
        )
        combined = assemble_package_questions(pkg_idx, rng)

        pkg_obj = {
            "id": m["id"],
            "code": m["code"],
            "title": m["title"],
            "difficulty": difficulty,
            "tier": "master",
            "series": 1,
            "description": desc,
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
            "difficulty": difficulty,
            "tier": "master",
            "series": 1,
            "description": desc,
            "file": f"{m['id']}.json",
            "durationMinutes": 100,
            "counts": {"TWK": 30, "TIU": 35, "TKP": 45, "total": 110},
        })

    # 2. Build Paket 11..100 (Latihan Lintas Bank HOTS + 100% Brand-New Numerik/Figural HOTS)
    for pkg_idx in range(11, 101):
        pkg_id = f"paket-{pkg_idx:02d}"
        code = f"Paket {pkg_idx:02d}"
        series = ((pkg_idx - 1) // 10) + 1
        series_name = SERIES_NAMES[series]
        tema = TEMA_POOL[(pkg_idx - 1) % len(TEMA_POOL)]
        title = f"{series_name}: {tema}"
        difficulty = DIFFICULTY_CYCLE[(pkg_idx - 1) % len(DIFFICULTY_CYCLE)]
        desc = (
            f"Seri {series} ({code}) level {difficulty} memuat 20 soal TIU Numerik HOTS unik (aljabar kubik, deret 3-tingkat, kelengkapan data non-linear, optimalisasi), "
            f"5 Figural SVG multi-aturan, Analitis & Argumen Kritis, serta TWK & TKP dilema BerAKHLAK HOTS 2026."
        )

        rng = random.Random(20260000 + pkg_idx * 104729)
        combined = assemble_package_questions(pkg_idx, rng)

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
        "Bank soal ditingkatkan ke level HOTS SKD 2026 (100 paket / 11.000 slot butir soal): mengintegrasikan 230 butir HOTS TWK, TIU Verbal Analitis/Kritis, & Dilema TKP BerAKHLAK, 2.000 butir TIU Numerik HOTS unik, dan 500 butir Figural SVG multi-aturan, mengacu portal edukasi CPNS:"
    ]
    manifest_sources[1]["links"].extend([
        {"label": "Latsolia", "url": "https://latsolia.com"},
        {"label": "BerkarirASN", "url": "https://berkarirasn.id"},
    ])
    manifest = {
        "title": "Tryout SKD CPNS 2026 — 100 Paket CAT HOTS Auto-Flip",
        "regulation": "KepmenPANRB No. 674 Tahun 2026",
        "version": "2026-12-10-hots-pro-v4",
        "totalPackages": 100,
        "totalQuestions": 11000,
        "uniqueOriginals": 3185,
        "sources": manifest_sources,
        "packages": manifest_packages,
    }
    with open(os.path.join(DATA_DIR, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    # Comprehensive validation across ALL 100 packages (11,000 questions)
    errors = []
    signatures = set()
    twk_total = twk_long = twk_short = 0
    tiuv_total = tiuv_strict_long = 0
    tkp_total = tkp_longest_5 = tkp_shortest_5 = 0
    arg_total = arg_longest_k = 0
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

        if len({q["soal"].strip() for q in qs}) != 110:
            errors.append(f"[{pkg_id}] Duplicate question stem inside package!")

        twk_c, tiu_c, tkp_c = {}, {}, {}
        sig_ids = []
        for q in qs:
            validate_question(q, pkg_id, errors)
            sub = q["subtest"]
            kat = q["kategori"]
            sig_ids.append(q.get("masterId") or q["id"])
            lens = {l: len(q["opsi"][l]) for l in LETTERS}
            kl = lens[q["kunci"]]
            max_l = max(lens.values())
            min_l = min(lens.values())
            if sub == "TWK":
                twk_c[kat] = twk_c.get(kat, 0) + 1
                twk_total += 1
                if kl == max_l: twk_long += 1
                if kl == min_l: twk_short += 1
            elif sub == "TIU":
                tiu_c[kat] = tiu_c.get(kat, 0) + 1
                if kat.startswith("Verbal"):
                    tiuv_total += 1
                    other_max = max(v for kk, v in lens.items() if kk != q["kunci"])
                    if kl > other_max:
                        tiuv_strict_long += 1
                if kat.startswith("Numerik"):
                    all_numerik_keys.add((q["soal"], q.get("svg") or "", tuple(sorted(q["opsi"].values()))))
                if str(q.get("masterId", "")).startswith("ARG-"):
                    arg_total += 1
                    if kl == max_l:
                        arg_longest_k += 1
            elif sub == "TKP":
                tkp_c[kat] = tkp_c.get(kat, 0) + 1
                tkp_total += 1
                if kl == max_l: tkp_longest_5 += 1
                if kl == min_l: tkp_shortest_5 += 1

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
    twk_long_pct = twk_long / twk_total * 100
    tiuv_slong_pct = tiuv_strict_long / tiuv_total * 100
    arg_long_pct = arg_longest_k / arg_total * 100
    tkp_long_pct = tkp_longest_5 / tkp_total * 100
    tkp_short_pct = tkp_shortest_5 / tkp_total * 100

    print(f"Manifest packages: {len(manifest_packages)}")
    print(f"Unique TIU Numerik items across ALL 100 packages: {len(all_numerik_keys)} / 2000")
    print(f"TWK longest==key: {twk_long}/{twk_total} ({twk_long_pct:.1f}%), shortest==key: {twk_short}/{twk_total} ({twk_short/twk_total*100:.1f}%)")
    print(f"TIU Verbal strictly_longest==key: {tiuv_strict_long}/{tiuv_total} ({tiuv_slong_pct:.1f}%)")
    print(f"ARGUMEN_POOL usage: min={min(arg_usages)}, max={max(arg_usages)}, longest==key: {arg_longest_k}/{arg_total} ({arg_long_pct:.1f}%)")
    print(f"TKP longest==5: {tkp_longest_5}/{tkp_total} ({tkp_long_pct:.1f}%), shortest==5: {tkp_shortest_5}/{tkp_total} ({tkp_short_pct:.1f}%)")

    if len(all_numerik_keys) != 2000:
        errors.append(f"Expected 2000 unique TIU Numerik items across 100 packages, got {len(all_numerik_keys)}")
    if twk_long_pct > 32.0:
        errors.append(f"TWK longest==key {twk_long_pct:.1f}% exceeds 32.0%")
    if tiuv_slong_pct > 32.0:
        errors.append(f"TIU Verbal strictly_longest==key {tiuv_slong_pct:.1f}% exceeds 32.0%")
    if tkp_long_pct > 32.0:
        errors.append(f"TKP longest==5 {tkp_long_pct:.1f}% exceeds 32.0%")
    if tkp_short_pct > 35.0:
        errors.append(f"TKP shortest==5 {tkp_short_pct:.1f}% exceeds 35.0%")

    if errors:
        print(f"VALIDATION FAILED ({len(errors)} errors):")
        for e in errors[:25]:
            print(" -", e)
        sys.exit(1)

    print("ALL 100 PACKAGES (11,000 QUESTIONS) HOTS PRO V4 VALIDATED SUCCESSFULLY!")


if __name__ == "__main__":
    main()
