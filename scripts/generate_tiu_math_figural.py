import json
import math
import os
import random
from fractions import Fraction
from figural_archetypes import generate_package_figural

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DIR = os.path.join(BASE_DIR, "raw")
os.makedirs(RAW_DIR, exist_ok=True)

LETTERS = ["A", "B", "C", "D", "E"]


def fmt_num(val):
    if isinstance(val, Fraction):
        if val.denominator == 1:
            return str(val.numerator)
        whole = val.numerator // val.denominator
        rem = abs(val.numerator) % val.denominator
        if val.numerator < 0 and whole != 0:
            # e.g. -3/2 -> -1 1/2
            whole = -(abs(val.numerator) // val.denominator)
            return f"{whole} {rem}/{val.denominator}"
        if whole != 0:
            return f"{whole} {rem}/{val.denominator}"
        return f"{val.numerator}/{val.denominator}"
    if isinstance(val, float):
        if abs(val - round(val)) < 1e-9:
            return str(int(round(val)))
        s = f"{val:.4f}".rstrip("0").rstrip(".")
        return s.replace(".", ",")
    return str(val)


def fmt_rp(amount):
    return f"Rp{amount:,}".replace(",", ".")


def pack_options(correct_str, distractor_strs, rng):
    opts = [correct_str]
    for d in distractor_strs:
        if d not in opts:
            opts.append(d)
    assert len(opts) == 5, f"Expected 5 unique options, got {opts}"
    rng.shuffle(opts)
    opsi = {LETTERS[i]: opts[i] for i in range(5)}
    kunci = LETTERS[opts.index(correct_str)]
    return opsi, kunci


# ---------------------------------------------------------
# 1. BERHITUNG (5 templates x 10 packages = 50 unique items)
# ---------------------------------------------------------
def gen_berhitung(pkg_idx, rng):
    items = []
    # Template 1: Pecahan & Persentase Campuran
    p_list = [15, 20, 25, 30, 35, 40, 45, 60, 75, 80]
    pct = p_list[pkg_idx - 1]
    fracs = [
        Fraction(1, 4), Fraction(2, 5), Fraction(3, 4), Fraction(3, 5),
        Fraction(1, 2), Fraction(3, 8), Fraction(5, 8), Fraction(2, 3),
        Fraction(4, 5), Fraction(5, 6)
    ]
    f1 = fracs[(pkg_idx - 1) % len(fracs)]
    mults = [40, 50, 60, 80, 100, 120, 160, 150, 200, 240]
    base = mults[pkg_idx - 1]
    # Value: (pct% of base) + (f1 * base_2) - c
    base2 = f1.denominator * (10 + pkg_idx * 2)
    c = (pkg_idx * 3) + 5
    ans_val = Fraction(pct, 100) * base + f1 * base2 - c
    ans_str = fmt_num(ans_val)
    d_vals = [ans_val + 4, ans_val - 4, ans_val + 8, ans_val - 6, ans_val + 12]
    distractors = [fmt_num(x) for x in d_vals if fmt_num(x) != ans_str][:4]
    opsi, kunci = pack_options(ans_str, distractors, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Berhitung",
        "soal": f"Hasil dari {pct}% × {base} + ({f1.numerator}/{f1.denominator}) × {base2} - {c} adalah ...",
        "svg": None,
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Hitung masing-masing bagian terlebih dahulu:\n"
            f"• {pct}% × {base} = ({pct}/100) × {base} = {fmt_num(Fraction(pct, 100) * base)}\n"
            f"• ({f1.numerator}/{f1.denominator}) × {base2} = {fmt_num(f1 * base2)}\n"
            f"• Jumlahkan lalu kurangi {c}: {fmt_num(Fraction(pct, 100) * base)} + {fmt_num(f1 * base2)} - {c} = {ans_str}."
        ),
    })

    # Template 2: Selisih Kuadrat (a^2 - b^2) / (a + b) atau kombinasi
    a = 125 + pkg_idx * 14
    b = 75 + pkg_idx * 9
    k_mul = (pkg_idx % 4) + 2
    # Soal: k_mul * (a^2 - b^2) / (a - b) = k_mul * (a + b)
    ans2 = k_mul * (a + b)
    distractors2 = [
        str(k_mul * (a - b)),
        str((a + b)),
        str(k_mul * (a + b) + 10),
        str(k_mul * (a + b) - 20),
    ]
    opsi2, kunci2 = pack_options(str(ans2), distractors2, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Berhitung",
        "soal": f"Nilai dari {k_mul} × ({a}² - {b}²) / ({a} - {b}) adalah ...",
        "svg": None,
        "opsi": opsi2,
        "kunci": kunci2,
        "skor": None,
        "pembahasan": (
            f"Gunakan identitas aljabar selisih kuadrat: a² - b² = (a + b)(a - b).\n"
            f"Maka ({a}² - {b}²) / ({a} - {b}) = {a} + {b} = {a + b}.\n"
            f"Kalikan dengan {k_mul}: {k_mul} × {a + b} = {ans2}."
        ),
    })

    # Template 3: Akar Kuadrat & Pangkat
    bases_sq = [12, 13, 14, 15, 16, 17, 18, 19, 21, 22]
    r1 = bases_sq[pkg_idx - 1]
    r2 = 6 + pkg_idx
    p_cub = (pkg_idx % 5) + 2
    # sqrt(r1^2 * 100) + sqrt(r2^2) - p_cub^3
    val1 = r1 * 10
    val2 = r2
    val3 = p_cub ** 3
    ans3 = val1 + val2 - val3
    distractors3 = [str(ans3 + 5), str(ans3 - 5), str(ans3 + 10), str(val1 - val2 - val3)]
    opsi3, kunci3 = pack_options(str(ans3), distractors3, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Berhitung",
        "soal": f"Hasil dari √{(r1 * 10) ** 2} + √{r2 ** 2} - {p_cub}³ adalah ...",
        "svg": None,
        "opsi": opsi3,
        "kunci": kunci3,
        "skor": None,
        "pembahasan": (
            f"• √{(r1 * 10) ** 2} = {val1}\n"
            f"• √{r2 ** 2} = {val2}\n"
            f"• {p_cub}³ = {val3}\n"
            f"Sehingga: {val1} + {val2} - {val3} = {ans3}."
        ),
    })

    # Template 4: Operasi Pecahan Campuran & Desimal
    n1 = 2 + (pkg_idx % 3)
    d1 = 4 if pkg_idx % 2 == 0 else 5
    f_mix = Fraction(n1 * d1 + (1 + (pkg_idx % (d1 - 1))), d1)
    dec_val = Fraction(15 + pkg_idx * 5, 10)  # e.g., 2.0, 2.5, ...
    if dec_val.denominator == 1:
        dec_val += Fraction(1, 2)
    div_val = Fraction(1, 2) if pkg_idx % 2 == 1 else Fraction(1, 4)
    # f_mix + (dec_val / div_val)
    ans4 = f_mix + (dec_val / div_val)
    ans4_s = fmt_num(ans4)
    cands4 = [ans4 + 1, ans4 - 1, ans4 + Fraction(1, 2), ans4 + 2, ans4 - Fraction(1, 2)]
    distractors4 = [fmt_num(x) for x in cands4 if fmt_num(x) != ans4_s][:4]
    opsi4, kunci4 = pack_options(ans4_s, distractors4, rng)
    dec_str = fmt_num(float(dec_val))
    whole_m = f_mix.numerator // f_mix.denominator
    rem_m = f_mix.numerator % f_mix.denominator
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Berhitung",
        "soal": f"Hasil dari {whole_m} {rem_m}/{f_mix.denominator} + {dec_str} : ({div_val.numerator}/{div_val.denominator}) adalah ...",
        "svg": None,
        "opsi": opsi4,
        "kunci": kunci4,
        "skor": None,
        "pembahasan": (
            f"Kerjakan pembagian terlebih dahulu:\n"
            f"• {dec_str} : ({div_val.numerator}/{div_val.denominator}) = {fmt_num(dec_val)} × {div_val.denominator}/{div_val.numerator} = {fmt_num(dec_val / div_val)}\n"
            f"• {whole_m} {rem_m}/{f_mix.denominator} = {f_mix.numerator}/{f_mix.denominator}\n"
            f"• Jumlahkan: {fmt_num(f_mix)} + {fmt_num(dec_val / div_val)} = {ans4_s}."
        ),
    })

    # Template 5: Aljabar Substitusi Linear
    x_val = 3 + pkg_idx
    y_val = 2 + (pkg_idx % 5)
    c1 = 2 + (pkg_idx % 3)
    c2 = 3 + (pkg_idx % 4)
    eq1_rhs = c1 * x_val + y_val
    eq2_rhs = x_val + c2 * y_val
    target_a = 4 + (pkg_idx % 3)
    target_b = 2 + ((pkg_idx + 1) % 3)
    ans5 = target_a * x_val - target_b * y_val
    distractors5 = [str(ans5 + 3), str(ans5 - 3), str(ans5 + 6), str(target_a * x_val + target_b * y_val)]
    opsi5, kunci5 = pack_options(str(ans5), distractors5, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Berhitung",
        "soal": f"Jika {c1}x + y = {eq1_rhs} dan x + {c2}y = {eq2_rhs}, maka nilai dari {target_a}x - {target_b}y adalah ...",
        "svg": None,
        "opsi": opsi5,
        "kunci": kunci5,
        "skor": None,
        "pembahasan": (
            f"Eliminasi atau substitusi kedua persamaan:\n"
            f"Dari {c1}x + y = {eq1_rhs}, diperoleh y = {eq1_rhs} - {c1}x.\n"
            f"Substitusi ke x + {c2}y = {eq2_rhs} menghasilkan x = {x_val} dan y = {y_val}.\n"
            f"Maka {target_a}x - {target_b}y = {target_a}({x_val}) - {target_b}({y_val}) = {target_a * x_val} - {target_b * y_val} = {ans5}."
        ),
    })
    return items


# ---------------------------------------------------------
# 2. DERET ANGKA (5 templates x 10 packages = 50 unique items)
# ---------------------------------------------------------
def gen_deret(pkg_idx, rng):
    items = []

    # Family 1: Bertingkat 2 (selisih naik konstan d)
    a0 = 3 + pkg_idx * 2
    d0 = 2 + (pkg_idx % 4)
    step_inc = 2 + (pkg_idx % 3)
    seq1 = [a0]
    curr_d = d0
    for _ in range(6):
        seq1.append(seq1[-1] + curr_d)
        curr_d += step_inc
    ans1 = seq1[-1]
    shown1 = ", ".join(str(x) for x in seq1[:-1])
    distr1 = [str(ans1 + 2), str(ans1 - 2), str(ans1 + 5), str(ans1 - 6)]
    opsi1, kunci1 = pack_options(str(ans1), distr1, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Deret Angka",
        "soal": f"Tentukan angka selanjutnya dari deret berikut:\n{shown1}, ...",
        "svg": None,
        "opsi": opsi1,
        "kunci": kunci1,
        "skor": None,
        "pembahasan": (
            f"Deret bertingkat dua: selisih antar suku awal adalah "
            f"{', '.join(str(seq1[i+1]-seq1[i]) for i in range(5))} (bertambah +{step_inc} setiap langkah).\n"
            f"Selisih berikutnya adalah {seq1[-1] - seq1[-2]}, sehingga {seq1[-2]} + {seq1[-1] - seq1[-2]} = {ans1}."
        ),
    })

    # Family 2: Kali k lalu tambah/kurang c (2 suku terakhir ditanyakan)
    k = 2 if pkg_idx % 2 == 1 else 3
    c = pkg_idx if pkg_idx % 2 == 1 else -(pkg_idx // 2)
    s = 2 + (pkg_idx % 5)
    seq2 = [s]
    for _ in range(6):
        seq2.append(seq2[-1] * k + c)
    shown2 = ", ".join(str(x) for x in seq2[:-2])
    ans2_str = f"{seq2[-2]}, {seq2[-1]}"
    cands2 = [
        f"{seq2[-2] + k}, {seq2[-1] + k}",
        f"{seq2[-2] - 2}, {seq2[-1] - 4}",
        f"{seq2[-2] + 1}, {seq2[-1] + 3}",
        f"{seq2[-2] * 2 // 2 + 4}, {seq2[-1] + 8}",
    ]
    opsi2, kunci2 = pack_options(ans2_str, cands2, rng)
    op_str = f"+ {c}" if c >= 0 else f"- {abs(c)}"
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Deret Angka",
        "soal": f"Carilah dua angka yang tepat untuk melengkapi barisan berikut:\n{shown2}, ..., ...",
        "svg": None,
        "opsi": opsi2,
        "kunci": kunci2,
        "skor": None,
        "pembahasan": (
            f"Pola setiap suku adalah (×{k} {op_str}).\n"
            f"• {seq2[-3]} × {k} {op_str} = {seq2[-2]}\n"
            f"• {seq2[-2]} × {k} {op_str} = {seq2[-1]}\n"
            f"Jadi jawabannya adalah {ans2_str}."
        ),
    })

    # Family 3: Dua Larik Selang-Seling (2 suku ditanyakan)
    x0 = 10 + pkg_idx * 3
    dx = 4 + (pkg_idx % 5)
    y0 = 90 - pkg_idx * 2
    dy = -(3 + (pkg_idx % 4))
    seq3 = []
    for i in range(4):
        seq3.append(x0 + i * dx)
        seq3.append(y0 + i * dy)
    shown3 = ", ".join(str(x) for x in seq3[:-2])
    ans3_str = f"{seq3[-2]}, {seq3[-1]}"
    cands3 = [
        f"{seq3[-2] + 2}, {seq3[-1] - 2}",
        f"{seq3[-2] - dx}, {seq3[-1] + abs(dy)}",
        f"{seq3[-2] + dx}, {seq3[-1]}",
        f"{seq3[-2] - 1}, {seq3[-1] + 1}",
    ]
    opsi3, kunci3 = pack_options(ans3_str, cands3, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Deret Angka",
        "soal": f"Tentukan dua angka lanjutan dari pola deret berikut:\n{shown3}, ..., ...",
        "svg": None,
        "opsi": opsi3,
        "kunci": kunci3,
        "skor": None,
        "pembahasan": (
            f"Barisan terdiri dari dua larik selang-seling:\n"
            f"• Larik ganjil (suku 1, 3, 5, 7): selalu +{dx}, sehingga suku ke-7 = {seq3[-4]} + {dx} = {seq3[-2]}.\n"
            f"• Larik genap (suku 2, 4, 6, 8): selalu {dy}, sehingga suku ke-8 = {seq3[-3]} {dy} = {seq3[-1]}."
        ),
    })

    # Family 4: Variasi Fibonacci (suku_n = suku_{n-1} + suku_{n-2} + offset)
    f1 = 2 + (pkg_idx % 4)
    f2 = 5 + (pkg_idx % 5)
    off = (pkg_idx % 3) + 1
    seq4 = [f1, f2]
    for _ in range(5):
        seq4.append(seq4[-1] + seq4[-2] + off)
    shown4 = ", ".join(str(x) for x in seq4[:-1])
    ans4 = seq4[-1]
    distr4 = [str(ans4 - off), str(ans4 + off), str(ans4 + 4), str(ans4 - 5)]
    opsi4, kunci4 = pack_options(str(ans4), distr4, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Deret Angka",
        "soal": f"Angka yang tepat untuk mengisi titik-titik pada barisan berikut adalah ...\n{shown4}, ...",
        "svg": None,
        "opsi": opsi4,
        "kunci": kunci4,
        "skor": None,
        "pembahasan": (
            f"Pola variasi Fibonacci: setiap suku merupakan jumlah dua suku sebelumnya ditambah {off}.\n"
            f"Contoh: {seq4[0]} + {seq4[1]} + {off} = {seq4[2]}.\n"
            f"Maka suku berikutnya: {seq4[-3]} + {seq4[-2]} + {off} = {ans4}."
        ),
    })

    # Family 5: Kuadrat/Kubik + konstanta
    start_n = 1 + (pkg_idx % 4)
    const_k = pkg_idx + 1 if pkg_idx % 2 == 0 else -pkg_idx
    use_cube = pkg_idx > 5
    seq5 = []
    for i in range(6):
        n = start_n + i
        val = (n ** 3 if use_cube else n ** 2) + const_k
        seq5.append(val)
    shown5 = ", ".join(str(x) for x in seq5[:-1])
    ans5 = seq5[-1]
    distr5 = [str(ans5 + 3), str(ans5 - 3), str(ans5 + 7), str(ans5 - 6)]
    opsi5, kunci5 = pack_options(str(ans5), distr5, rng)
    c_txt = f"+ {const_k}" if const_k >= 0 else f"- {abs(const_k)}"
    pow_txt = "n³" if use_cube else "n²"
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Deret Angka",
        "soal": f"Tentukan angka berikutnya dari barisan bilangan:\n{shown5}, ...",
        "svg": None,
        "opsi": opsi5,
        "kunci": kunci5,
        "skor": None,
        "pembahasan": (
            f"Setiap suku mengikuti rumus {pow_txt} {c_txt} untuk n berturut-turut mulai dari {start_n}.\n"
            f"Untuk n = {start_n + 5}: {start_n + 5}^{3 if use_cube else 2} {c_txt} = {ans5}."
        ),
    })
    return items


# ---------------------------------------------------------
# 3. PERBANDINGAN KUANTITATIF (5 x 10 = 50 unique items)
# ---------------------------------------------------------
REL_LABELS = [
    "X > Y",
    "X < Y",
    "X = Y",
    "2X = 3Y",
    "Hubungan X dan Y tidak dapat ditentukan",
]


def pack_rel_options(correct_label, rng, custom_fourth=None):
    labels = list(REL_LABELS)
    if custom_fourth:
        labels[3] = custom_fourth
    opts = list(labels)
    rng.shuffle(opts)
    opsi = {LETTERS[i]: opts[i] for i in range(5)}
    kunci = LETTERS[opts.index(correct_label)]
    return opsi, kunci


def gen_perbandingan(pkg_idx, rng):
    items = []

    # Q1: Persentase vs Pecahan
    pct1 = 20 + pkg_idx * 4
    base1 = 250 + pkg_idx * 25
    x1 = Fraction(pct1, 100) * base1
    num1 = 3 + (pkg_idx % 4)
    den1 = 5
    base1_y = 100 + pkg_idx * 20
    y1 = Fraction(num1, den1) * base1_y
    rel1 = "X > Y" if x1 > y1 else ("X < Y" if x1 < y1 else "X = Y")
    opsi1, kunci1 = pack_rel_options(rel1, rng, custom_fourth="X + Y = 100")
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Perbandingan Kuantitatif",
        "soal": f"Diketahui X = {pct1}% dari {base1} dan Y = ({num1}/{den1}) dari {base1_y}. Hubungan yang tepat antara X dan Y adalah ...",
        "svg": None,
        "opsi": opsi1,
        "kunci": kunci1,
        "skor": None,
        "pembahasan": (
            f"Hitung nilai masing-masing:\n"
            f"• X = ({pct1}/100) × {base1} = {fmt_num(x1)}\n"
            f"• Y = ({num1}/{den1}) × {base1_y} = {fmt_num(y1)}\n"
            f"Karena {fmt_num(x1)} {' > ' if x1>y1 else (' < ' if x1<y1 else ' = ')}{fmt_num(y1)}, maka {rel1}."
        ),
    })

    # Q2: Geometri Luas / Keliling
    side = 10 + pkg_idx * 2
    rect_w = side - 2
    rect_h = side + (2 if pkg_idx % 2 == 0 else 4)
    area_sq = side * side
    area_rect = rect_w * rect_h
    rel2 = "X > Y" if area_sq > area_rect else ("X < Y" if area_sq < area_rect else "X = Y")
    opsi2, kunci2 = pack_rel_options(rel2, rng, custom_fourth="2X = Y")
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Perbandingan Kuantitatif",
        "soal": f"X adalah luas persegi dengan panjang sisi {side} cm, sedangkan Y adalah luas persegi panjang berukuran {rect_w} cm × {rect_h} cm. Hubungan X dan Y adalah ...",
        "svg": None,
        "opsi": opsi2,
        "kunci": kunci2,
        "skor": None,
        "pembahasan": (
            f"• Luas persegi X = {side} × {side} = {area_sq} cm²\n"
            f"• Luas persegi panjang Y = {rect_w} × {rect_h} = {area_rect} cm²\n"
            f"Sehingga {rel2}."
        ),
    })

    # Q3: Aljabar Pertidaksamaan (cek apakah dapat ditentukan atau pasti)
    if pkg_idx % 2 == 1:
        # Undetermined case: x^2 = k^2 vs y = k - 1 -> x bisa +k atau -k!
        k_val = 4 + pkg_idx
        y_val = k_val - 2
        rel3 = "Hubungan X dan Y tidak dapat ditentukan"
        opsi3, kunci3 = pack_rel_options(rel3, rng)
        items.append({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": f"Jika X² = {k_val ** 2} dan Y = {y_val}, manakah hubungan yang benar antara X dan Y?",
            "svg": None,
            "opsi": opsi3,
            "kunci": kunci3,
            "skor": None,
            "pembahasan": (
                f"Dari X² = {k_val ** 2}, terdapat dua kemungkinan nilai X, yaitu X = {k_val} atau X = -{k_val}.\n"
                f"• Jika X = {k_val}, maka X > Y ({k_val} > {y_val}).\n"
                f"• Jika X = -{k_val}, maka X < Y (-{k_val} < {y_val}).\n"
                f"Karena tidak ada syarat tanda X, hubungan X dan Y tidak dapat ditentukan."
            ),
        })
    else:
        # Definite linear relation: X = 3a + 6, Y = 2a + 4 -> 2X = 3Y!
        m1, m2 = 3, 2
        b1 = 3 * (pkg_idx // 2 + 1)
        b2 = 2 * (pkg_idx // 2 + 1)
        rel3 = "2X = 3Y"
        opsi3, kunci3 = pack_rel_options(rel3, rng)
        items.append({
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": f"Untuk setiap bilangan real p, diketahui X = {m1}p + {b1} dan Y = {m2}p + {b2}. Hubungan antara X dan Y yang selalu benar adalah ...",
            "svg": None,
            "opsi": opsi3,
            "kunci": kunci3,
            "skor": None,
            "pembahasan": (
                f"Perhatikan faktor persekutuan masing-masing:\n"
                f"• X = 3(p + {b1 // 3})\n"
                f"• Y = 2(p + {b2 // 2})\n"
                f"Karena ({b1 // 3}) = ({b2 // 2}), maka 2X = 6(p + {b1 // 3}) dan 3Y = 6(p + {b2 // 2}), sehingga 2X = 3Y."
            ),
        })

    # Q4: Kecepatan vs Waktu / Rata-rata
    d_km = 120 + pkg_idx * 30
    t_hr = 2 + (pkg_idx % 3)
    v_x = Fraction(d_km, t_hr)  # km/jam
    v_y_mps = 15 + pkg_idx  # m/s -> km/jam = * 3.6
    v_y = Fraction(v_y_mps * 36, 10)
    rel4 = "X > Y" if v_x > v_y else ("X < Y" if v_x < v_y else "X = Y")
    opsi4, kunci4 = pack_rel_options(rel4, rng, custom_fourth="X - Y = 10")
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Perbandingan Kuantitatif",
        "soal": f"X adalah kecepatan rata-rata mobil yang menempuh jarak {d_km} km dalam waktu {t_hr} jam (dalam km/jam), sedangkan Y adalah kecepatan {v_y_mps} m/detik (dikonversi ke km/jam). Hubungan X dan Y adalah ...",
        "svg": None,
        "opsi": opsi4,
        "kunci": kunci4,
        "skor": None,
        "pembahasan": (
            f"• X = {d_km} / {t_hr} = {fmt_num(v_x)} km/jam\n"
            f"• Y = {v_y_mps} m/detik × 3,6 = {fmt_num(v_y)} km/jam\n"
            f"Maka {rel4}."
        ),
    })

    # Q5: Eksponen / Bilangan Bulat (10 kombinasi unik per paket)
    exp_pairs = [
        (2, 5, 3, 3),
        (3, 4, 2, 6),
        (2, 6, 4, 3),
        (5, 3, 2, 7),
        (2, 7, 3, 4),
        (4, 4, 2, 8),
        (3, 5, 5, 3),
        (2, 8, 6, 3),
        (6, 3, 3, 5),
        (7, 3, 2, 8),
    ]
    p_base, e_x, q_base, e_y = exp_pairs[pkg_idx - 1]
    x5 = p_base ** e_x
    y5 = q_base ** e_y
    y5_expr = f"{q_base}^{e_y}"
    rel5 = "X > Y" if x5 > y5 else ("X < Y" if x5 < y5 else "X = Y")
    opsi5, kunci5 = pack_rel_options(rel5, rng, custom_fourth="X + Y = 200")
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Perbandingan Kuantitatif",
        "soal": f"Jika X = {p_base}^{e_x} dan Y = {y5_expr}, maka hubungan yang benar adalah ...",
        "svg": None,
        "opsi": opsi5,
        "kunci": kunci5,
        "skor": None,
        "pembahasan": (
            f"• X = {p_base}^{e_x} = {x5}\n"
            f"• Y = {y5_expr} = {y5}\n"
            f"Jadi {rel5}."
        ),
    })
    return items


# ---------------------------------------------------------
# 4. SOAL CERITA (5 templates x 10 packages = 50 unique items)
# ---------------------------------------------------------
CITIES = [
    ("Jakarta", "Bandung"), ("Surabaya", "Malang"), ("Semarang", "Yogyakarta"),
    ("Medan", "Pematangsiantar"), ("Palembang", "Prabumulih"), ("Makassar", "Parepare"),
    ("Padang", "Bukittinggi"), ("Denpasar", "Singaraja"), ("Pontianak", "Singkawang"),
    ("Banjarmasin", "Banjarbaru")
]

NAMES_PAIR = [
    ("Andi", "Budi"), ("Citra", "Dina"), ("Eko", "Fajar"), ("Gita", "Hana"),
    ("Ilham", "Joko"), ("Kiki", "Lina"), ("Made", "Nadia"), ("Oki", "Putra"),
    ("Rina", "Sari"), ("Tari", "Umar")
]


def gen_soal_cerita(pkg_idx, rng):
    items = []
    cA, cB = CITIES[pkg_idx - 1]
    nA, nB = NAMES_PAIR[pkg_idx - 1]

    # Template 1: Kecepatan Berpapasan (clean minutes)
    v_pairs = [(50, 40), (60, 40), (55, 45), (70, 50), (65, 35), (45, 35), (60, 60), (75, 45), (50, 70), (55, 65)]
    va, vb = v_pairs[pkg_idx - 1]
    v_sum = va + vb
    # Pick meeting time in minutes divisible nicely: e.g. 90, 108, 120, 135, 144, 150 mins
    mins_list = [90, 144, 120, 135, 108, 150, 90, 120, 135, 150]
    t_min = mins_list[pkg_idx - 1]
    # distance = v_sum * t_min / 60 (ensure integer!)
    while (v_sum * t_min) % 60 != 0:
        t_min += 6
    dist = (v_sum * t_min) // 60
    start_hr = 6 + (pkg_idx % 4)
    meet_total_min = start_hr * 60 + t_min
    m_hr, m_mn = divmod(meet_total_min, 60)
    ans1_time = f"{m_hr:02d}.{m_mn:02d} WIB"
    distr1 = []
    for delta in [-20, -10, 15, 30]:
        dh, dm = divmod(meet_total_min + delta, 60)
        distr1.append(f"{dh:02d}.{dm:02d} WIB")
    opsi1, kunci1 = pack_options(ans1_time, distr1, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Soal Cerita",
        "soal": (
            f"Jarak antara Kota {cA} dan Kota {cB} adalah {dist} km. {nA} berangkat dari Kota {cA} "
            f"menuju Kota {cB} pukul {start_hr:02d}.00 WIB dengan kecepatan rata-rata {va} km/jam. "
            f"Pada waktu yang sama, {nB} berangkat dari Kota {cB} menuju Kota {cA} melalui jalur yang sama "
            f"dengan kecepatan rata-rata {vb} km/jam. Pada pukul berapakah mereka akan berpapasan?"
        ),
        "svg": None,
        "opsi": opsi1,
        "kunci": kunci1,
        "skor": None,
        "pembahasan": (
            f"Waktu berpapasan t = Jarak / (v₁ + v₂) = {dist} / ({va} + {vb}) = {dist} / {v_sum} jam.\n"
            f"Dalam menit: ({dist}/{v_sum}) × 60 = {t_min} menit = {t_min // 60} jam {t_min % 60} menit.\n"
            f"Waktu berpapasan = {start_hr:02d}.00 + {t_min // 60:02d}.{t_min % 60:02d} = {ans1_time}."
        ),
    })

    # Template 2: Perbandingan Berbalik Nilai (Proyek Terhenti, exact integer tambahan pekerja)
    # (total_days - done_days) * workers / remaining_days = new_workers (exact!)
    proj_configs = [
        (18, 12, 6, 3),   # rem_plan=12, rem_real=9 -> 12*12/9 = 16 -> +4
        (20, 15, 5, 3),   # rem_plan=15, rem_real=12 -> 15*15/12 no; use (20,12,5,5) -> 15*12/10=18 -> +6
        (24, 10, 4, 4),   # rem_plan=20, rem_real=16 -> 20*10/16 no; let's compute cleanly!
    ]
    # Programmatically guarantee exact integer tambahan pekerja!
    rem_real_list = [6, 8, 9, 10, 12, 8, 10, 12, 15, 9]
    stop_list = [2, 2, 3, 2, 3, 4, 5, 4, 3, 3]
    done_list = [4, 5, 6, 4, 5, 6, 5, 6, 6, 5]
    rem_real = rem_real_list[pkg_idx - 1]
    stop_days = stop_list[pkg_idx - 1]
    done_days = done_list[pkg_idx - 1]
    rem_plan = rem_real + stop_days
    total_days = done_days + rem_plan
    # Need workers * rem_plan divisible by rem_real
    g = math.gcd(rem_plan, rem_real)
    base_w = rem_real // g
    mult_w = max(2, (12 // base_w))
    workers = base_w * mult_w
    new_workers = (workers * rem_plan) // rem_real
    added = new_workers - workers
    assert added > 0 and (workers * rem_plan) % rem_real == 0
    distr2 = [f"{added + 2} orang", f"{max(1, added - 1)} orang", f"{added + 4} orang", f"{new_workers} orang"]
    proj_types = [
        ("pembangunan jembatan penghubung desa", "banjir bandang"),
        ("renovasi gedung arsip daerah", "pemadaman listrik berkala"),
        ("perbaikan saluran irigasi persawahan", "hujan deras terus-menerus"),
        ("pengaspalan jalan akses kecamatan", "kerusakan alat berat"),
        ("penataan taman kota terpadu", "keterlambatan pasokan material"),
        ("pembangunan gedung puskesmas pembantu", "cuaca ekstrem di lokasi"),
        ("pembangunan balai pelatihan kerja", "kendala teknis pondasi"),
        ("normalisasi saluran drainase utama", "pasang air laut tinggi"),
        ("rehabilitasi gedung perpustakaan umum", "libur hari raya"),
        ("pembangunan pasar rakyat semi-modern", "gangguan distribusi beton"),
    ]
    proj_name, stop_reason = proj_types[pkg_idx - 1]
    opsi2, kunci2 = pack_options(f"{added} orang", distr2, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Soal Cerita",
        "soal": (
            f"Pekerjaan {proj_name} direncanakan rampung dalam {total_days} hari jika dikerjakan oleh {workers} tukang. "
            f"Sesudah berjalan selama {done_days} hari, aktivitas dihentikan sementara {stop_days} hari akibat {stop_reason}. "
            f"Supaya target penyelesaian tidak mundur dari jadwal semula, berapa jumlah tukang tambahan yang harus direkrut?"
        ),
        "svg": None,
        "opsi": opsi2,
        "kunci": kunci2,
        "skor": None,
        "pembahasan": (
            f"• Sisa hari rencana = {total_days} - {done_days} = {rem_plan} hari (dengan {workers} pekerja).\n"
            f"• Sisa waktu efektif setelah libur = {rem_plan} - {stop_days} = {rem_real} hari.\n"
            f"• Perbandingan berbalik nilai: P₂ × {rem_real} = {workers} × {rem_plan} → P₂ = {workers * rem_plan} / {rem_real} = {new_workers} pekerja.\n"
            f"• Tambahan pekerja = {new_workers} - {workers} = {added} orang."
        ),
    })

    # Template 3: Aritmatika Sosial (Diskon Ganda / Harga Awal)
    items_names = ["tas kerja", "sepatu olahraga", "jaket dinas", "kemeja batik", "jam tangan",
                   "printer kantor", "kursi ergonomis", "meja belajar", "helm proyek", "sepeda lipat"]
    item_nm = items_names[pkg_idx - 1]
    price_init = (200 + pkg_idx * 50) * 1000  # e.g., 250.000 .. 700.000
    d1_pct = [20, 25, 30, 20, 10, 25, 30, 20, 15, 25][pkg_idx - 1]
    d2_pct = [10, 20, 10, 15, 20, 10, 20, 25, 20, 12][pkg_idx - 1]
    final_price = (price_init * (100 - d1_pct) * (100 - d2_pct)) // 10000
    # Ask final_price on odd packages, ask price_init on even packages!
    if pkg_idx % 2 == 1:
        ans3_s = fmt_rp(final_price)
        distr3 = [
            fmt_rp(price_init * (100 - d1_pct - d2_pct) // 100),
            fmt_rp(final_price + 15000),
            fmt_rp(final_price - 10000),
            fmt_rp(final_price + 25000),
        ]
        opsi3, kunci3 = pack_options(ans3_s, distr3, rng)
        items.append({
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": (
                f"Harga label sebuah {item_nm} di toko adalah {fmt_rp(price_init)}. Pada promo akhir bulan, "
                f"toko memberikan diskon ganda sebesar {d1_pct}% + {d2_pct}%. Harga yang harus dibayar pembeli adalah ..."
            ),
            "svg": None,
            "opsi": opsi3,
            "kunci": kunci3,
            "skor": None,
            "pembahasan": (
                f"• Harga setelah diskon pertama {d1_pct}% = {100 - d1_pct}% × {fmt_rp(price_init)} = {fmt_rp(price_init * (100 - d1_pct) // 100)}.\n"
                f"• Harga setelah diskon kedua {d2_pct}% = {100 - d2_pct}% × {fmt_rp(price_init * (100 - d1_pct) // 100)} = {ans3_s}."
            ),
        })
    else:
        ans3_s = fmt_rp(price_init)
        distr3 = [
            fmt_rp(price_init - 50000),
            fmt_rp(price_init + 50000),
            fmt_rp(price_init + 100000),
            fmt_rp((final_price * 100) // (100 - d1_pct - d2_pct) // 1000 * 1000),
        ]
        opsi3, kunci3 = pack_options(ans3_s, distr3, rng)
        items.append({
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": (
                f"Setelah mendapat diskon berturut-turut {d1_pct}% dan {d2_pct}%, {nA} membayar {fmt_rp(final_price)} "
                f"untuk membeli sebuah {item_nm}. Harga awal {item_nm} sebelum diskon adalah ..."
            ),
            "svg": None,
            "opsi": opsi3,
            "kunci": kunci3,
            "skor": None,
            "pembahasan": (
                f"Misalkan harga awal = H.\n"
                f"H × ({100 - d1_pct}/100) × ({100 - d2_pct}/100) = {fmt_rp(final_price)}\n"
                f"H × {(100 - d1_pct) * (100 - d2_pct) / 10000:.2f} = {fmt_rp(final_price)} → H = {ans3_s}."
            ),
        })

    # Template 4: Perbandingan Umur / Rasio
    r_a = 3 + (pkg_idx % 3)
    r_b = r_a + 2
    k_age = 4 + (pkg_idx % 4)
    age_a_now = r_a * k_age
    age_b_now = r_b * k_age
    yrs_later = 4 + (pkg_idx % 5)
    sum_later = age_a_now + age_b_now + 2 * yrs_later
    diff_age = age_b_now - age_a_now
    ans4_s = f"{diff_age} tahun"
    distr4 = [f"{diff_age + 2} tahun", f"{diff_age - 2} tahun", f"{diff_age + 4} tahun", f"{age_a_now} tahun"]
    opsi4, kunci4 = pack_options(ans4_s, distr4, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Soal Cerita",
        "soal": (
            f"Perbandingan usia {nA} dan {nB} saat ini adalah {r_a} : {r_b}. "
            f"Jika {yrs_later} tahun yang akan datang jumlah usia mereka berdua adalah {sum_later} tahun, "
            f"maka selisih usia {nA} dan {nB} saat ini adalah ..."
        ),
        "svg": None,
        "opsi": opsi4,
        "kunci": kunci4,
        "skor": None,
        "pembahasan": (
            f"Jumlah usia sekarang = {sum_later} - 2 × {yrs_later} = {age_a_now + age_b_now} tahun.\n"
            f"Total bagian rasio = {r_a} + {r_b} = {r_a + r_b} bagian → 1 bagian = {k_age} tahun.\n"
            f"Selisih usia = ({r_b} - {r_a}) × {k_age} = {diff_age} tahun."
        ),
    })

    # Template 5: Rata-Rata Gabungan
    n_orig = 12 + pkg_idx * 2
    avg_orig = 72 + (pkg_idx % 6)
    n_add = 3 + (pkg_idx % 4)
    delta_avg = 2
    avg_new = avg_orig + delta_avg
    total_new = (n_orig + n_add) * avg_new
    total_orig = n_orig * avg_orig
    sum_add = total_new - total_orig
    # Ensure sum_add % n_add == 0 by adjusting n_add or avg_new if needed:
    # Actually let's check: (n_orig + n_add)*(avg_orig + d) - n_orig*avg_orig = n_orig*d + n_add*(avg_orig + d)
    # To make sum_add divisible by n_add, we need (n_orig * delta_avg) % n_add == 0!
    n_add_choices = [d for d in range(2, 10) if (n_orig * delta_avg) % d == 0]
    n_add = n_add_choices[pkg_idx % len(n_add_choices)]
    total_new = (n_orig + n_add) * avg_new
    sum_add = total_new - total_orig
    avg_add = sum_add // n_add
    ans5_s = fmt_num(avg_add)
    distr5 = [str(avg_add - 3), str(avg_add + 3), str(avg_add - 5), str(avg_add + 6)]
    cohort_names = [
        "pelatihan dasar CPNS", "evaluasi kompetensi pegawai", "simulasi CAT gelombang I",
        "ujian sertifikasi pengadaan", "diklat kepemimpinan tingkat dasar", "seleksi administrasi terpadu",
        "lokakarya analisis kebijakan", "asesmen literasi digital ASN", "uji kompetensi teknis daerah",
        "try out akbar persiapan seleksi"
    ]
    cohort_nm = cohort_names[pkg_idx - 1]
    if pkg_idx % 4 == 1:
        soal5 = (
            f"Sebanyak {n_orig} peserta mengikuti {cohort_nm} dengan perolehan skor rata-rata {avg_orig}. "
            f"Ketika hasil ujian {n_add} peserta yang mengikuti sesi susulan ikut dihitung, rata-rata kelas meningkat menjadi {avg_new}. "
            f"Berapakah skor rata-rata dari {n_add} peserta susulan tersebut?"
        )
    elif pkg_idx % 4 == 2:
        soal5 = (
            f"Pada {cohort_nm} yang diikuti {n_orig} orang, nilai rata-rata yang tercatat adalah {avg_orig}. "
            f"Setelah nilai {n_add} orang peserta susulan ditambahkan ke dalam rekapitulasi, rata-ratanya berubah menjadi {avg_new}. "
            f"Hitunglah nilai rata-rata khusus untuk {n_add} peserta susulan tersebut."
        )
    elif pkg_idx % 4 == 3:
        soal5 = (
            f"Hasil awal {cohort_nm} dari {n_orig} orang peserta menunjukkan rerata nilai sebesar {avg_orig}. "
            f"Belakangan {n_add} orang peserta susulan menyusul ujian sehingga rerata gabungan seluruhnya menjadi {avg_new}. "
            f"Tentukan rerata nilai yang diperoleh kelompok {n_add} peserta susulan itu."
        )
    else:
        soal5 = (
            f"Dalam kegiatan {cohort_nm}, kelompok utama berisi {n_orig} pegawai meraih rata-rata {avg_orig}. "
            f"Sesudah digabung bersama {n_add} pegawai peserta gelombang susulan, nilai rata-rata total naik ke angka {avg_new}. "
            f"Rata-rata skor milik {n_add} pegawai gelombang susulan adalah ..."
        )
    opsi5, kunci5 = pack_options(ans5_s, distr5, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Numerik - Soal Cerita",
        "soal": soal5,
        "svg": None,
        "opsi": opsi5,
        "kunci": kunci5,
        "skor": None,
        "pembahasan": (
            f"• Jumlah nilai awal ({n_orig} peserta) = {n_orig} × {avg_orig} = {total_orig}\n"
            f"• Jumlah nilai total ({n_orig + n_add} peserta) = {n_orig + n_add} × {avg_new} = {total_new}\n"
            f"• Jumlah nilai {n_add} peserta susulan = {total_new} - {total_orig} = {sum_add}\n"
            f"• Rata-rata peserta susulan = {sum_add} / {n_add} = {avg_add}."
        ),
    })
    return items


# ---------------------------------------------------------
# 5. FIGURAL INLINE SVG (3 Serial + 2 Matriks 3x3 per paket)
# ---------------------------------------------------------
SHAPES = ["circle", "square", "triangle", "diamond", "star"]
FILL_MODES = ["empty", "solid", "striped"]


def render_shape_svg(shape, cx, cy, r, angle=0, fill_mode="empty", extra_dots=0, dot_pos=None):
    parts = []
    fill_attr = "none"
    if fill_mode == "solid":
        fill_attr = "#1e293b"
    elif fill_mode == "striped":
        fill_attr = "#94a3b8"

    stroke = "#0f172a"
    sw = "2.6"

    if shape == "circle":
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{fill_attr}" stroke="{stroke}" stroke-width="{sw}"/>')
    elif shape == "square":
        x, y, s = cx - r, cy - r, 2 * r
        parts.append(
            f'<rect x="{x}" y="{y}" width="{s}" height="{s}" fill="{fill_attr}" stroke="{stroke}" stroke-width="{sw}" '
            f'transform="rotate({angle} {cx} {cy})"/>'
        )
    elif shape == "triangle":
        p1 = f"{cx},{cy - r}"
        p2 = f"{cx + r * 0.9:.1f},{cy + r * 0.8:.1f}"
        p3 = f"{cx - r * 0.9:.1f},{cy + r * 0.8:.1f}"
        parts.append(
            f'<polygon points="{p1} {p2} {p3}" fill="{fill_attr}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round" transform="rotate({angle} {cx} {cy})"/>'
        )
    elif shape == "diamond":
        pts = f"{cx},{cy - r} {cx + r * 0.78:.1f},{cy} {cx},{cy + r} {cx - r * 0.78:.1f},{cy}"
        parts.append(
            f'<polygon points="{pts}" fill="{fill_attr}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round" transform="rotate({angle} {cx} {cy})"/>'
        )
    elif shape == "arrow":
        # Upward arrow centered at (cx, cy)
        d = (
            f"M {cx} {cy - r} L {cx + r * 0.72:.1f} {cy - r * 0.1:.1f} "
            f"L {cx + r * 0.28:.1f} {cy - r * 0.1:.1f} L {cx + r * 0.28:.1f} {cy + r} "
            f"L {cx - r * 0.28:.1f} {cy + r} L {cx - r * 0.28:.1f} {cy - r * 0.1:.1f} "
            f"L {cx - r * 0.72:.1f} {cy - r * 0.1:.1f} Z"
        )
        parts.append(
            f'<path d="{d}" fill="{fill_attr}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round" transform="rotate({angle} {cx} {cy})"/>'
        )
    elif shape == "lshape":
        d = (
            f"M {cx - r * 0.7:.1f} {cy - r * 0.85:.1f} L {cx - r * 0.15:.1f} {cy - r * 0.85:.1f} "
            f"L {cx - r * 0.15:.1f} {cy + r * 0.3:.1f} L {cx + r * 0.75:.1f} {cy + r * 0.3:.1f} "
            f"L {cx + r * 0.75:.1f} {cy + r * 0.85:.1f} L {cx - r * 0.7:.1f} {cy + r * 0.85:.1f} Z"
        )
        parts.append(
            f'<path d="{d}" fill="{fill_attr}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round" transform="rotate({angle} {cx} {cy})"/>'
        )

    if extra_dots > 0:
        dot_color = "#ffffff" if fill_mode == "solid" else "#0f172a"
        offsets = {
            1: [(0, 0)],
            2: [(-6, 0), (6, 0)],
            3: [(-7, 4), (7, 4), (0, -6)],
            4: [(-6, -6), (6, -6), (-6, 6), (6, 6)],
        }.get(extra_dots, [(0, 0)])
        for dx, dy in offsets:
            parts.append(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="3.2" fill="{dot_color}"/>')

    if dot_pos is not None:
        # 8 perimeter positions around box center
        rad = math.radians(dot_pos * 45 - 90)
        dx = cx + math.cos(rad) * (r + 12)
        dy = cy + math.sin(rad) * (r + 12)
        parts.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="5" fill="#2563eb"/>')

    return "".join(parts)


def wrap_option_svg(inner):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100" '
        'width="84" height="84" class="fig-opt-svg">'
        '<rect x="4" y="4" width="92" height="92" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
        f'{inner}</svg>'
    )


def build_serial_svg(frames_inner):
    boxes = []
    for idx in range(5):
        x0 = 8 + idx * 106
        boxes.append(f'<rect x="{x0}" y="14" width="90" height="90" rx="10" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>')
        if idx < 4:
            # shift inner from 50,50 to x0+45, 59
            boxes.append(f'<g transform="translate({x0 - 5}, 9)">{frames_inner[idx]}</g>')
        else:
            boxes.append(
                f'<text x="{x0 + 45}" y="69" text-anchor="middle" font-size="32" font-weight="700" fill="#2563eb">?</text>'
            )
        if idx < 4:
            ax = x0 + 93
            boxes.append(f'<text x="{ax + 4}" y="65" text-anchor="middle" font-size="16" font-weight="700" fill="#64748b">→</text>')
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 532 118" class="fig-prompt-svg">'
        + "".join(boxes)
        + "</svg>"
    )


def build_matrix_svg(cells_inner):
    # 3x3 cells, bottom-right (index 8) is "?"
    parts = ['<rect x="6" y="6" width="294" height="294" rx="12" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>']
    for r in range(3):
        for c in range(3):
            idx = r * 3 + c
            x0 = 15 + c * 94
            y0 = 15 + r * 94
            parts.append(f'<rect x="{x0}" y="{y0}" width="86" height="86" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>')
            if idx < 8:
                parts.append(f'<g transform="translate({x0 - 7}, {y0 - 7})">{cells_inner[idx]}</g>')
            else:
                parts.append(
                    f'<text x="{x0 + 43}" y="{y0 + 54}" text-anchor="middle" font-size="34" font-weight="700" fill="#2563eb">?</text>'
                )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 306 306" class="fig-prompt-svg fig-matrix">'
        + "".join(parts)
        + "</svg>"
    )


def gen_figural(pkg_idx, rng):
    items = []

    # Serial 1: Rotasi Bentuk + Orbit Titik Biru
    rot_shapes = ["arrow", "lshape", "triangle"]
    sh = rot_shapes[pkg_idx % len(rot_shapes)]
    start_ang = ((pkg_idx - 1) * 45) % 360
    ang_step = 45 if pkg_idx % 2 == 1 else 90
    dot_start = (pkg_idx * 2) % 8
    dot_step = 1 if pkg_idx % 2 == 1 else 2

    frames1 = []
    for i in range(5):
        ang = (start_ang + i * ang_step) % 360
        dp = (dot_start + i * dot_step) % 8
        frames1.append(render_shape_svg(sh, 50, 50, 22, angle=ang, fill_mode="empty", dot_pos=dp))

    prompt1 = build_serial_svg(frames1[:4])
    correct1 = wrap_option_svg(frames1[4])
    # 4 distinct wrong variants
    ang_ans = (start_ang + 4 * ang_step) % 360
    dp_ans = (dot_start + 4 * dot_step) % 8
    wrong_specs1 = [
        ((ang_ans + 90) % 360, dp_ans, "empty"),
        (ang_ans, (dp_ans + 2) % 8, "empty"),
        ((ang_ans + 180) % 360, (dp_ans + 4) % 8, "empty"),
        (ang_ans, (dp_ans + 1) % 8, "solid"),
    ]
    wrongs1 = [wrap_option_svg(render_shape_svg(sh, 50, 50, 22, angle=a, fill_mode=fm, dot_pos=d)) for a, d, fm in wrong_specs1]
    opsi1, kunci1 = pack_options(correct1, wrongs1, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Perhatikan pola perubahan gambar dari kiri ke kanan. Gambar manakah yang tepat untuk mengisi kotak bertanda tanya (?)?",
        "svg": prompt1,
        "opsi": opsi1,
        "kunci": kunci1,
        "skor": None,
        "pembahasan": (
            f"Terdapat dua pola yang berjalan bersamaan:\n"
            f"1. Objek utama berotasi searah jarum jam sebesar {ang_step}° setiap langkah (posisi ke-5 berada pada sudut {ang_ans}°).\n"
            f"2. Titik biru di tepi bergerak searah jarum jam sebesar {dot_step * 45}° setiap langkah.\n"
            f"Pilihan yang memenuhi kedua aturan tersebut adalah {kunci1}."
        ),
    })

    # Serial 2: Perubahan Jumlah Titik Dalam & Arsiran Bergantian
    sh2 = ["circle", "square", "diamond"][pkg_idx % 3]
    fills2 = ["empty", "striped", "empty", "striped", "empty"] if pkg_idx % 2 == 1 else ["striped", "empty", "striped", "empty", "striped"]
    dots2 = [1, 2, 3, 4, 1] if pkg_idx <= 5 else [4, 3, 2, 1, 4]
    frames2 = [
        render_shape_svg(sh2, 50, 50, 24, angle=(45 if sh2 == "square" and pkg_idx % 2 == 0 else 0), fill_mode=fills2[i], extra_dots=dots2[i])
        for i in range(5)
    ]
    prompt2 = build_serial_svg(frames2[:4])
    correct2 = wrap_option_svg(frames2[4])
    ang2 = 45 if sh2 == "square" and pkg_idx % 2 == 0 else 0
    alt_fill = "striped" if fills2[4] == "empty" else "empty"
    wrong_specs2 = [
        (sh2, alt_fill, dots2[4]),
        (sh2, fills2[4], 2 if dots2[4] != 2 else 3),
        (sh2, "solid", dots2[4]),
        ("triangle" if sh2 != "triangle" else "circle", fills2[4], dots2[4]),
    ]
    wrongs2 = [wrap_option_svg(render_shape_svg(s, 50, 50, 24, angle=ang2, fill_mode=fm, extra_dots=dt)) for s, fm, dt in wrong_specs2]
    opsi2, kunci2 = pack_options(correct2, wrongs2, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Tentukan gambar kelima yang paling sesuai untuk melanjutkan deret gambar berikut:",
        "svg": prompt2,
        "opsi": opsi2,
        "kunci": kunci2,
        "skor": None,
        "pembahasan": (
            f"Perhatikan dua pola pada seri gambar:\n"
            f"1. Warna isi bidang bergantian antara polos dan abu-abu, sehingga kotak ke-5 berwarna {'polos' if fills2[4]=='empty' else 'abu-abu'}.\n"
            f"2. Jumlah titik di dalam bangun berulang dengan siklus 4 ({dots2[0]} → {dots2[1]} → {dots2[2]} → {dots2[3]} → {dots2[4]}).\n"
            f"Jawaban yang tepat adalah {kunci2}."
        ),
    })

    # Serial 3: Pergeseran Garis / Penambahan Segmen + Rotasi
    # Gambar berupa lingkaran/persegi dengan jarum-jarum jari-jari yang bertambah
    base_rays = (pkg_idx % 3) + 1
    ang_off3 = (pkg_idx * 45) % 360

    def draw_ray_wheel(num_rays, rot_deg, center_solid):
        parts = ['<circle cx="50" cy="50" r="28" fill="none" stroke="#0f172a" stroke-width="2.5"/>']
        for k in range(num_rays):
            rad = math.radians(rot_deg + k * 45)
            x2 = 50 + math.cos(rad) * 28
            y2 = 50 + math.sin(rad) * 28
            parts.append(f'<line x1="50" y1="50" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round"/>')
        c_fill = "#0f172a" if center_solid else "#ffffff"
        parts.append(f'<circle cx="50" cy="50" r="6" fill="{c_fill}" stroke="#0f172a" stroke-width="2"/>')
        return "".join(parts)

    frames3 = [draw_ray_wheel(base_rays + i, ang_off3, i % 2 == 0) for i in range(5)]
    prompt3 = build_serial_svg(frames3[:4])
    correct3 = wrap_option_svg(frames3[4])
    wrongs3 = [
        wrap_option_svg(draw_ray_wheel(base_rays + 4, ang_off3, False)),
        wrap_option_svg(draw_ray_wheel(base_rays + 3, ang_off3, True)),
        wrap_option_svg(draw_ray_wheel(base_rays + 5, ang_off3, True)),
        wrap_option_svg(draw_ray_wheel(base_rays + 4, (ang_off3 + 90) % 360, False)),
    ]
    opsi3, kunci3 = pack_options(correct3, wrongs3, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Amati pertambahan elemen garis dan perubahan titik pusat pada rangkaian gambar berikut. Gambar yang tepat menggantikan (?) adalah ...",
        "svg": prompt3,
        "opsi": opsi3,
        "kunci": kunci3,
        "skor": None,
        "pembahasan": (
            f"• Jumlah garis jari-jari bertambah 1 setiap langkah: {base_rays}, {base_rays+1}, {base_rays+2}, {base_rays+3} → langkah ke-5 memiliki {base_rays+4} garis.\n"
            f"• Lingkaran kecil di pusat bergantian hitam-putih (langkah ke-5 berwarna hitam).\n"
            f"Oleh karena itu jawaban yang tepat adalah {kunci3}."
        ),
    })

    # Matriks 3x3 #1: Latin Square Bentuk + Isi + Jumlah Titik (unik per 10 paket)
    shape_triples = [
        ["circle", "triangle", "square"],
        ["diamond", "circle", "triangle"],
        ["square", "diamond", "circle"],
        ["triangle", "square", "diamond"],
        ["circle", "square", "diamond"],
        ["triangle", "diamond", "circle"],
        ["square", "circle", "triangle"],
        ["diamond", "triangle", "square"],
        ["circle", "diamond", "triangle"],
        ["square", "triangle", "diamond"],
    ]
    m_shapes = shape_triples[pkg_idx - 1]
    m_fills = ["empty", "striped", "solid"]
    shift_sh = pkg_idx % 3
    shift_fm = (pkg_idx // 2) % 3
    shift_dt = (pkg_idx // 3) % 3
    cells_m1 = []
    for r in range(3):
        for c in range(3):
            sh_rc = m_shapes[(r + c + shift_sh) % 3]
            fm_rc = m_fills[(r + 2 * c + shift_fm) % 3]
            dots_rc = ((r + c + shift_dt) % 3) + 1
            cells_m1.append(render_shape_svg(sh_rc, 50, 50, 23, fill_mode=fm_rc, extra_dots=dots_rc))

    ans_sh_m1 = m_shapes[(2 + 2 + shift_sh) % 3]
    ans_fm_m1 = m_fills[(2 + 4 + shift_fm) % 3]
    ans_dt_m1 = ((2 + 2 + shift_dt) % 3) + 1
    prompt_m1 = build_matrix_svg(cells_m1[:8])
    correct_m1 = wrap_option_svg(cells_m1[8])
    other_shapes = [s for s in m_shapes if s != ans_sh_m1]
    wrongs_m1 = [
        wrap_option_svg(render_shape_svg(other_shapes[0], 50, 50, 23, fill_mode=ans_fm_m1, extra_dots=ans_dt_m1)),
        wrap_option_svg(render_shape_svg(ans_sh_m1, 50, 50, 23, fill_mode="empty" if ans_fm_m1 != "empty" else "solid", extra_dots=ans_dt_m1)),
        wrap_option_svg(render_shape_svg(ans_sh_m1, 50, 50, 23, fill_mode=ans_fm_m1, extra_dots=3 if ans_dt_m1 != 3 else 1)),
        wrap_option_svg(render_shape_svg(other_shapes[1], 50, 50, 23, fill_mode="striped" if ans_fm_m1 != "striped" else "solid", extra_dots=ans_dt_m1)),
    ]
    opsi_m1, kunci_m1 = pack_options(correct_m1, wrongs_m1, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Perhatikan kisi matriks 3×3 berikut. Berdasarkan pola baris dan kolom, gambar manakah yang paling tepat mengisi kotak kanan bawah (?)?",
        "svg": prompt_m1,
        "opsi": opsi_m1,
        "kunci": kunci_m1,
        "skor": None,
        "pembahasan": (
            f"Setiap baris dan kolom memuat ketiga unsur berbeda tepat satu kali:\n"
            f"1. Jenis bangun (berdasarkan posisi pada baris ke-3 yang belum muncul adalah {ans_sh_m1}).\n"
            f"2. Warna isi bidang (polos, abu-abu, hitam) yang belum muncul pada baris ke-3 adalah {ans_fm_m1}.\n"
            f"3. Jumlah titik di dalam bangun pada baris ke-3 yang belum muncul adalah {ans_dt_m1} titik.\n"
            f"Pilihan yang memenuhi seluruh aturan adalah {kunci_m1}."
        ),
    })

    # Matriks 3x3 #2: Penambahan Segmen / Operasi Gabung Kolom 1 + Kolom 2 = Kolom 3
    # Gunakan 4 kuadran batang atau lingkaran dengan 4 sektor
    def draw_quad_bars(bits):
        # bits = tuple of 4 booleans: top, right, bottom, left
        parts = ['<rect x="22" y="22" width="56" height="56" rx="4" fill="none" stroke="#cbd5e1" stroke-width="1.5" stroke-dasharray="3 3"/>']
        coords = [
            (50, 50, 50, 20),  # top
            (50, 50, 80, 50),  # right
            (50, 50, 50, 80),  # bottom
            (50, 50, 20, 50),  # left
        ]
        for idx_b, active in enumerate(bits):
            if active:
                x1, y1, x2, y2 = coords[idx_b]
                parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0f172a" stroke-width="4" stroke-linecap="round"/>')
                parts.append(f'<circle cx="{x2}" cy="{y2}" r="4" fill="#2563eb"/>')
        parts.append('<circle cx="50" cy="50" r="4.5" fill="#0f172a"/>')
        return "".join(parts)

    # Generate 3 rows where Col3 = Col1 OR Col2 (gabungan garis) — 10 pola unik per paket
    row_patterns_bank = [
        [((1, 0, 0, 0), (0, 1, 0, 0)), ((0, 0, 1, 0), (0, 0, 0, 1)), ((1, 0, 1, 0), (0, 1, 0, 0))],
        [((0, 1, 0, 0), (0, 0, 1, 0)), ((1, 0, 0, 1), (0, 1, 0, 0)), ((0, 0, 1, 1), (1, 0, 0, 0))],
        [((1, 0, 0, 0), (0, 0, 1, 0)), ((0, 1, 0, 0), (0, 0, 0, 1)), ((1, 1, 0, 0), (0, 0, 0, 1))],
        [((0, 0, 0, 1), (1, 0, 0, 0)), ((0, 1, 1, 0), (0, 0, 0, 1)), ((0, 1, 0, 1), (0, 0, 1, 0))],
        [((1, 1, 0, 0), (0, 0, 1, 0)), ((0, 0, 1, 1), (0, 1, 0, 0)), ((1, 0, 0, 1), (0, 0, 1, 0))],
        [((0, 1, 0, 1), (1, 0, 0, 0)), ((0, 0, 1, 0), (0, 1, 0, 1)), ((1, 0, 1, 0), (0, 0, 0, 1))],
        [((0, 0, 1, 0), (1, 0, 0, 1)), ((1, 0, 0, 0), (0, 1, 1, 0)), ((0, 1, 1, 0), (1, 0, 0, 0))],
        [((1, 0, 1, 0), (0, 0, 0, 1)), ((0, 1, 0, 0), (1, 0, 1, 0)), ((0, 0, 1, 1), (0, 1, 0, 0))],
        [((0, 1, 1, 0), (1, 0, 0, 0)), ((1, 0, 0, 1), (0, 0, 1, 0)), ((1, 1, 0, 0), (0, 0, 1, 1))],
        [((0, 0, 0, 1), (0, 1, 1, 0)), ((1, 1, 0, 0), (0, 0, 0, 1)), ((1, 0, 0, 1), (0, 1, 0, 0))],
    ]
    row_patterns = row_patterns_bank[pkg_idx - 1]
    cells_m2 = []
    for c1_bits, c2_bits in row_patterns:
        c3_bits = tuple(a | b for a, b in zip(c1_bits, c2_bits))
        cells_m2.append(draw_quad_bars(c1_bits))
        cells_m2.append(draw_quad_bars(c2_bits))
        cells_m2.append(draw_quad_bars(c3_bits))

    ans_bits = tuple(a | b for a, b in zip(row_patterns[2][0], row_patterns[2][1]))
    prompt_m2 = build_matrix_svg(cells_m2[:8])
    correct_m2 = wrap_option_svg(cells_m2[8])
    # Generate 4 unique wrong bitmasks
    all_4bit = [
        (1, 1, 1, 1), (0, 1, 1, 0), (1, 0, 0, 1), (0, 1, 0, 1),
        (1, 1, 0, 0), (0, 0, 1, 1), (1, 0, 1, 1), (0, 1, 1, 1)
    ]
    wrong_masks = [m for m in all_4bit if m != ans_bits][:4]
    wrongs_m2 = [wrap_option_svg(draw_quad_bars(m)) for m in wrong_masks]
    opsi_m2, kunci_m2 = pack_options(correct_m2, wrongs_m2, rng)
    items.append({
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Amati hubungan antar-kolom pada matriks 3×3 berikut. Gambar yang tepat untuk melengkapi sel (?) adalah ...",
        "svg": prompt_m2,
        "opsi": opsi_m2,
        "kunci": kunci_m2,
        "skor": None,
        "pembahasan": (
            f"Pada setiap baris, gambar pada Kolom 3 merupakan hasil penggabungan (penjumlahan) garis-garis "
            f"dari Kolom 1 dan Kolom 2. Dengan menggabungkan garis pada baris ke-3 Kolom 1 dan Kolom 2, "
            f"diperoleh konfigurasi gambar {kunci_m2}."
        ),
    })

    return items


def main():
    total = 0
    for pkg_idx in range(1, 11):
        rng = random.Random(202600 + pkg_idx * 7919)
        qs = []
        qs.extend(gen_berhitung(pkg_idx, rng))
        qs.extend(gen_deret(pkg_idx, rng))
        qs.extend(gen_perbandingan(pkg_idx, rng))
        qs.extend(gen_soal_cerita(pkg_idx, rng))
        qs.extend(generate_package_figural(pkg_idx, rng))
        assert len(qs) == 25, f"Package {pkg_idx} generated {len(qs)} items"

        out_path = os.path.join(RAW_DIR, f"p{pkg_idx:02d}_tiu_mf.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(qs, f, ensure_ascii=False, indent=2)
        total += len(qs)
    print(f"Generated {total} TIU Numerik & Figural questions across 10 packages successfully.")


if __name__ == "__main__":
    main()
