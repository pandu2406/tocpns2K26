import math

LETTERS = ["A", "B", "C", "D", "E"]
_UID = 0


def next_uid():
    global _UID
    _UID += 1
    return _UID


def pack_svg_options(correct_svg, wrong_svgs, rng):
    opts = [correct_svg]
    for w in wrong_svgs:
        if w not in opts:
            opts.append(w)
    assert len(opts) == 5, f"Expected 5 unique SVG options, got {len(opts)}"
    rng.shuffle(opts)
    opsi = {LETTERS[i]: opts[i] for i in range(5)}
    kunci = LETTERS[opts.index(correct_svg)]
    return opsi, kunci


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
        boxes.append(
            f'<rect x="{x0}" y="14" width="90" height="90" rx="10" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>'
        )
        if idx < 4:
            boxes.append(f'<g transform="translate({x0 - 5}, 9)">{frames_inner[idx]}</g>')
        else:
            boxes.append(
                f'<text x="{x0 + 45}" y="69" text-anchor="middle" font-size="32" font-weight="700" fill="#2563eb">?</text>'
            )
        if idx < 4:
            ax = x0 + 93
            boxes.append(
                f'<text x="{ax + 4}" y="65" text-anchor="middle" font-size="16" font-weight="700" fill="#64748b">→</text>'
            )
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 532 118" class="fig-prompt-svg">'
        + "".join(boxes)
        + "</svg>"
    )


def build_matrix_svg(cells_inner):
    parts = ['<rect x="6" y="6" width="294" height="294" rx="12" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>']
    for r in range(3):
        for c in range(3):
            idx = r * 3 + c
            x0 = 15 + c * 94
            y0 = 15 + r * 94
            parts.append(
                f'<rect x="{x0}" y="{y0}" width="86" height="86" rx="8" fill="#ffffff" stroke="#cbd5e1" stroke-width="1.8"/>'
            )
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


# =========================================================
# 10 SERIAL GAMBAR ARCHETYPES
# =========================================================

def serial_dual_hands(pkg_idx, rng):
    """1. Jam / Kompas Dua Jarum Berlawanan Arah."""
    s_start = (pkg_idx * 45) % 360
    s_step = 90 if pkg_idx % 2 == 1 else 45
    l_start = ((pkg_idx + 2) * 45) % 360
    l_step = -45 if pkg_idx % 2 == 1 else -90

    def draw(sa, la):
        parts = ['<circle cx="50" cy="50" r="32" fill="none" stroke="#0f172a" stroke-width="2.2"/>']
        for k in range(8):
            rad = math.radians(k * 45 - 90)
            x1, y1 = 50 + math.cos(rad) * 28, 50 + math.sin(rad) * 28
            x2, y2 = 50 + math.cos(rad) * 32, 50 + math.sin(rad) * 32
            parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#64748b" stroke-width="1.8"/>')
        r_s = math.radians(sa - 90)
        sx, sy = 50 + math.cos(r_s) * 18, 50 + math.sin(r_s) * 18
        r_l = math.radians(la - 90)
        lx, ly = 50 + math.cos(r_l) * 27, 50 + math.sin(r_l) * 27
        parts.append(f'<line x1="50" y1="50" x2="{sx:.1f}" y2="{sy:.1f}" stroke="#0f172a" stroke-width="4.5" stroke-linecap="round"/>')
        parts.append(f'<line x1="50" y1="50" x2="{lx:.1f}" y2="{ly:.1f}" stroke="#2563eb" stroke-width="2.2" stroke-linecap="round"/>')
        parts.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.6" fill="#2563eb"/>')
        parts.append('<circle cx="50" cy="50" r="3.8" fill="#0f172a"/>')
        return "".join(parts)

    frames = [draw((s_start + i * s_step) % 360, (l_start + i * l_step) % 360) for i in range(5)]
    sa_ans = (s_start + 4 * s_step) % 360
    la_ans = (l_start + 4 * l_step) % 360
    wrongs = [
        wrap_option_svg(draw((sa_ans + 90) % 360, la_ans)),
        wrap_option_svg(draw(sa_ans, (la_ans + 90) % 360)),
        wrap_option_svg(draw((sa_ans + 180) % 360, (la_ans + 45) % 360)),
        wrap_option_svg(draw((sa_ans + 45) % 360, (la_ans - 45) % 360)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Amati arah putaran jarum pendek hitam dan jarum panjang biru pada diagram berikut. Gambar manakah yang melanjutkan pola secara tepat?",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Jarum pendek hitam berotasi searah jarum jam sebesar +{s_step}° tiap langkah (langkah ke-5 di sudut {sa_ans}°).\n"
            f"• Jarum panjang biru berotasi berlawanan jarum jam sebesar {l_step}° tiap langkah (langkah ke-5 di sudut {la_ans}°).\n"
            f"Pilihan yang memenuhi kedua posisi jarum adalah {kunci}."
        ),
    }


def serial_grid_tokens(pkg_idx, rng):
    """2. Pergerakan Dua Token pada Kisi 3x3."""
    perim = [(0, 0), (0, 1), (0, 2), (1, 2), (2, 2), (2, 1), (2, 0), (1, 0)]
    p_start = pkg_idx % 8
    p_step = 1 if pkg_idx % 2 == 1 else 2
    b_path = [(2, 0), (1, 1), (0, 2), (1, 1), (2, 0)] if pkg_idx % 2 == 1 else [(0, 2), (1, 1), (2, 0), (1, 1), (0, 2)]

    def draw(sq_rc, dot_rc):
        parts = []
        for r in range(3):
            for c in range(3):
                x, y = 17 + c * 22, 17 + r * 22
                parts.append(f'<rect x="{x}" y="{y}" width="22" height="22" fill="#ffffff" stroke="#94a3b8" stroke-width="1.5"/>')
                if (r, c) == sq_rc:
                    parts.append(f'<rect x="{x+3}" y="{y+3}" width="16" height="16" rx="2" fill="#0f172a"/>')
                if (r, c) == dot_rc:
                    parts.append(f'<circle cx="{x+11}" cy="{y+11}" r="6" fill="#2563eb" stroke="#ffffff" stroke-width="1.5"/>')
        return "".join(parts)

    seq = [(perim[(p_start + i * p_step) % 8], b_path[i]) for i in range(5)]
    frames = [draw(sq, dt) for sq, dt in seq]
    sq_ans, dt_ans = seq[4]
    alt_dt = (1, 1) if dt_ans != (1, 1) else (0, 0)
    wrongs = [
        wrap_option_svg(draw(perim[(p_start + 4 * p_step + 1) % 8], dt_ans)),
        wrap_option_svg(draw(sq_ans, alt_dt)),
        wrap_option_svg(draw(perim[(p_start + 4 * p_step + 2) % 8], alt_dt)),
        wrap_option_svg(draw(perim[(p_start + 4 * p_step - 1) % 8], dt_ans)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Perhatikan perpindahan posisi kotak hitam dan lingkaran biru di dalam kisi 3×3 berikut. Gambar kelima yang tepat adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Kotak hitam melangkah searah jarum jam menyusuri tepi kisi 3×3 sebanyak {p_step} petak setiap langkah.\n"
            f"• Lingkaran biru bergerak bolak-balik di sepanjang diagonal kisi.\n"
            f"Posisi akhir kedua objek ditunjukkan oleh pilihan {kunci}."
        ),
    }


def serial_pie_wedges(pkg_idx, rng):
    """3. Lingkaran 8 Sektor (Juring) Bertambah & Berotasi."""
    start_s = (pkg_idx * 3) % 8
    swap_col = pkg_idx % 2 == 0
    step_s = 1 if pkg_idx <= 5 else 2

    def draw(start_idx, count):
        parts = ['<circle cx="50" cy="50" r="31" fill="#ffffff" stroke="#0f172a" stroke-width="2.2"/>']
        for k in range(count):
            idx = (start_idx + k) % 8
            a1 = math.radians(idx * 45 - 90)
            a2 = math.radians((idx + 1) * 45 - 90)
            x1, y1 = 50 + 31 * math.cos(a1), 50 + 31 * math.sin(a1)
            x2, y2 = 50 + 31 * math.cos(a2), 50 + 31 * math.sin(a2)
            even_col = "#3b82f6" if swap_col else "#1e293b"
            odd_col = "#1e293b" if swap_col else "#3b82f6"
            fill = even_col if k % 2 == 0 else odd_col
            parts.append(
                f'<path d="M 50 50 L {x1:.1f} {y1:.1f} A 31 31 0 0 1 {x2:.1f} {y2:.1f} Z" fill="{fill}" stroke="#0f172a" stroke-width="1.2"/>'
            )
        for k in range(8):
            a = math.radians(k * 45 - 90)
            x, y = 50 + 31 * math.cos(a), 50 + 31 * math.sin(a)
            parts.append(f'<line x1="50" y1="50" x2="{x:.1f}" y2="{y:.1f}" stroke="#0f172a" stroke-width="1.3"/>')
        return "".join(parts)

    frames = [draw((start_s + i * step_s) % 8, i + 1) for i in range(5)]
    ans_s = (start_s + 4 * step_s) % 8
    wrongs = [
        wrap_option_svg(draw((ans_s + 1) % 8, 5)),
        wrap_option_svg(draw(ans_s, 4)),
        wrap_option_svg(draw((ans_s + 2) % 8, 5)),
        wrap_option_svg(draw(ans_s, 6)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Amati pertambahan jumlah juring berwarna dan pergeseran posisi awalnya dari kiri ke kanan. Gambar yang tepat menggantikan (?) adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Jumlah juring terarsir bertambah 1 tiap langkah (1, 2, 3, 4 → 5 juring pada kotak ke-5) dengan warna selang-seling hitam-biru.\n"
            f"• Posisi juring awal bergeser 1 sektor (45°) searah jarum jam setiap langkah.\n"
            f"Konfigurasi yang tepat adalah {kunci}."
        ),
    }


def serial_polygon_growth(pkg_idx, rng):
    """4. Pertambahan / Pengurangan Sisi Poligon + Jumlah Titik."""
    ascending = (pkg_idx // 2) % 2 == 1
    sides_seq = [3, 4, 5, 6, 7] if ascending else [7, 6, 5, 4, 3]
    fill_cycle = ["empty", "blue", "solid"]
    f_off = pkg_idx % 3
    fills_seq = [fill_cycle[(i + f_off) % 3] for i in range(5)]

    def draw_poly(n_sides, fill_mode, dots):
        r = 28
        pts = []
        for k in range(n_sides):
            ang = math.radians(-90 + k * (360 / n_sides))
            pts.append(f"{50 + r * math.cos(ang):.1f},{50 + r * math.sin(ang):.1f}")
        f_col = "none"
        if fill_mode == "solid":
            f_col = "#1e293b"
        elif fill_mode == "blue":
            f_col = "#93c5fd"
        parts = [f'<polygon points="{" ".join(pts)}" fill="{f_col}" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/>']
        d_col = "#ffffff" if fill_mode == "solid" else "#0f172a"
        if dots == 1:
            parts.append(f'<circle cx="50" cy="50" r="3.5" fill="{d_col}"/>')
        elif dots == 2:
            parts.append(f'<circle cx="43" cy="50" r="3.3" fill="{d_col}"/><circle cx="57" cy="50" r="3.3" fill="{d_col}"/>')
        elif dots == 3:
            parts.append(f'<circle cx="43" cy="54" r="3.2" fill="{d_col}"/><circle cx="57" cy="54" r="3.2" fill="{d_col}"/><circle cx="50" cy="43" r="3.2" fill="{d_col}"/>')
        return "".join(parts)

    d_off = pkg_idx % 3
    dots_seq = [((i + d_off) % 3) + 1 for i in range(5)]
    frames = [draw_poly(sides_seq[i], fills_seq[i], dots_seq[i]) for i in range(5)]
    ans_n, ans_f, ans_d = sides_seq[4], fills_seq[4], dots_seq[4]
    other_fills = [f for f in fill_cycle if f != ans_f]
    other_dots = [d for d in [1, 2, 3] if d != ans_d]
    wrongs = [
        wrap_option_svg(draw_poly(ans_n - 1 if ans_n > 3 else 4, ans_f, ans_d)),
        wrap_option_svg(draw_poly(ans_n, other_fills[0], ans_d)),
        wrap_option_svg(draw_poly(ans_n, ans_f, other_dots[0])),
        wrap_option_svg(draw_poly(ans_n, other_fills[1], other_dots[1])),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    arah = "bertambah 1 (3 → 4 → 5 → 6 → 7)" if ascending else "berkurang 1 (7 → 6 → 5 → 4 → 3)"
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Tentukan bangun segi-n yang paling tepat melanjutkan pola perubahan jumlah sisi, warna bidang, dan titik di dalamnya:",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Jumlah sisi poligon {arah} sisi.\n"
            f"• Warna isi bersiklus 3 (polos → biru muda → hitam → polos → biru muda).\n"
            f"• Jumlah titik di dalam bersiklus 1 → 2 → 3 → 1 → 2.\n"
            f"Jawaban yang tepat adalah {kunci}."
        ),
    }


def serial_alternating_mirror(pkg_idx, rng):
    """5. Pencerminan Bergantian (Flip Horizontal & Flip Vertikal) + Pergeseran Tanda."""
    def draw_flag(sx, sy, dot_corner):
        # Asymmetric hooked shape scaled around (50,50)
        parts = [
            f'<g transform="translate(50,50) scale({sx},{sy}) translate(-50,-50)">',
            '<path d="M 32 22 L 32 76 L 44 76 L 44 50 L 70 50 L 70 22 Z" fill="#e2e8f0" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/>',
            '<polygon points="44,22 70,22 70,36" fill="#0f172a"/>',
            '</g>',
        ]
        corners = [(22, 22), (78, 22), (78, 78), (22, 78)]
        cx, cy = corners[dot_corner % 4]
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="5.5" fill="#2563eb"/>')
        return "".join(parts)

    # Alternate Flip H then Flip V starting from pkg_idx offset
    base_flips = [(1, 1), (-1, 1), (-1, -1), (1, -1)]
    f_off = (pkg_idx // 2) % 4
    flips = [base_flips[(f_off + i) % 4] for i in range(5)]
    c_start = pkg_idx % 4
    frames = [draw_flag(flips[i][0], flips[i][1], c_start + i) for i in range(5)]
    c_ans = c_start + 4
    ax, ay = flips[4]
    wrongs = [
        wrap_option_svg(draw_flag(-ax, ay, c_ans)),
        wrap_option_svg(draw_flag(ax, -ay, c_ans)),
        wrap_option_svg(draw_flag(-ax, -ay, c_ans)),
        wrap_option_svg(draw_flag(ax, ay, c_ans + 2)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Perhatikan pola pencerminan bentuk dan pergerakan titik biru di sudut kotak. Gambar manakah yang tepat untuk mengisi kotak (?)?",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Bangun utama dicerminkan bergantian: cermin horizontal → cermin vertikal → cermin horizontal → cermin vertikal (kembali ke orientasi semula pada langkah ke-5).\n"
            f"• Titik biru bergerak 1 sudut searah jarum jam setiap langkah.\n"
            f"Gambar yang memenuhi kedua aturan tersebut adalah {kunci}."
        ),
    }


def serial_conveyor_symbols(pkg_idx, rng):
    """6. Pergeseran 4 Simbol Berbeda pada Kuadran 2x2."""
    centers = [(32, 32), (68, 32), (68, 68), (32, 68)]
    cw = pkg_idx in (1, 3, 5, 6, 8)

    def sym_svg(kind, cx, cy, solid):
        f = "#0f172a" if solid else "#ffffff"
        if kind == "circle":
            return f'<circle cx="{cx}" cy="{cy}" r="9" fill="{f}" stroke="#0f172a" stroke-width="2.2"/>'
        if kind == "tri":
            return f'<polygon points="{cx},{cy-10} {cx+10},{cy+8} {cx-10},{cy+8}" fill="{f}" stroke="#0f172a" stroke-width="2.2" stroke-linejoin="round"/>'
        if kind == "sq":
            return f'<rect x="{cx-8}" y="{cy-8}" width="16" height="16" fill="{f}" stroke="#0f172a" stroke-width="2.2"/>'
        return f'<path d="M {cx-9} {cy} L {cx+9} {cy} M {cx} {cy-9} L {cx} {cy+9}" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>'

    syms_pool = ["circle", "tri", "sq", "plus"]
    rot_s = pkg_idx % 4
    base_syms = syms_pool[rot_s:] + syms_pool[:rot_s]
    inv_start = pkg_idx >= 6

    def draw(step, invert_circle=False):
        parts = [
            '<line x1="50" y1="14" x2="50" y2="86" stroke="#cbd5e1" stroke-width="1.6"/>',
            '<line x1="14" y1="50" x2="86" y2="50" stroke="#cbd5e1" stroke-width="1.6"/>',
        ]
        for s_idx, sk in enumerate(base_syms):
            pos_idx = (s_idx + (step if cw else -step)) % 4
            cx, cy = centers[pos_idx]
            solid = ((step + (1 if inv_start else 0)) % 2 == 0) if sk == "circle" else (sk == "sq")
            if sk == "circle" and invert_circle:
                solid = not solid
            parts.append(sym_svg(sk, cx, cy, solid))
        return "".join(parts)

    frames = [draw(i) for i in range(5)]
    wrongs = [
        wrap_option_svg(draw(3)),
        wrap_option_svg(draw(4, invert_circle=True)),
        wrap_option_svg(draw(1)),
        wrap_option_svg(draw(2)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Empat simbol berbeda berpindah kuadran secara teratur dari langkah ke langkah. Gambar yang tepat melanjutkan seri adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Seluruh simbol berpindah 1 kuadran {'searah' if cw else 'berlawanan arah'} jarum jam setiap langkah, "
            f"sementara lingkaran berganti isi hitam-putih tiap langkah. Karena terjadi 4 perpindahan ke posisi ke-5, "
            f"setiap simbol kembali ke kuadran awal seperti ditunjukkan oleh pilihan {kunci}."
        ),
    }


def serial_domino_pips(pkg_idx, rng):
    """7. Seri Domino Bertingkat (Atas Naik, Bawah Turun)."""
    pip_coords = {
        1: [(0, 0)],
        2: [(-9, -8), (9, 8)],
        3: [(-9, -8), (0, 0), (9, 8)],
        4: [(-9, -8), (9, -8), (-9, 8), (9, 8)],
        5: [(-9, -8), (9, -8), (0, 0), (-9, 8), (9, 8)],
        6: [(-9, -9), (9, -9), (-9, 0), (9, 0), (-9, 9), (9, 9)],
    }

    def draw_dom(top_n, bot_n):
        parts = [
            '<rect x="28" y="12" width="44" height="76" rx="6" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>',
            '<line x1="28" y1="50" x2="72" y2="50" stroke="#0f172a" stroke-width="2.2"/>',
        ]
        for dx, dy in pip_coords[top_n]:
            parts.append(f'<circle cx="{50+dx}" cy="{31+dy}" r="3.4" fill="#0f172a"/>')
        for dx, dy in pip_coords[bot_n]:
            parts.append(f'<circle cx="{50+dx}" cy="{69+dy}" r="3.4" fill="#2563eb"/>')
        return "".join(parts)

    dom_configs = [
        (1, 6, 1, -1),
        (2, 5, 1, -1),
        (6, 1, -1, 1),
        (5, 2, -1, 1),
    ]
    t0, b0, dt, db = dom_configs[pkg_idx % 4]
    seq = [(t0 + dt * i, b0 + db * i) for i in range(5)]
    frames = [draw_dom(t, b) for t, b in seq]
    ta, ba = seq[4]
    wrongs = [
        wrap_option_svg(draw_dom(max(1, min(6, ta - dt)), ba)),
        wrap_option_svg(draw_dom(ta, max(1, min(6, ba - db)))),
        wrap_option_svg(draw_dom(ba, ta)),
        wrap_option_svg(draw_dom(max(1, min(6, ta - 2 * dt)), max(1, min(6, ba - 2 * db)))),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Perhatikan pola perubahan jumlah titik hitam (bagian atas) dan titik biru (bagian bawah) pada kartu domino berikut. Kartu kelima yang tepat adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Bagian atas bertambah +1 tiap langkah ({t0} → {t0+1} → {t0+2} → {t0+3} → {ta}).\n"
            f"• Bagian bawah berkurang -1 tiap langkah ({b0} → {b0-1} → {b0-2} → {b0-3} → {ba}).\n"
            f"Kartu yang tepat adalah {kunci}."
        ),
    }


def serial_nested_swap(pkg_idx, rng):
    """8. Bangun Luar & Dalam Bertukar Peran dan Warna."""
    shapes = ["circle", "square", "triangle", "diamond"]
    offset = pkg_idx % 4

    def draw_one(sh, r, fill, stroke):
        if sh == "circle":
            return f'<circle cx="50" cy="50" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>'
        if sh == "square":
            return f'<rect x="{50-r}" y="{50-r}" width="{2*r}" height="{2*r}" fill="{fill}" stroke="{stroke}" stroke-width="2.2"/>'
        if sh == "triangle":
            return f'<polygon points="50,{50-r} {50+r*0.9:.1f},{50+r*0.8:.1f} {50-r*0.9:.1f},{50+r*0.8:.1f}" fill="{fill}" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>'
        return f'<polygon points="50,{50-r} {50+r*0.85:.1f},50 50,{50+r} {50-r*0.85:.1f},50" fill="{fill}" stroke="{stroke}" stroke-width="2.2" stroke-linejoin="round"/>'

    def draw(outer_sh, inner_sh, outer_solid):
        o_fill = "#1e293b" if outer_solid else "#ffffff"
        i_fill = "#ffffff" if outer_solid else "#2563eb"
        i_stroke = "#ffffff" if outer_solid else "#0f172a"
        return draw_one(outer_sh, 31, o_fill, "#0f172a") + draw_one(inner_sh, 13, i_fill, i_stroke)

    solid_off = (pkg_idx // 4) % 2
    seq = [
        (shapes[(offset + i) % 4], shapes[(offset + i + 1) % 4], (i + solid_off) % 2 == 1)
        for i in range(5)
    ]
    frames = [draw(*s) for s in seq]
    o_ans, i_ans, os_ans = seq[4]
    wrongs = [
        wrap_option_svg(draw(i_ans, o_ans, os_ans)),
        wrap_option_svg(draw(o_ans, i_ans, not os_ans)),
        wrap_option_svg(draw(shapes[(offset + 2) % 4], i_ans, os_ans)),
        wrap_option_svg(draw(o_ans, shapes[(offset + 3) % 4], not os_ans)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Setiap langkah, bangun bagian dalam berpindah menjadi bangun luar pada gambar berikutnya dan warna latar bertukar. Gambar ke-5 yang tepat adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Bangun dalam pada gambar n menjadi bangun luar pada gambar n+1, sedangkan bangun dalam baru mengikuti siklus lingkaran → persegi → segitiga → belah ketupat.\n"
            f"• Warna bangun luar bergantian putih-hitam (gambar ke-5 berlatar putih dengan bangun dalam biru).\n"
            f"Pilihan yang sesuai adalah {kunci}."
        ),
    }


def serial_tetromino_sweep(pkg_idx, rng):
    """9. Rotasi Blok L-Tetromino dalam Kisi 3x3."""
    cw = pkg_idx % 2 == 1
    use_flip_l = (pkg_idx // 4) % 2 == 1
    # Cells of an L-tetromino rotated 0, 90, 180, 270 around (1,1):
    states = [
        ([(0, 1), (1, 1), (2, 1)], (2, 2)),
        ([(1, 2), (1, 1), (1, 0)], (2, 0)),
        ([(2, 1), (1, 1), (0, 1)], (0, 0)),
        ([(1, 0), (1, 1), (1, 2)], (0, 2)),
    ] if not use_flip_l else [
        ([(0, 1), (1, 1), (2, 1)], (2, 0)),
        ([(1, 2), (1, 1), (1, 0)], (0, 0)),
        ([(2, 1), (1, 1), (0, 1)], (0, 2)),
        ([(1, 0), (1, 1), (1, 2)], (2, 2)),
    ]

    def draw(st_idx):
        body, head = states[st_idx % 4]
        parts = []
        for r in range(3):
            for c in range(3):
                x, y = 17 + c * 22, 17 + r * 22
                fill = "#ffffff"
                if (r, c) in body:
                    fill = "#1e293b"
                elif (r, c) == head:
                    fill = "#2563eb"
                parts.append(f'<rect x="{x}" y="{y}" width="22" height="22" fill="{fill}" stroke="#94a3b8" stroke-width="1.5"/>')
        return "".join(parts)

    start = pkg_idx % 4
    step = 1 if cw else -1
    frames = [draw(start + i * step) for i in range(5)]
    ans_st = (start + 4 * step) % 4
    wrongs = [
        wrap_option_svg(draw(ans_st + 1)),
        wrap_option_svg(draw(ans_st + 2)),
        wrap_option_svg(draw(ans_st + 3)),
        wrap_option_svg("".join(
            f'<rect x="{17+c*22}" y="{17+r*22}" width="22" height="22" fill="{"#2563eb" if (r,c)==states[ans_st][0][0] else ("#1e293b" if (r,c) in states[ans_st][0] or (r,c)==states[ans_st][1] else "#ffffff")}" stroke="#94a3b8" stroke-width="1.5"/>'
            for r in range(3) for c in range(3)
        )),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Blok berbentuk huruf L (dengan ujung kotak biru) berotasi konsisten di sekitar pusat kisi 3×3. Posisi blok pada langkah kelima adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Blok L-tetromino berotasi 90° {'searah' if cw else 'berlawanan arah'} jarum jam di setiap langkah. "
            f"Setelah 4 kali rotasi 90° (360°), posisi blok kembali ke posisi awal seperti pada pilihan {kunci}."
        ),
    }


def serial_scale_cross(pkg_idx, rng):
    """10. Translasi Dua Bangun Berlawanan Arah & Pembalikan setelah Berpapasan."""
    xs = [20, 35, 50, 65, 80]
    rev_dir = pkg_idx % 2 == 1
    tri_top = (pkg_idx // 2) % 2 == 0

    def draw(step):
        tx = xs[4 - step] if rev_dir else xs[step]
        cx = xs[step] if rev_dir else xs[4 - step]
        crossed = step >= 2
        t_rot = 180 if crossed else 0
        t_fill = "#2563eb" if crossed else "#0f172a"
        c_fill = "#0f172a" if crossed else "#ffffff"
        ty = 34 if tri_top else 66
        cy = 66 if tri_top else 34
        parts = [
            '<line x1="12" y1="50" x2="88" y2="50" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="3 3"/>',
            f'<polygon points="{tx},{ty-11} {tx+11},{ty+9} {tx-11},{ty+9}" fill="{t_fill}" stroke="#0f172a" stroke-width="2" transform="rotate({t_rot} {tx} {ty})"/>',
            f'<circle cx="{cx}" cy="{cy}" r="10" fill="{c_fill}" stroke="#0f172a" stroke-width="2.2"/>',
        ]
        return "".join(parts)

    frames = [draw(i) for i in range(5)]
    ans_tx = xs[0] if rev_dir else xs[4]
    ans_cx = xs[4] if rev_dir else xs[0]
    ty = 34 if tri_top else 66
    cy = 66 if tri_top else 34

    def custom_wrong(tx, cx, t_rot, t_fill, c_fill):
        return (
            '<line x1="12" y1="50" x2="88" y2="50" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="3 3"/>'
            f'<polygon points="{tx},{ty-11} {tx+11},{ty+9} {tx-11},{ty+9}" fill="{t_fill}" stroke="#0f172a" stroke-width="2" transform="rotate({t_rot} {tx} {ty})"/>'
            f'<circle cx="{cx}" cy="{cy}" r="10" fill="{c_fill}" stroke="#0f172a" stroke-width="2.2"/>'
        )

    wrongs = [
        wrap_option_svg(custom_wrong(ans_tx, ans_cx, 0, "#2563eb", "#0f172a")),
        wrap_option_svg(custom_wrong(ans_tx, ans_cx, 180, "#0f172a", "#ffffff")),
        wrap_option_svg(custom_wrong(ans_cx, ans_tx, 180, "#2563eb", "#0f172a")),
        wrap_option_svg(custom_wrong(xs[1] if rev_dir else xs[3], xs[3] if rev_dir else xs[1], 180, "#2563eb", "#0f172a")),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Segitiga bergerak ke kanan dan lingkaran bergerak ke kiri pada lintasan horizontal, serta berbalik arah/warna setelah berpapasan. Gambar ke-5 adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Segitiga bergeser ke ujung kanan (x=80) dan lingkaran ke ujung kiri (x=20).\n"
            f"• Setelah melewati titik tengah, segitiga berbalik menghadap ke bawah (biru) dan lingkaran berubah menjadi hitam penuh.\n"
            f"Pilihan yang tepat adalah {kunci}."
        ),
    }


# =========================================================
# 8 PENALARAN MATRIKS 3x3 ARCHETYPES
# =========================================================

def matrix_xor_lines(pkg_idx, rng):
    """M1. Raven's XOR Garis 6-Segmen (Sisi Persegi + Diagonal) -> tumpang tindih saling menghapus."""
    segs = [
        (22, 22, 78, 22),  # 0: top
        (78, 22, 78, 78),  # 1: right
        (22, 78, 78, 78),  # 2: bottom
        (22, 22, 22, 78),  # 3: left
        (22, 22, 78, 78),  # 4: diag \
        (78, 22, 22, 78),  # 5: diag /
    ]

    def draw(mask):
        parts = ['<rect x="22" y="22" width="56" height="56" fill="none" stroke="#e2e8f0" stroke-width="1.5" stroke-dasharray="3 3"/>']
        for i, bit in enumerate(mask):
            if bit:
                x1, y1, x2, y2 = segs[i]
                parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0f172a" stroke-width="3.6" stroke-linecap="round"/>')
        return "".join(parts)

    banks = [
        [((1, 1, 0, 0, 1, 0), (0, 1, 1, 0, 0, 0)), ((0, 0, 1, 1, 0, 1), (1, 0, 1, 0, 1, 0)), ((1, 0, 1, 1, 1, 0), (1, 0, 0, 1, 0, 1))],
        [((1, 0, 1, 0, 0, 1), (1, 1, 0, 0, 0, 0)), ((0, 1, 0, 1, 1, 0), (0, 1, 1, 0, 1, 0)), ((0, 1, 1, 1, 0, 1), (0, 0, 1, 1, 1, 0))],
        [((1, 1, 0, 1, 0, 0), (0, 1, 1, 0, 0, 1)), ((0, 0, 1, 1, 1, 1), (0, 1, 0, 1, 0, 1)), ((1, 0, 1, 0, 1, 1), (1, 1, 0, 0, 0, 1))],
    ]
    rows = banks[pkg_idx % len(banks)]
    cells = []
    for m1, m2 in rows:
        m3 = tuple(a ^ b for a, b in zip(m1, m2))
        cells.extend([draw(m1), draw(m2), draw(m3)])
    ans = tuple(a ^ b for a, b in zip(rows[2][0], rows[2][1]))
    or_mask = tuple(a | b for a, b in zip(rows[2][0], rows[2][1]))
    and_mask = tuple(a & b for a, b in zip(rows[2][0], rows[2][1]))
    cand_wrongs = [
        or_mask,
        and_mask,
        tuple(1 - x if i == 0 else x for i, x in enumerate(ans)),
        tuple(1 - x if i == 4 else x for i, x in enumerate(ans)),
        tuple(1 - x if i == 2 else x for i, x in enumerate(ans)),
        (1, 1, 1, 1, 0, 0),
    ]
    wrongs = []
    seen = {ans}
    for wm in cand_wrongs:
        if wm not in seen:
            seen.add(wm)
            wrongs.append(wrap_option_svg(draw(wm)))
        if len(wrongs) == 4:
            break
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Pada matriks 3×3 berikut berlaku operasi logika XOR: garis yang hanya ada di Kolom 1 atau Kolom 2 akan muncul di Kolom 3, sedangkan garis yang sama (tumpang tindih) saling menghapus. Gambar (?) yang tepat adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Terapkan aturan XOR pada Baris 3: gabungkan garis Kolom 1 dan Kolom 2 lalu hapus segmen yang muncul di kedua kolom secara bersamaan. "
            f"Hasil yang tepat ditunjukkan oleh pilihan {kunci}."
        ),
    }


def matrix_and_intersection(pkg_idx, rng):
    """M2. Operasi Irisan (AND) pada Kisi 9 Titik (3x3)."""
    def draw(mask):
        parts = []
        for idx in range(9):
            r, c = divmod(idx, 3)
            cx, cy = 24 + c * 26, 24 + r * 26
            if mask[idx]:
                parts.append(f'<circle cx="{cx}" cy="{cy}" r="8" fill="#1e293b" stroke="#0f172a" stroke-width="1.5"/>')
            else:
                parts.append(f'<circle cx="{cx}" cy="{cy}" r="3" fill="#e2e8f0"/>')
        return "".join(parts)

    banks = [
        [
            ((1, 1, 0, 1, 0, 0, 0, 0, 0), (0, 1, 1, 1, 0, 1, 0, 0, 0)),
            ((0, 0, 0, 0, 1, 1, 0, 1, 1), (0, 0, 1, 0, 1, 0, 1, 1, 0)),
            ((1, 0, 1, 0, 1, 0, 1, 0, 1), (1, 1, 0, 0, 1, 1, 0, 0, 1)),
        ],
        [
            ((1, 0, 1, 1, 1, 0, 0, 0, 0), (0, 0, 1, 1, 0, 1, 0, 0, 0)),
            ((0, 1, 0, 0, 1, 1, 1, 0, 0), (0, 1, 1, 0, 0, 1, 0, 1, 0)),
            ((0, 1, 0, 1, 1, 1, 0, 1, 0), (1, 1, 0, 0, 1, 0, 0, 1, 1)),
        ],
        [
            ((1, 1, 0, 0, 1, 1, 0, 0, 1), (0, 1, 1, 1, 1, 0, 0, 1, 1)),
            ((0, 1, 1, 1, 0, 0, 1, 0, 1), (1, 1, 0, 0, 0, 1, 1, 0, 0)),
            ((1, 0, 1, 1, 0, 1, 1, 1, 0), (0, 0, 1, 1, 1, 1, 0, 1, 1)),
        ],
        [
            ((1, 0, 0, 1, 1, 0, 1, 0, 1), (1, 1, 0, 0, 1, 1, 1, 0, 0)),
            ((0, 1, 1, 0, 1, 0, 1, 1, 0), (1, 1, 0, 1, 1, 0, 0, 1, 1)),
            ((1, 1, 0, 1, 0, 1, 0, 1, 1), (0, 1, 1, 1, 0, 0, 1, 1, 1)),
        ],
        [
            ((0, 1, 1, 1, 0, 1, 0, 0, 1), (1, 1, 0, 1, 1, 0, 1, 0, 1)),
            ((1, 0, 1, 0, 1, 1, 1, 1, 0), (1, 1, 1, 0, 0, 1, 0, 1, 0)),
            ((1, 1, 1, 0, 1, 0, 0, 1, 1), (0, 1, 1, 1, 1, 0, 1, 0, 1)),
        ],
        [
            ((1, 0, 1, 0, 0, 1, 1, 1, 0), (1, 1, 0, 1, 0, 1, 0, 1, 1)),
            ((0, 1, 0, 1, 1, 1, 0, 0, 1), (1, 1, 1, 0, 1, 0, 1, 0, 1)),
            ((1, 1, 0, 0, 1, 1, 1, 0, 1), (0, 1, 1, 1, 1, 0, 1, 1, 0)),
        ],
    ]
    rows = banks[pkg_idx % len(banks)]
    cells = []
    for m1, m2 in rows:
        m3 = tuple(a & b for a, b in zip(m1, m2))
        cells.extend([draw(m1), draw(m2), draw(m3)])
    ans = tuple(a & b for a, b in zip(rows[2][0], rows[2][1]))
    or_m = tuple(a | b for a, b in zip(rows[2][0], rows[2][1]))
    xor_m = tuple(a ^ b for a, b in zip(rows[2][0], rows[2][1]))
    cands = [
        or_m,
        xor_m,
        rows[2][0],
        rows[2][1],
        (1, 0, 1, 0, 1, 0, 1, 0, 1),
    ]
    wrongs = []
    seen = {ans}
    for cm in cands:
        if cm not in seen:
            seen.add(cm)
            wrongs.append(wrap_option_svg(draw(cm)))
        if len(wrongs) == 4:
            break
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Amati hubungan irisan (AND) titik besar pada setiap baris matriks 3×3 berikut: Kolom 3 hanya mempertahankan titik yang sama-sama muncul di Kolom 1 dan Kolom 2. Gambar (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Dengan mengambil irisan posisi titik besar antara Kolom 1 dan Kolom 2 pada Baris 3, "
            f"hanya posisi yang muncul di keduanya yang dipertahankan. Jawaban yang tepat adalah {kunci}."
        ),
    }


def matrix_subtraction(pkg_idx, rng):
    """M3. Pengurangan Visual (Kolom 1 - Kolom 2 = Kolom 3) dengan 6 Batang."""
    def draw(bits):
        parts = ['<rect x="20" y="18" width="60" height="64" rx="4" fill="none" stroke="#e2e8f0" stroke-width="1.5"/>']
        for i in range(6):
            if bits[i]:
                y = 24 + i * 10
                parts.append(f'<rect x="28" y="{y}" width="44" height="6" rx="3" fill="#0f172a"/>')
        return "".join(parts)

    rows = [
        ((1, 1, 1, 1, 0, 0), (0, 1, 0, 1, 0, 0)),
        ((0, 1, 1, 1, 1, 1), (0, 1, 0, 0, 1, 0)),
        ((1, 1, 0, 1, 1, 1), (1, 0, 0, 1, 0, 0)),
    ] if pkg_idx % 2 == 1 else [
        ((1, 1, 1, 0, 1, 0), (1, 0, 1, 0, 0, 0)),
        ((0, 1, 1, 1, 1, 0), (0, 0, 1, 1, 0, 0)),
        ((1, 0, 1, 1, 1, 1), (0, 0, 1, 0, 1, 0)),
    ]
    cells = []
    for b1, b2 in rows:
        b3 = tuple(1 if (a == 1 and b == 0) else 0 for a, b in zip(b1, b2))
        cells.extend([draw(b1), draw(b2), draw(b3)])
    ans = tuple(1 if (a == 1 and b == 0) else 0 for a, b in zip(rows[2][0], rows[2][1]))
    cands = [
        rows[2][1],
        rows[2][0],
        tuple(1 - x if i == 1 else x for i, x in enumerate(ans)),
        tuple(1 - x if i == 5 else x for i, x in enumerate(ans)),
        (1, 1, 1, 1, 1, 1),
    ]
    wrongs = []
    seen = {ans}
    for cm in cands:
        if cm not in seen:
            seen.add(cm)
            wrongs.append(wrap_option_svg(draw(cm)))
        if len(wrongs) == 4:
            break
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Pada matriks 3×3 ini, Kolom 3 adalah sisa batang setelah batang pada posisi Kolom 2 dikurangkan dari Kolom 1 (Kolom 1 − Kolom 2). Gambar (?) yang tepat adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Kurangkan posisi batang di Kolom 2 dari Kolom 1 pada Baris 3 sehingga hanya menyisakan batang yang tidak berada di Kolom 2. "
            f"Konfigurasi sisa batang yang tepat adalah {kunci}."
        ),
    }


def matrix_outer_inner_combine(pkg_idx, rng):
    """M4. Penggabungan Rangka Luar (Kolom 1) + Simbol Dalam (Kolom 2) = Kolom 3."""
    outers = ["circle", "square", "hexagon"] if pkg_idx % 2 == 1 else ["diamond", "circle", "square"]
    inners = ["plus", "x", "dot"]

    def draw_outer(sh):
        if sh == "circle":
            return '<circle cx="50" cy="50" r="30" fill="none" stroke="#0f172a" stroke-width="2.6"/>'
        if sh == "square":
            return '<rect x="21" y="21" width="58" height="58" fill="none" stroke="#0f172a" stroke-width="2.6"/>'
        if sh == "diamond":
            return '<polygon points="50,18 82,50 50,82 18,50" fill="none" stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round"/>'
        pts = " ".join(f"{50+30*math.cos(math.radians(k*60)):.1f},{50+30*math.sin(math.radians(k*60)):.1f}" for k in range(6))
        return f'<polygon points="{pts}" fill="none" stroke="#0f172a" stroke-width="2.6" stroke-linejoin="round"/>'

    def draw_inner(sym):
        if sym == "plus":
            return '<line x1="37" y1="50" x2="63" y2="50" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/><line x1="50" y1="37" x2="50" y2="63" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>'
        if sym == "x":
            return '<line x1="39" y1="39" x2="61" y2="61" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/><line x1="61" y1="39" x2="39" y2="61" stroke="#2563eb" stroke-width="3.2" stroke-linecap="round"/>'
        return '<circle cx="50" cy="50" r="9" fill="#2563eb" stroke="#0f172a" stroke-width="1.8"/>'

    cells = []
    for r in range(3):
        o_sh = outers[r]
        i_sy = inners[(r + pkg_idx) % 3]
        cells.append(draw_outer(o_sh))
        cells.append(draw_inner(i_sy))
        cells.append(draw_outer(o_sh) + draw_inner(i_sy))

    ans_o = outers[2]
    ans_i = inners[(2 + pkg_idx) % 3]
    other_o = [o for o in outers if o != ans_o]
    other_i = [i for i in inners if i != ans_i]
    wrongs = [
        wrap_option_svg(draw_outer(other_o[0]) + draw_inner(ans_i)),
        wrap_option_svg(draw_outer(ans_o) + draw_inner(other_i[0])),
        wrap_option_svg(draw_outer(ans_o) + draw_inner(other_i[1])),
        wrap_option_svg(draw_outer(other_o[1]) + draw_inner(other_i[0])),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Amati aturan penyusunan pada matriks 3×3: Kolom 1 menentukan bingkai luar dan Kolom 2 menentukan simbol di bagian dalam. Gambar yang tepat untuk sel (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Kolom 3 selalu menggabungkan bingkai luar dari Kolom 1 ({ans_o}) dengan simbol biru bagian dalam dari Kolom 2 ({ans_i}). "
            f"Pilihan yang tepat adalah {kunci}."
        ),
    }


def matrix_grid_shift(pkg_idx, rng):
    """M5. Pergeseran Kotak & Titik pada Kisi 3x3 di Dalam Matriks."""
    def draw(sq_rc, dt_rc):
        parts = []
        for r in range(3):
            for c in range(3):
                x, y = 20 + c * 20, 20 + r * 20
                parts.append(f'<rect x="{x}" y="{y}" width="20" height="20" fill="#ffffff" stroke="#94a3b8" stroke-width="1.3"/>')
                if (r, c) == sq_rc:
                    parts.append(f'<rect x="{x+3}" y="{y+3}" width="14" height="14" fill="#1e293b"/>')
                if (r, c) == dt_rc:
                    parts.append(f'<circle cx="{x+10}" cy="{y+10}" r="5" fill="#2563eb" stroke="#ffffff" stroke-width="1.2"/>')
        return "".join(parts)

    s0 = pkg_idx % 3
    d0 = (pkg_idx // 3) % 3
    cells = []
    for r in range(3):
        for c in range(3):
            sq = ((r + s0) % 3, (c + r) % 3)
            dt = ((2 - r + d0) % 3, (2 - c) % 3)
            cells.append(draw(sq, dt))
    ans_sq = ((2 + s0) % 3, (2 + 2) % 3)
    ans_dt = (d0 % 3, 0)
    wrongs = [
        wrap_option_svg(draw(ans_sq, (0, 1))),
        wrap_option_svg(draw(ans_sq, (2, 2))),
        wrap_option_svg(draw(((2 + s0) % 3, 0), ans_dt)),
        wrap_option_svg(draw((0, 1), (1, 1))),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Perhatikan pergerakan koordinat kotak hitam dan lingkaran biru di dalam masing-masing sel kisi 3×3. Gambar yang tepat mengisi sel (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Kotak hitam bergeser 1 kolom ke kanan di setiap kolom dan 1 baris ke bawah di setiap baris.\n"
            f"• Titik biru bergeser mundur dari kanan-bawah menuju kiri-atas hingga berada di sel kiri-atas pada pojok kanan bawah matriks.\n"
            f"Jawaban yang tepat adalah {kunci}."
        ),
    }


def matrix_row_rotation(pkg_idx, rng):
    """M6. Rotasi Bertingkat per Baris (+90°) pada Bentuk Asimetris + Warna Baris."""
    row_shapes = ["chevron", "pacman", "hook"]
    row_fills = ["#ffffff", "#93c5fd", "#1e293b"]

    def draw(sh, ang, fill):
        if sh == "chevron":
            return (
                f'<polygon points="50,20 76,72 50,56 24,72" fill="{fill}" stroke="#0f172a" stroke-width="2.4" '
                f'stroke-linejoin="round" transform="rotate({ang} 50 50)"/>'
            )
        if sh == "pacman":
            return (
                f'<path d="M 50 50 L 76 35 A 30 30 0 1 0 76 65 Z" fill="{fill}" stroke="#0f172a" stroke-width="2.4" '
                f'stroke-linejoin="round" transform="rotate({ang} 50 50)"/>'
            )
        return (
            f'<path d="M 32 22 L 46 22 L 46 62 L 72 62 L 72 76 L 32 76 Z" fill="{fill}" stroke="#0f172a" stroke-width="2.4" '
            f'stroke-linejoin="round" transform="rotate({ang} 50 50)"/>'
        )

    shift = pkg_idx % 3
    cells = []
    for r in range(3):
        sh = row_shapes[(r + shift) % 3]
        fl = row_fills[r]
        base_a = (r * 90) % 360
        for c in range(3):
            cells.append(draw(sh, (base_a + c * 90) % 360, fl))

    ans_sh = row_shapes[(2 + shift) % 3]
    ans_fl = row_fills[2]
    ans_a = (180 + 180) % 360
    wrongs = [
        wrap_option_svg(draw(ans_sh, (ans_a + 90) % 360, ans_fl)),
        wrap_option_svg(draw(ans_sh, (ans_a + 180) % 360, ans_fl)),
        wrap_option_svg(draw(ans_sh, ans_a, row_fills[0])),
        wrap_option_svg(draw(row_shapes[(1 + shift) % 3], ans_a, ans_fl)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Setiap baris pada matriks 3×3 menggunakan bentuk dan warna tertentu yang berotasi konsisten dari kiri ke kanan. Gambar yang tepat untuk sel (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Pada Baris 3, objek berotasi +90° searah jarum jam pada tiap kolom sambil mempertahankan warna hitam penuh, "
            f"sehingga orientasi pada Kolom 3 kembali ke sudut {ans_a}° seperti pilihan {kunci}."
        ),
    }


def matrix_visual_addition(pkg_idx, rng):
    """M7. Penjumlahan Jumlah Titik (Kolom 1 + Kolom 2 = Kolom 3) dalam Poligon Baris."""
    pip_pos = {
        1: [(0, 0)],
        2: [(-9, 0), (9, 0)],
        3: [(-9, 7), (9, 7), (0, -8)],
        4: [(-9, -8), (9, -8), (-9, 8), (9, 8)],
        5: [(-9, -8), (9, -8), (0, 0), (-9, 8), (9, 8)],
        6: [(-10, -9), (10, -9), (-10, 0), (10, 0), (-10, 9), (10, 9)],
    }
    shapes = ["circle", "square", "diamond"]

    def draw(sh, cnt):
        if sh == "circle":
            frame = '<circle cx="50" cy="50" r="30" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>'
        elif sh == "square":
            frame = '<rect x="22" y="22" width="56" height="56" rx="4" fill="#ffffff" stroke="#0f172a" stroke-width="2.4"/>'
        else:
            frame = '<polygon points="50,16 84,50 50,84 16,50" fill="#ffffff" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/>'
        dots = "".join(f'<circle cx="{50+dx}" cy="{50+dy}" r="4.2" fill="#2563eb" stroke="#0f172a" stroke-width="1"/>' for dx, dy in pip_pos[cnt])
        return frame + dots

    add_banks = [
        [(1, 2), (2, 3), (3, 1)],
        [(2, 2), (1, 4), (3, 2)],
        [(1, 3), (2, 2), (1, 4)],
    ]
    add_rows = add_banks[pkg_idx % len(add_banks)]
    cells = []
    for r, (a, b) in enumerate(add_rows):
        sh = shapes[r]
        cells.extend([draw(sh, a), draw(sh, b), draw(sh, a + b)])
    ans_sh = shapes[2]
    ans_cnt = add_rows[2][0] + add_rows[2][1]
    alt_cnt_1 = ans_cnt + 1 if ans_cnt < 6 else ans_cnt - 2
    alt_cnt_2 = ans_cnt - 1 if ans_cnt > 1 else ans_cnt + 2
    wrongs = [
        wrap_option_svg(draw(ans_sh, alt_cnt_1)),
        wrap_option_svg(draw(ans_sh, alt_cnt_2)),
        wrap_option_svg(draw(shapes[0], ans_cnt)),
        wrap_option_svg(draw(shapes[1], ans_cnt)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Amati hubungan jumlah titik biru antar-kolom pada setiap baris matriks 3×3 berikut. Gambar yang tepat untuk sel (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Pada tiap baris, bingkai memiliki bentuk yang tetap sedangkan jumlah titik biru di Kolom 3 merupakan hasil penjumlahan Kolom 1 + Kolom 2 "
            f"({add_rows[2][0]} + {add_rows[2][1]} = {ans_cnt} titik di dalam belah ketupat). Jawaban yang tepat adalah {kunci}."
        ),
    }


def matrix_latin_hatch(pkg_idx, rng):
    """M8. Latin Square 3x3 dengan Arsiran Garis Diagonal Nyata (Unique ClipPath ID) + Penanda Sudut."""
    shapes = ["circle", "triangle", "square"]
    fills = ["empty", "hatch", "solid"]
    corners = [(20, 20), (80, 20), (80, 80)]

    def draw(sh, fm, corner):
        parts = []
        f_col = "#1e293b" if fm == "solid" else "#ffffff"
        if sh == "circle":
            geom = f'<circle cx="50" cy="50" r="24" fill="{f_col}" stroke="#0f172a" stroke-width="2.4"/>'
        elif sh == "square":
            geom = f'<rect x="27" y="27" width="46" height="46" fill="{f_col}" stroke="#0f172a" stroke-width="2.4"/>'
        else:
            geom = f'<polygon points="50,24 74,70 26,70" fill="{f_col}" stroke="#0f172a" stroke-width="2.4" stroke-linejoin="round"/>'

        if fm == "hatch":
            uid = next_uid()
            if sh == "circle":
                clip_geom = '<circle cx="50" cy="50" r="23"/>'
            elif sh == "square":
                clip_geom = '<rect x="28" y="28" width="44" height="44"/>'
            else:
                clip_geom = '<polygon points="50,25 73,69 27,69"/>'
            parts.append(f'<defs><clipPath id="hc-{uid}">{clip_geom}</clipPath></defs>')
            parts.append(geom)
            lines = "".join(
                f'<line x1="{x}" y1="20" x2="{x-40}" y2="80" stroke="#475569" stroke-width="2.2"/>'
                for x in range(25, 115, 9)
            )
            parts.append(f'<g clip-path="url(#hc-{uid})">{lines}</g>')
            # redraw crisp outline
            parts.append(geom.replace(f'fill="{f_col}"', 'fill="none"'))
        else:
            parts.append(geom)
        cx, cy = corner
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="5" fill="#2563eb"/>')
        return "".join(parts)

    s_off = pkg_idx % 3
    f_off = (pkg_idx + 1) % 3
    c_off = (pkg_idx + 2) % 3
    cells = []
    for r in range(3):
        for c in range(3):
            sh = shapes[(r + c + s_off) % 3]
            fm = fills[(r + 2 * c + f_off) % 3]
            cr = corners[(2 * r + c + c_off) % 3]
            cells.append(draw(sh, fm, cr))

    ans_sh = shapes[(4 + s_off) % 3]
    ans_fm = fills[(6 + f_off) % 3]
    ans_cr = corners[(6 + c_off) % 3]
    other_sh = [s for s in shapes if s != ans_sh]
    other_fm = [f for f in fills if f != ans_fm]
    other_cr = [c for c in corners if c != ans_cr]
    wrongs = [
        wrap_option_svg(draw(other_sh[0], ans_fm, ans_cr)),
        wrap_option_svg(draw(ans_sh, other_fm[0], ans_cr)),
        wrap_option_svg(draw(ans_sh, ans_fm, other_cr[0])),
        wrap_option_svg(draw(other_sh[1], other_fm[1], ans_cr)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Setiap baris dan kolom matriks 3×3 berikut memuat ketiga bangun, ketiga jenis arsiran (polos, garis diagonal, hitam), dan ketiga posisi titik sudut tepat satu kali. Gambar (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Berdasarkan aturan Latin Square pada Baris 3 dan Kolom 3, unsur yang belum muncul adalah bangun {ans_sh} dengan arsiran {ans_fm}. "
            f"Pilihan yang memenuhi seluruh aturan adalah {kunci}."
        ),
    }


def serial_hots_orbit_toggle(pkg_idx, rng):
    """11 (HOTS Serial). Penunjuk luar CW + orbit titik CCW selang warna + paritas inti pusat."""
    o_start = (pkg_idx * 45) % 360
    o_step = 45 if pkg_idx % 2 == 1 else 90
    d_start = (pkg_idx * 3) % 8
    d_step = -1 if pkg_idx % 3 != 0 else -2  # CCW

    def draw(outer_deg, dot_idx, dot_dark, core_filled):
        parts = [
            '<circle cx="50" cy="50" r="30" fill="none" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="3 2"/>',
            '<rect x="14" y="14" width="72" height="72" rx="10" fill="none" stroke="#cbd5e1" stroke-width="1.2"/>',
        ]
        # Outer pointer triangle on rim
        rad_o = math.radians(outer_deg - 90)
        tip_x, tip_y = 50 + 38 * math.cos(rad_o), 50 + 38 * math.sin(rad_o)
        b1_x, b1_y = 50 + 31 * math.cos(rad_o - 0.18), 50 + 31 * math.sin(rad_o - 0.18)
        b2_x, b2_y = 50 + 31 * math.cos(rad_o + 0.18), 50 + 31 * math.sin(rad_o + 0.18)
        parts.append(f'<polygon points="{tip_x:.1f},{tip_y:.1f} {b1_x:.1f},{b1_y:.1f} {b2_x:.1f},{b2_y:.1f}" fill="#0f172a"/>')
        # Orbiting dot CCW
        rad_d = math.radians((dot_idx % 8) * 45 - 90)
        dx, dy = 50 + 23 * math.cos(rad_d), 50 + 23 * math.sin(rad_d)
        dfill = "#0f172a" if dot_dark else "#ffffff"
        parts.append(f'<circle cx="{dx:.1f}" cy="{dy:.1f}" r="5.5" fill="{dfill}" stroke="#0f172a" stroke-width="2"/>')
        # Center polygon alternating filled/hollow
        cfill = "#2563eb" if core_filled else "#ffffff"
        parts.append(f'<polygon points="50,39 60,50 50,61 40,50" fill="{cfill}" stroke="#1d4ed8" stroke-width="2.2"/>')
        return "".join(parts)

    seq = []
    for i in range(5):
        o_ang = (o_start + i * o_step) % 360
        d_idx = (d_start + i * d_step) % 8
        dot_dark = (i % 2 == 0) if (pkg_idx % 2 == 1) else (i % 2 == 1)
        core_filled = (i % 2 == 1) if (pkg_idx % 3 == 1) else (i % 2 == 0)
        seq.append((o_ang, d_idx, dot_dark, core_filled))

    frames = [draw(*s) for s in seq]
    ans = seq[4]
    oa, di, dd, cf = ans
    # Tight 1-feature-off distractors
    wrongs = [
        wrap_option_svg(draw((oa + 45) % 360, di, dd, cf)),
        wrap_option_svg(draw(oa, (di + 1) % 8, dd, cf)),
        wrap_option_svg(draw(oa, di, not dd, cf)),
        wrap_option_svg(draw(oa, di, dd, not cf)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Amati secara simultan arah rotasi penunjuk tepi, orbit lingkaran kecil, serta paritas warna inti tengah. Gambar ke-5 yang tepat adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Terapkan 3 aturan terpisah serentak:\n"
            f"1) Penunjuk segitiga luar berputar CW +{o_step}° tiap langkah.\n"
            f"2) Lingkaran orbit bergerak CCW ({abs(d_step)*45}°) dan berganti warna hitam/putih tiap langkah.\n"
            f"3) Belah ketupat inti berganti status isi/kosong tiap langkah.\n"
            f"Hanya pilihan {kunci} yang memenuhi ketiganya."
        ),
    }


def serial_hots_dual_grid_xor(pkg_idx, rng):
    """12 (HOTS Serial). Kisi 3x3 dua token bergerak + indikator sudut CW & diagonal selang-seling."""
    snake = [(0, 0), (0, 1), (0, 2), (1, 2), (1, 1), (1, 0), (2, 0), (2, 1), (2, 2)]
    a0 = pkg_idx % 9
    a_step = 2
    b_path = [(2, 2), (1, 1), (0, 0), (1, 1), (2, 2)] if pkg_idx % 2 == 1 else [(0, 2), (1, 1), (2, 0), (1, 1), (0, 2)]
    c0 = pkg_idx % 4

    def draw(rc_a, rc_b, corner_idx, slash_fwd):
        parts = []
        for r in range(3):
            for c in range(3):
                x, y = 17 + c * 22, 17 + r * 22
                parts.append(f'<rect x="{x}" y="{y}" width="22" height="22" fill="#ffffff" stroke="#94a3b8" stroke-width="1.3"/>')
                if (r, c) == rc_a:
                    parts.append(f'<rect x="{x+4}" y="{y+4}" width="14" height="14" rx="2" fill="#0f172a"/>')
                if (r, c) == rc_b:
                    parts.append(f'<circle cx="{x+11}" cy="{y+11}" r="5.5" fill="#2563eb" stroke="#ffffff" stroke-width="1.3"/>')
        corners = [(14, 14), (86, 14), (86, 86), (14, 86)]
        cx, cy = corners[corner_idx % 4]
        parts.append(f'<circle cx="{cx}" cy="{cy}" r="4.5" fill="#d97706"/>')
        if slash_fwd:
            parts.append('<line x1="12" y1="88" x2="22" y2="78" stroke="#0f172a" stroke-width="2.2"/>')
        else:
            parts.append('<line x1="12" y1="78" x2="22" y2="88" stroke="#0f172a" stroke-width="2.2"/>')
        return "".join(parts)

    seq = [(snake[(a0 + i * a_step) % 9], b_path[i], (c0 + i) % 4, i % 2 == 0) for i in range(5)]
    frames = [draw(*s) for s in seq]
    aa, bb, cc, sf = seq[4]
    alt_b = (1, 1) if bb != (1, 1) else (0, 0)
    wrongs = [
        wrap_option_svg(draw(snake[(a0 + 4 * a_step + 1) % 9], bb, cc, sf)),
        wrap_option_svg(draw(aa, alt_b, cc, sf)),
        wrap_option_svg(draw(aa, bb, (cc + 1) % 4, sf)),
        wrap_option_svg(draw(aa, bb, cc, not sf)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Cermati perpindahan kotak hitam zig-zag, lingkaran biru diagonal, titik jingga sudut, dan garis miring pojok. Kelanjutan yang tepat adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"• Kotak hitam bergerak pola ular (+2 petak/langkah), lingkaran biru bolak-balik di diagonal utama.\n"
            f"• Titik jingga berpindah 1 sudut CW tiap langkah dan tanda garis miring pojok kiri bawah berbalik arah setiap langkah.\n"
            f"Gambar yang akurat seluruh elemennya adalah {kunci}."
        ),
    }


def serial_hots_nested_layers(pkg_idx, rng):
    """13 (HOTS Serial). Tiga lapis konsentris: palang luar CW, palang tengah CCW, jumlah titik 1..4 siklik."""
    rot_out_0 = (pkg_idx * 45) % 360
    rot_in_0 = (pkg_idx * 45 + 90) % 360
    pip0 = pkg_idx % 4

    def draw(out_deg, in_deg, pip_cnt, pip_blue):
        parts = [
            f'<g transform="rotate({out_deg} 50 50)">'
            '<rect x="16" y="16" width="68" height="68" rx="12" fill="none" stroke="#0f172a" stroke-width="2.2"/>'
            '<rect x="46" y="11" width="8" height="10" fill="#0f172a"/>'
            '</g>',
            f'<g transform="rotate({in_deg} 50 50)">'
            '<line x1="50" y1="24" x2="50" y2="76" stroke="#475569" stroke-width="2.2" stroke-dasharray="4 3"/>'
            '<circle cx="50" cy="24" r="3.5" fill="#475569"/>'
            '</g>',
        ]
        col = "#2563eb" if pip_blue else "#0f172a"
        offsets = {
            1: [(50, 50)],
            2: [(44, 50), (56, 50)],
            3: [(50, 43), (44, 54), (56, 54)],
            4: [(44, 44), (56, 44), (44, 56), (56, 56)],
        }[pip_cnt]
        for px, py in offsets:
            parts.append(f'<circle cx="{px}" cy="{py}" r="3.8" fill="{col}"/>')
        return "".join(parts)

    seq = [
        ((rot_out_0 + i * 90) % 360, (rot_in_0 - i * 45) % 360, ((pip0 + i) % 4) + 1, i % 2 == 1)
        for i in range(5)
    ]
    frames = [draw(*s) for s in seq]
    oo, ii, pp, pb = seq[4]
    wrongs = [
        wrap_option_svg(draw((oo + 90) % 360, ii, pp, pb)),
        wrap_option_svg(draw(oo, (ii + 45) % 360, pp, pb)),
        wrap_option_svg(draw(oo, ii, (pp % 4) + 1, pb)),
        wrap_option_svg(draw(oo, ii, pp, not pb)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(frames[4]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Serial Gambar",
        "soal": "Tiga aturan bekerja bersamaan pada bangun luar bertakik, garis putus-putus dalam, dan titik pusat. Gambar kelima yang benar adalah ...",
        "svg": build_serial_svg(frames[:4]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"1) Takik kotak luar berputar +90° searah jarum jam.\n"
            f"2) Garis putus-putus berputar 45° berlawanan arah jarum jam.\n"
            f"3) Jumlah titik inti naik siklik 1→2→3→4→1 sambil berganti warna hitam/biru.\n"
            f"Opsi tepat adalah {kunci}."
        ),
    }


def matrix_hots_xor_rotate(pkg_idx, rng):
    """9 (HOTS Matrix). Col 3 = (Col 1 XOR Col 2) lalu dirotasi 90° CW + paritas titik pusat."""
    def rot_cw(mask):
        # bits 0=N, 1=E, 2=S, 3=W -> N->E(1), E->S(2), S->W(3), W->N(0)
        res = 0
        for b in range(4):
            if mask & (1 << b):
                res |= (1 << ((b + 1) % 4))
        return res

    def rot_ccw(mask):
        res = 0
        for b in range(4):
            if mask & (1 << b):
                res |= (1 << ((b - 1) % 4))
        return res

    def draw(mask, odd_fill):
        parts = ['<circle cx="50" cy="50" r="30" fill="none" stroke="#cbd5e1" stroke-width="1.4"/>']
        coords = [(50, 50, 50, 18), (50, 50, 82, 50), (50, 50, 50, 82), (50, 50, 18, 50)]
        tips = [(50, 18), (82, 50), (50, 82), (18, 50)]
        for b in range(4):
            if mask & (1 << b):
                x1, y1, x2, y2 = coords[b]
                tx, ty = tips[b]
                parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0f172a" stroke-width="3.4" stroke-linecap="round"/>')
                parts.append(f'<circle cx="{tx}" cy="{ty}" r="4.2" fill="#2563eb"/>')
        pop = bin(mask).count("1")
        fill = "#0f172a" if odd_fill else "#ffffff"
        parts.append(f'<circle cx="50" cy="50" r="6" fill="{fill}" stroke="#0f172a" stroke-width="2"/>')
        return "".join(parts)

    # Pick non-trivial masks where XOR is non-zero and not invariant under 90deg rot
    candidates = [1, 2, 3, 4, 6, 7, 8, 9, 11, 12, 13, 14]
    rows = []
    for _ in range(50):
        rows = []
        ok = True
        for r in range(3):
            m1 = rng.choice(candidates)
            m2 = rng.choice(candidates)
            xr = m1 ^ m2
            if xr in (0, 5, 10, 15) or (m1 & m2) == 0:  # avoid 0, 180-sym, or disjoint XOR==OR
                ok = False
                break
            m3 = rot_cw(xr)
            m_or = rot_cw(m1 | m2)
            if m3 in (xr, rot_ccw(xr), m_or):
                ok = False
                break
            rows.append([m1, m2, m3])
        if ok:
            break

    cells = []
    for r in range(3):
        for c in range(3):
            m = rows[r][c]
            odd = (bin(m).count("1") % 2 == 1)
            cells.append(draw(m, odd))

    m1_t, m2_t, ans_m = rows[2]
    ans_xr = m1_t ^ m2_t
    ans_odd = (bin(ans_m).count("1") % 2 == 1)
    # Build 4 guaranteed distinct (mask, odd) wrong variants
    cand_variants = [
        (ans_xr, ans_odd),
        (rot_ccw(ans_xr), ans_odd),
        (rot_cw(m1_t | m2_t), (bin(rot_cw(m1_t | m2_t)).count("1") % 2 == 1)),
        (ans_m, not ans_odd),
        (ans_xr, not ans_odd),
        (rot_cw(ans_m), bin(rot_cw(ans_m)).count("1") % 2 == 1),
    ]
    wrongs = []
    seen_vars = {(ans_m, ans_odd)}
    for vm, vo in cand_variants:
        if (vm, vo) not in seen_vars:
            seen_vars.add((vm, vo))
            wrongs.append(wrap_option_svg(draw(vm, vo)))
        if len(wrongs) == 4:
            break
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Pada tiap baris, Kolom 3 dibentuk dari penggabungan bersyarat Kolom 1 dan Kolom 2 lalu dirotasi, dengan warna titik pusat sesuai paritas jumlah tangkai. Gambar (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Aturan 2 tahap tiap baris: (1) Terapkan XOR pada tangkai Kolom 1 dan Kolom 2 (tangkai di posisi sama saling menghapus); "
            f"(2) Putar hasilnya 90° searah jarum jam; (3) Titik pusat berwarna hitam bila jumlah tangkai ganjil, putih bila genap. Jawaban benar adalah {kunci}."
        ),
    }


def matrix_hots_latin_dual_attr(pkg_idx, rng):
    """10 (HOTS Matrix). Latin Square 4 atribut: Bentuk x Isian x Titik Sudut x Jumlah Pips (1..3)."""
    shapes = ["circle", "square", "diamond"]
    fills = ["plain", "blue", "dark"]
    corners = [(20, 20), (80, 20), (80, 80)]
    pips_list = [1, 2, 3]
    rng.shuffle(shapes)
    rng.shuffle(fills)
    rng.shuffle(corners)
    rng.shuffle(pips_list)

    def draw(sh, fl, cr, pip):
        fill_hex = {"plain": "#ffffff", "blue": "#93c5fd", "dark": "#1e293b"}[fl]
        pip_hex = "#ffffff" if fl == "dark" else "#0f172a"
        parts = []
        if sh == "circle":
            parts.append(f'<circle cx="50" cy="50" r="26" fill="{fill_hex}" stroke="#0f172a" stroke-width="2.4"/>')
        elif sh == "square":
            parts.append(f'<rect x="24" y="24" width="52" height="52" rx="4" fill="{fill_hex}" stroke="#0f172a" stroke-width="2.4"/>')
        else:
            parts.append(f'<polygon points="50,20 80,50 50,80 20,50" fill="{fill_hex}" stroke="#0f172a" stroke-width="2.4"/>')
        cx, cy = cr
        parts.append(f'<polygon points="{cx},{cy-6} {cx+6},{cy+4} {cx-6},{cy+4}" fill="#d97706" stroke="#0f172a" stroke-width="1"/>')
        pts = {1: [(50, 50)], 2: [(43, 50), (57, 50)], 3: [(50, 42), (43, 55), (57, 55)]}[pip]
        for px, py in pts:
            parts.append(f'<circle cx="{px}" cy="{py}" r="3.6" fill="{pip_hex}"/>')
        return "".join(parts)

    cells = []
    ans_attrs = None
    for r in range(3):
        for c in range(3):
            sh = shapes[(r + c) % 3]
            fl = fills[(r + 2 * c) % 3]
            cr = corners[(2 * r + c) % 3]
            pp = pips_list[(r + c + 1) % 3]
            cells.append(draw(sh, fl, cr, pp))
            if r == 2 and c == 2:
                ans_attrs = (sh, fl, cr, pp)

    sh_a, fl_a, cr_a, pp_a = ans_attrs
    alt_sh = [s for s in shapes if s != sh_a][0]
    alt_fl = [f for f in fills if f != fl_a][0]
    alt_cr = [x for x in corners if x != cr_a][0]
    alt_pp = [p for p in pips_list if p != pp_a][0]
    wrongs = [
        wrap_option_svg(draw(alt_sh, fl_a, cr_a, pp_a)),
        wrap_option_svg(draw(sh_a, alt_fl, cr_a, pp_a)),
        wrap_option_svg(draw(sh_a, fl_a, alt_cr, pp_a)),
        wrap_option_svg(draw(sh_a, fl_a, cr_a, alt_pp)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Setiap baris dan kolom matriks 3×3 berikut wajib memuat tepat satu kali setiap variasi: bentuk luar, warna isian, segitiga jingga sudut, dan jumlah titik dalam (1/2/3). Gambar (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Gunakan eliminasi Latin Square 4 atribut pada Baris 3 dan Kolom 3 untuk mengunci bentuk ({sh_a}), isian ({fl_a}), sudut segitiga, dan jumlah titik ({pp_a}). "
            f"Keempat atribut tersebut hanya terpenuhi oleh {kunci}."
        ),
    }


def matrix_hots_count_parity_shift(pkg_idx, rng):
    """11 (HOTS Matrix). Jumlah juring Col 3 = ((c1 + c2 - 1) % 4) + 1, posisi mulai rotasi +1 tiap baris, warna berdasar ganjil/genap."""
    def draw(count, start_q, is_blue):
        fill = "#2563eb" if is_blue else "#0f172a"
        parts = ['<circle cx="50" cy="50" r="28" fill="#ffffff" stroke="#0f172a" stroke-width="2"/>']
        for k in range(count):
            q = (start_q + k) % 4
            a1 = math.radians(q * 90 - 90)
            a2 = math.radians((q + 1) * 90 - 90)
            x1, y1 = 50 + 28 * math.cos(a1), 50 + 28 * math.sin(a1)
            x2, y2 = 50 + 28 * math.cos(a2), 50 + 28 * math.sin(a2)
            parts.append(f'<path d="M 50 50 L {x1:.1f} {y1:.1f} A 28 28 0 0 1 {x2:.1f} {y2:.1f} Z" fill="{fill}" stroke="#ffffff" stroke-width="1.2"/>')
        parts.append('<line x1="22" y1="50" x2="78" y2="50" stroke="#0f172a" stroke-width="1.3"/>')
        parts.append('<line x1="50" y1="22" x2="50" y2="78" stroke="#0f172a" stroke-width="1.3"/>')
        return "".join(parts)

    c1_vals = [1, 2, 3]
    c2_vals = [2, 3, 1]
    rng.shuffle(c1_vals)
    rng.shuffle(c2_vals)
    cells = []
    ans = None
    for r in range(3):
        c1, c2 = c1_vals[r], c2_vals[r]
        c3 = ((c1 + c2 - 1) % 4) + 1
        q1 = (pkg_idx + r) % 4
        q2 = (q1 + 1) % 4
        q3 = (q2 + 1) % 4
        for cnt, qq in ((c1, q1), (c2, q2), (c3, q3)):
            is_blue = (cnt % 2 == 0)
            cells.append(draw(cnt, qq, is_blue))
            if r == 2 and cnt == c3 and qq == q3:
                ans = (cnt, qq, is_blue)

    ac, aq, ab = ans
    alt_c = 1 if ac != 1 else 2
    wrongs = [
        wrap_option_svg(draw(ac, (aq + 1) % 4, ab)),
        wrap_option_svg(draw(ac, aq, not ab)),
        wrap_option_svg(draw(alt_c, aq, alt_c % 2 == 0)),
        wrap_option_svg(draw(alt_c, (aq + 2) % 4, alt_c % 2 == 0)),
    ]
    opsi, kunci = pack_svg_options(wrap_option_svg(cells[8]), wrongs, rng)
    return {
        "subtest": "TIU",
        "kategori": "Figural - Penalaran Matriks",
        "soal": "Amati pola jumlah sektor terarsir, pergeseran sudut mulai searah jarum jam antar-kolom, dan aturan warna (hitam = ganjil, biru = genap). Gambar (?) adalah ...",
        "svg": build_matrix_svg(cells[:8]),
        "opsi": opsi,
        "kunci": kunci,
        "skor": None,
        "pembahasan": (
            f"Jumlah sektor Kolom 3 mengikuti penjumlahan siklik (Kolom 1 + Kolom 2) dalam modulo 4 (nilai 1..4) menjadi {ac} sektor ({'biru genap' if ab else 'hitam ganjil'}), "
            f"dengan posisi awal bergeser +90° CW dari Kolom 2. Pilihan tepat adalah {kunci}."
        ),
    }


SERIAL_POOL = [
    serial_dual_hands,
    serial_grid_tokens,
    serial_pie_wedges,
    serial_polygon_growth,
    serial_alternating_mirror,
    serial_conveyor_symbols,
    serial_domino_pips,
    serial_nested_swap,
    serial_tetromino_sweep,
    serial_scale_cross,
    serial_hots_orbit_toggle,
    serial_hots_dual_grid_xor,
    serial_hots_nested_layers,
]

MATRIX_POOL = [
    matrix_xor_lines,
    matrix_and_intersection,
    matrix_subtraction,
    matrix_outer_inner_combine,
    matrix_grid_shift,
    matrix_row_rotation,
    matrix_visual_addition,
    matrix_latin_hatch,
    matrix_hots_xor_rotate,
    matrix_hots_latin_dual_attr,
    matrix_hots_count_parity_shift,
]

PACKAGE_FIGURAL_SCHEDULE = [
    ((10, 11, 2), (8, 9)),   # P01
    ((11, 12, 4), (9, 10)),  # P02
    ((10, 12, 7), (8, 10)),  # P03
    ((10, 11, 8), (8, 4)),   # P04
    ((11, 12, 6), (9, 0)),   # P05
    ((10, 12, 9), (10, 1)),  # P06
    ((10, 11, 3), (8, 7)),   # P07
    ((11, 12, 1), (9, 5)),   # P08
    ((10, 12, 5), (10, 2)),  # P09
    ((10, 11, 0), (8, 9)),   # P10
]


def generate_package_figural(pkg_idx, rng):
    if 1 <= pkg_idx <= len(PACKAGE_FIGURAL_SCHEDULE):
        s_idxs, m_idxs = PACKAGE_FIGURAL_SCHEDULE[pkg_idx - 1]
        items = []
        for si in s_idxs:
            items.append(SERIAL_POOL[si](pkg_idx, rng))
        for mi in m_idxs:
            items.append(MATRIX_POOL[mi](pkg_idx, rng))
        return items

    # Paket 11-100: at least 2 HOTS Serial (10..12) + 1 classic Serial (0..9), and >= 1 HOTS Matrix (8..10)
    hots_s = rng.sample([10, 11, 12], 2)
    extra_s = [rng.choice(list(range(10)))]
    s_idxs = hots_s + extra_s
    rng.shuffle(s_idxs)

    hots_m = rng.sample([8, 9, 10], 1 if pkg_idx % 2 == 1 else 2)
    m_idxs = hots_m + ([rng.choice(list(range(8)))] if len(hots_m) == 1 else [])
    rng.shuffle(m_idxs)

    items = []
    for slot, si in enumerate(s_idxs):
        items.append(SERIAL_POOL[si](pkg_idx + slot * 11, rng))
    for slot, mi in enumerate(m_idxs):
        items.append(MATRIX_POOL[mi](pkg_idx + (slot + 3) * 11, rng))
    return items
