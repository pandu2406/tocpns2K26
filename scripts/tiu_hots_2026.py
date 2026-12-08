import math
from fractions import Fraction

LETTERS = ["A", "B", "C", "D", "E"]


def fmt_int_id(n):
    return f"{int(n):,}".replace(",", ".")


def fmt_rp_id(n):
    return f"Rp{int(n):,}".replace(",", ".")


def pack_opts(correct_str, distractors, rng):
    opts = [correct_str]
    for d in distractors:
        if d != correct_str and d not in opts:
            opts.append(d)
    assert len(opts) == 5, f"Expected 5 unique options, got {opts}"
    rng.shuffle(opts)
    opsi = {LETTERS[i]: opts[i] for i in range(5)}
    kunci = LETTERS[opts.index(correct_str)]
    return opsi, kunci


# =========================================================
# 1. CLEAN LIGHT-CARD SVG RENDERERS (Legible in Dark & Light)
# =========================================================

def render_fraction_svg(a, b, c):
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 96" class="fig-prompt-svg fig-frac">'
        '<rect x="4" y="4" width="252" height="88" rx="10" fill="#ffffff" stroke="#cbd5e1" stroke-width="2"/>'
        f'<text x="130" y="38" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="700" fill="#0f172a">{a} × {b}</text>'
        '<line x1="56" y1="49" x2="204" y2="49" stroke="#0f172a" stroke-width="2.8" stroke-linecap="round"/>'
        f'<text x="130" y="76" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="22" font-weight="700" fill="#1d4ed8">{c}</text>'
        '</svg>'
    )


def render_table_3col_svg(rows):
    # rows: list of 4 tuples [(k1, k2, k3_or_x), ...]
    row_h = 38
    head_h = 40
    w = 390
    h = 16 + head_h + len(rows) * row_h
    parts = [
        f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="10" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>',
        f'<rect x="10" y="10" width="{w - 20}" height="{head_h}" rx="6" fill="#eff6ff" stroke="#cbd5e1" stroke-width="1.2"/>',
        '<text x="72" y="35" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Kolom 1</text>',
        '<text x="195" y="35" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Kolom 2</text>',
        '<text x="318" y="35" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Kolom 3</text>',
        f'<line x1="133" y1="10" x2="133" y2="{h - 10}" stroke="#cbd5e1" stroke-width="1.4"/>',
        f'<line x1="257" y1="10" x2="257" y2="{h - 10}" stroke="#cbd5e1" stroke-width="1.4"/>',
    ]
    for idx, (c1, c2, c3) in enumerate(rows):
        y0 = 10 + head_h + idx * row_h
        cy = y0 + 25
        bg = "#f8fafc" if idx % 2 == 1 else "#ffffff"
        parts.append(f'<rect x="11" y="{y0}" width="{w - 22}" height="{row_h}" fill="{bg}" opacity="0.75"/>')
        parts.append(f'<line x1="10" y1="{y0}" x2="{w - 10}" y2="{y0}" stroke="#cbd5e1" stroke-width="1.2"/>')
        parts.append(f'<text x="72" y="{cy}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="600" fill="#0f172a">{c1}</text>')
        parts.append(f'<text x="195" y="{cy}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="600" fill="#0f172a">{c2}</text>')
        if str(c3) == "x":
            parts.append(f'<rect x="266" y="{y0 + 4}" width="104" height="{row_h - 8}" rx="6" fill="#fef3c7" stroke="#f59e0b" stroke-width="1.5"/>')
            parts.append(f'<text x="318" y="{cy}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="17" font-weight="800" font-style="italic" fill="#b45309">x</text>')
        else:
            parts.append(f'<text x="318" y="{cy}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700" fill="#0f172a">{c3}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="fig-prompt-svg fig-table">{"".join(parts)}</svg>'


def render_table_suku_svg(rows):
    # rows: list of (suku_ke, nilai)
    row_h = 38
    head_h = 40
    w = 300
    h = 16 + head_h + len(rows) * row_h
    parts = [
        f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="10" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>',
        f'<rect x="10" y="10" width="{w - 20}" height="{head_h}" rx="6" fill="#dbeafe" stroke="#93c5fd" stroke-width="1.2"/>',
        '<text x="80" y="35" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Suku ke-</text>',
        '<text x="220" y="35" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Nilai</text>',
        f'<line x1="150" y1="10" x2="150" y2="{h - 10}" stroke="#93c5fd" stroke-width="1.5"/>',
    ]
    for idx, (n_idx, val) in enumerate(rows):
        y0 = 10 + head_h + idx * row_h
        cy = y0 + 25
        parts.append(f'<line x1="10" y1="{y0}" x2="{w - 10}" y2="{y0}" stroke="#cbd5e1" stroke-width="1.2"/>')
        parts.append(f'<text x="80" y="{cy}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700" fill="#1e293b">{n_idx}</text>')
        parts.append(f'<text x="220" y="{cy}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="700" fill="#0f172a">{val}</text>')
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="fig-prompt-svg fig-table">{"".join(parts)}</svg>'


def render_grid_3x3_svg(grid_3x3):
    # grid_3x3: 3 rows x 3 cols, target cell is "?"
    w = 294
    h = 294
    parts = [f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="14" fill="#f8fafc" stroke="#94a3b8" stroke-width="2"/>']
    for r in range(3):
        for c in range(3):
            val = grid_3x3[r][c]
            x0 = 16 + c * 90
            y0 = 16 + r * 90
            is_q = str(val) == "?"
            fill = "#fef3c7" if is_q else "#ffffff"
            stroke = "#f59e0b" if is_q else "#0f172a"
            text_col = "#b45309" if is_q else "#0f172a"
            fsize = "30" if is_q else "25"
            parts.append(f'<rect x="{x0}" y="{y0}" width="82" height="82" rx="12" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
            parts.append(
                f'<text x="{x0 + 41}" y="{y0 + 50}" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" '
                f'font-size="{fsize}" font-weight="800" fill="{text_col}">{val}</text>'
            )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="fig-prompt-svg fig-table">{"".join(parts)}</svg>'


def render_paket_harga_svg(unit_name, q_a, p_a, q_b, p_b):
    w = 430
    h = 148
    parts = [
        f'<rect x="4" y="4" width="{w - 8}" height="{h - 8}" rx="12" fill="#ffffff" stroke="#94a3b8" stroke-width="2"/>',
        f'<rect x="10" y="10" width="{w - 20}" height="40" rx="6" fill="#fce7f3" stroke="#f9a8d4" stroke-width="1.2"/>',
        '<text x="68" y="35" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Paket</text>',
        '<text x="270" y="35" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="14" font-weight="700" fill="#0f172a">Isi dan Harga</text>',
        '<line x1="122" y1="10" x2="122" y2="138" stroke="#e2e8f0" stroke-width="1.5"/>',
        '<line x1="10" y1="94" x2="420" y2="94" stroke="#e2e8f0" stroke-width="1.5"/>',
        '<text x="68" y="78" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="800" fill="#0f172a">A</text>',
        f'<text x="270" y="78" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="600" fill="#0f172a">{q_a} {unit_name} seharga {fmt_rp_id(p_a)}</text>',
        '<text x="68" y="122" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="16" font-weight="800" fill="#0f172a">B</text>',
        f'<text x="270" y="122" text-anchor="middle" font-family="Segoe UI, Arial, sans-serif" font-size="15" font-weight="600" fill="#0f172a">{q_b} {unit_name} seharga {fmt_rp_id(p_b)}</text>',
    ]
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" class="fig-prompt-svg fig-table">{"".join(parts)}</svg>'


# =========================================================
# 2. 30 MEMPERKUAT / MEMPERLEMAH ARGUMEN (BALANCED OPTIONS)
# =========================================================

def _arg_item(soal, opts, kunci_idx, pembahasan):
    opsi = {LETTERS[i]: opts[i] for i in range(5)}
    return {
        "subtest": "TIU",
        "kategori": "Verbal - Penalaran Analitis",
        "soal": soal,
        "svg": None,
        "opsi": opsi,
        "kunci": LETTERS[kunci_idx],
        "skor": None,
        "pembahasan": pembahasan,
        "sumber": "Soal Orisinal (HOTS Penalaran Kritis SKD 2026 mengacu JadiASN & Portal CAT BKN)",
        "sumberLinks": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "JadiASN", "url": "https://jadiasn.id"},
            {"label": "CPNSDaily", "url": "https://cpnsdaily.id"},
        ],
    }


ARGUMEN_POOL = [
    # 1. Memperkuat (Kunci B) - kelompok pembanding
    _arg_item(
        "Sejak musim tanam lalu, petani di Desa P mengikuti kelas pengelolaan keuangan yang diadakan penyuluh pertanian. Dalam setahun, jumlah petani penunggak cicilan kredit di Desa P turun dari 40 menjadi 12 orang. Kepala dinas menyimpulkan bahwa kelas keuangan itulah penyebab menurunnya tunggakan.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan kepala dinas?",
        [
            "Kelas pengelolaan keuangan untuk pedagang pasar di kecamatan sebelah juga ramai peminat tahun ini.",
            "Di Desa Q yang kondisi pertaniannya serupa tetapi tanpa kelas keuangan, penunggak kredit tetap sekitar 40 orang.",
            "Para petani mengaku senang mengikuti kelas tersebut karena penyuluh menyampaikan materi dengan bahasa yang sangat akrab.",
            "Harga jual gabah kering panen pada periode yang sama naik tajam di beberapa pasar kabupaten terdekat.",
            "Mayoritas petani di Desa P masih menanam padi dua kali setahun dan menjual hasil panen melalui pengepul.",
        ],
        1,
        "Kesimpulan kausal diperkuat jika ada kelompok pembanding (Desa Q) dengan kondisi serupa namun tanpa perlakuan (kelas keuangan) yang tidak mengalami penurunan tunggakan. Pilihan B mengeliminasi faktor eksternal musiman. Pilihan D justru memperlemah karena menawarkan penyebab alternatif (kenaikan harga gabah)."
    ),
    # 2. Memperlemah (Kunci D) - penyebab alternatif
    _arg_item(
        "Pemerintah Kota X memasang 50 kamera tilang elektronik di jalur protokol sejak Januari. Hingga Juni, angka pelanggaran menerobos lampu merah turun 42% dibanding semester sebelumnya. Dinas Perhubungan menyimpulkan bahwa kamera tilang elektronik sangat efektif mengubah kedisiplinan pengendara.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan Dinas Perhubungan?",
        [
            "Biaya perawatan kamera tilang elektronik lebih hemat dibandingkan patroli petugas harian di persimpangan jalan.",
            "Beberapa kota tetangga berencana meniru sistem kamera tilang elektronik pada anggaran tahun depan.",
            "Sebagian besar pelanggar yang terekam kamera merupakan kendaraan luar kota yang belum mengetahui lokasi kamera.",
            "Sejak Januari, seluruh persimpangan protokol dijaga langsung oleh polisi selama jam sibuk.",
            "Denda pelanggaran lalu lintas kini dapat dibayarkan secara daring melalui aplikasi perbankan daerah.",
        ],
        3,
        "Argumen mengklaim kamera tilang adalah penyebab turunnya pelanggaran. Jika sejak Januari seluruh persimpangan dijaga polisi secara langsung (D), muncul penyebab alternatif yang kuat sehingga klaim efektivitas tunggal kamera melemah."
    ),
    # 3. Memperkuat (Kunci A) - data sebelum vs sesudah konsisten
    _arg_item(
        "Kementerian Pendidikan meluncurkan program penyediaan 1.000 buku bacaan bermutu di 80 SD terpencil. Enam bulan kemudian, skor kelancaran membaca siswa kelas awal meningkat rata-rata 18 poin. Peneliti menyimpulkan bahwa akses buku bacaan bergambar mempercepat kemampuan literasi dasar.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan peneliti?",
        [
            "Di 80 SD terpencil serupa yang belum menerima paket buku, skor literasi siswa hanya naik 2 poin.",
            "Guru kelas awal melaporkan siswa sangat antusias meminjam buku cerita berilustrasi berwarna setiap jam istirahat.",
            "Penerbit buku nasional meningkatkan kapasitas cetak buku anak menjelang tahun ajaran baru mendatang.",
            "Orang tua siswa ikut hadir dalam acara peresmian pojok baca sekolah pada awal semester kemarin.",
            "Beberapa sekolah di wilayah perkotaan juga membeli koleksi buku digital untuk laboratorium komputer sekolah.",
        ],
        0,
        "Perbandingan dengan kelompok kontrol (80 SD terpencil serupa tanpa paket buku yang hanya naik 2 poin) secara langsung membuktikan dampak nyata intervensi buku terhadap kenaikan 18 poin."
    ),
    # 4. Memperlemah (Kunci C) - seleksi bias / bukan efek perlakuan
    _arg_item(
        "Sebuah aplikasi belajar daring mengklaim bahwa modul latihan intensifnya menjamin kelulusan SKD, karena 78% peserta paket premium tahun lalu berhasil lolos seleksi administrasi dan SKD, jauh di atas rata-rata pendaftar nasional yang hanya 12%.\nPernyataan manakah yang paling MEMPERLEMAH klaim aplikasi tersebut?",
        [
            "Aplikasi tersebut menyediakan ratusan soal TIU Figural beserta pembahasan video berdurasi pendek setiap malam.",
            "Biaya langganan paket premium aplikasi tersebut masih lebih terjangkau daripada bimbingan belajar tatap muka.",
            "Mayoritas pendaftar premium adalah lulusan kampus unggulan berskor awal tinggi.",
            "Antarmuka aplikasi belajar daring telah disesuaikan menyerupai tampilan resmi sistem CAT BKN terbaru.",
            "Setiap pekan penyelenggara mengadakan tryout serentak yang diikuti puluhan ribu pengguna dari berbagai provinsi.",
        ],
        2,
        "Tingginya tingkat kelulusan (78%) dapat disebabkan oleh bias seleksi (peserta awal sudah unggul), bukan semata-mata keampuhan modul aplikasinya. Pilihan C mematahkan klaim kausal tersebut."
    ),
    # 5. Memperkuat (Kunci E) - eliminasi penyebab lain
    _arg_item(
        "Setelah Puskesmas Maju memperpanjang jam layanan poli umum hingga pukul 20.00 WIB, angka kunjungan pasien berobat dengan BPJS meningkat 35%. Kepala Puskesmas menyimpulkan bahwa jam layanan malam membantu pekerja yang tidak sempat berobat pagi hari.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan Kepala Puskesmas?",
        [
            "Kantor kecamatan setempat baru saja meresmikan taman ramah anak di samping gedung Puskesmas Maju.",
            "Jumlah dokter jaga dan perawat kontrak di Puskesmas Maju ditambah dua orang pada bulan ini.",
            "Puskesmas menyediakan sistem antrean daring agar warga dapat memantau estimasi panggilan dari rumah masing-masing.",
            "Tarif parkir di sekitar area fasilitas kesehatan tidak mengalami kenaikan sejak tiga tahun terakhir.",
            "Mayoritas kenaikan kunjungan terjadi pada pukul 17.00–20.00 WIB dan berasal dari pekerja formal wilayah sekitar.",
        ],
        4,
        "Fakta bahwa lonjakan kunjungan benar-benar terkonsentrasi pada pukul 17.00–20.00 WIB oleh kelompok pekerja formal mendukung langsung mekanisme kesimpulan Kepala Puskesmas."
    ),
    # 6. Memperlemah (Kunci B) - angka absolut vs persentase / pertumbuhan penduduk
    _arg_item(
        "Manajer operasional PT Nusantara mencatat bahwa jumlah keluhan pelanggan terhadap layanan kurir meningkat dari 200 laporan pada 2024 menjadi 320 laporan pada 2025. Ia menyimpulkan bahwa kualitas kinerja kurir mengalami penurunan drastis.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan manajer tersebut?",
        [
            "Sebagian besar keluhan yang masuk berkaitan dengan keterlambatan pembaruan status pelacakan paket di aplikasi.",
            "Total volume pengiriman paket 2025 melonjak empat kali lipat dibanding tahun 2024.",
            "Perusahaan baru saja mengganti seragam resmi kurir dan memperbarui warna armada mobil pengantar.",
            "Tim layanan pelanggan kini membalas pesan pengaduan melalui kanal media sosial maksimal dalam sepuluh menit.",
            "Beberapa wilayah tujuan mengalami cuaca ekstrem sehingga jadwal penerbangan kargo sempat tertunda sementara.",
        ],
        1,
        "Jika volume pengiriman naik 400% sementara keluhan hanya naik 60% (200 ke 320), rasio keluhan per pengiriman justru turun drastis. Kesimpulan penurunan kualitas kurir melemah kuat."
    ),
    # 7. Memperkuat (Kunci C)
    _arg_item(
        "Sejak Pemerintah Daerah mewajibkan transaksi parkir menggunakan QRIS di kawasan wisata Pantai Indah, pendapatan asli daerah (PAD) dari sektor parkir meningkat 60% dalam empat bulan. Kepala Bapenda menyimpulkan sistem nontunai menekan kebocoran setoran.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan Kepala Bapenda?",
        [
            "Promosi pariwisata Pantai Indah di media sosial resmi pemda menghasilkan jutaan tayangan selama liburan sekolah.",
            "Harga tiket masuk kawasan pantai bagi wisatawan domestik tetap sama seperti tahun anggaran sebelumnya.",
            "Jumlah rata-rata kendaraan yang masuk ke area pantai tercatat hampir sama dengan periode empat bulan sebelumnya.",
            "Pedagang suvenir di sekitar pantai mulai menerima pembayaran digital dari bank pembangunan daerah.",
            "Petugas parkir mendapatkan pelatihan penggunaan mesin cetak struk nirkabel sebelum sistem baru diluncurkan.",
        ],
        2,
        "Jika jumlah kendaraan tidak berubah signifikan namun setoran PAD melonjak 60%, penjelasan yang paling masuk akal memang berkurangnya kebocoran setoran tunai berkat QRIS."
    ),
    # 8. Memperlemah (Kunci A)
    _arg_item(
        "Hasil survei menyebutkan 82% karyawan yang rutin minum kopi hitam setiap pagi menyelesaikan tugas harian lebih cepat daripada rekan mereka. Sebuah artikel menyimpulkan bahwa konsumsi kafein langsung meningkatkan produktivitas kerja kantor.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan artikel tersebut?",
        [
            "Karyawan peminum kopi pagi rata-rata datang satu jam lebih awal untuk berdiskusi dan menyusun prioritas kerja.",
            "Jenis biji kopi yang paling banyak dikonsumsi di kantin kantor adalah arabika sangrai medium tanpa tambahan gula.",
            "Sebagian karyawan yang tidak minum kopi memilih mengonsumsi teh hijau hangat saat jam istirahat siang.",
            "Kantor menyediakan mesin kopi otomatis gratis di setiap lantai sejak perusahaan menempati gedung baru.",
            "Survei dilakukan terhadap tiga ratus pegawai tetap dari divisi pemasaran, keuangan, dan teknologi informasi.",
        ],
        0,
        "Produktivitas tinggi bisa disebabkan oleh kebiasaan datang lebih awal dan perencanaan prioritas kerja (variabel perancu), bukan akibat kafein itu sendiri."
    ),
    # 9. Memperkuat (Kunci D)
    _arg_item(
        "Setelah pabrik semen di Kecamatan Hilir mengganti bahan bakar batu bara dengan biomassa sekam padi pada kuartal I, indeks kualitas udara desa sekitar membaik signifikan. Dinas Lingkungan Hidup menyimpulkan peralihan biomassa berhasil menekan polusi.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan tersebut?",
        [
            "Petani di kecamatan tetangga menjual sisa sekam padi hasil panen langsung kepada pengepul pakan ternak.",
            "Pabrik semen mempekerjakan sebagian warga lokal sebagai tenaga perawatan taman penghijauan kawasan industri.",
            "Harga jual batu bara kalori menengah di pasar ekspor mengalami fluktuasi sepanjang kuartal pertama.",
            "Intensitas produksi semen serta truk angkut di Hilir tidak berkurang saat kuartal itu.",
            "Pemerintah provinsi berencana menambah dua stasiun pemantau kualitas udara di wilayah kabupaten lain.",
        ],
        3,
        "Karena intensitas produksi pabrik dan lalu lintas truk tidak menurun, membaiknya udara bukan akibat penurunan operasi, melainkan kuat berasal dari pergantian bahan bakar ke biomassa."
    ),
    # 10. Memperlemah (Kunci E)
    _arg_item(
        "Koperasi Tani Sejahtera mencatat bahwa peternak yang menggunakan pakan fermentasi produksi koperasi memperoleh bobot sapi 15% lebih tinggi dalam tiga bulan. Pengurus koperasi menyimpulkan pakan fermentasi itu unggul mutlak dibanding pakan biasa.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan pengurus koperasi?",
        [
            "Proses pembuatan pakan fermentasi menggunakan campuran dedak halus, molase tebu, dan probiotik lokal terstandar.",
            "Harga jual pakan fermentasi sedikit lebih mahal dibandingkan rumput gajah segar yang dipotong sendiri oleh peternak.",
            "Seluruh anggota koperasi diwajibkan menghadiri rapat evaluasi bulanan mengenai kebersihan kandang komunal.",
            "Peternak di desa tetangga mulai memesan sampel pakan fermentasi untuk uji coba pada ternak kambing perah.",
            "Hanya peternak yang mampu membeli bibit sapi unggulan yang membeli pakan fermentasi koperasi tersebut.",
        ],
        4,
        "Keunggulan bobot sapi 15% bisa berasal dari kualitas genetik bibit unggul, bukan efek pakan fermentasi. Ini melemahkan klaim keunggulan mutlak pakan."
    ),
    # 11. Memperkuat (Kunci B)
    _arg_item(
        "Sebuah aplikasi pengingat minum obat diterapkan pada 120 pasien hipertensi di RS Harapan. Setelah dua bulan, tingkat kepatuhan minum obat naik menjadi 90% dari sebelumnya 55%. Tim medis menyimpulkan fitur pengingat sangat efektif.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan tim medis?",
        [
            "Pasien lansia dibantu oleh cucu atau anggota keluarga saat pertama kali memasang aplikasi di ponsel pintar.",
            "Klinik lain yang cuma memakai brosur cetak mencatat kepatuhan pasien tetap sekitar 56%.",
            "Rumah sakit juga memperbarui desain ruang tunggu poli penyakit dalam agar lebih nyaman dan sejuk.",
            "Notifikasi aplikasi menggunakan suara alarm lembut disertai pesan singkat motivasi kesehatan setiap pagi pukul tujuh.",
            "Dokter spesialis jantung menyarankan pasien mengurangi konsumsi garam harian serta rutin berjalan kaki.",
        ],
        1,
        "Kelompok pembanding (brosur cetak) yang tetap 56% menegaskan bahwa lonjakan ke 90% pada kelompok aplikasi benar-benar dipicu oleh fitur pengingat aplikasi."
    ),
    # 12. Memperlemah (Kunci A)
    _arg_item(
        "Sejak taman kota ditutup untuk kendaraan bermotor setiap Minggu pagi guna kegiatan Car Free Day, omzet pedagang kuliner di sekitar taman turun 25%. Asosiasi pedagang menyimpulkan penutupan jalan merugikan ekonomi UMKM sekitar.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan asosiasi pedagang?",
        [
            "Pada periode yang sama, sebuah pusat perbelanjaan kuliner baru dengan promo diskon besar dibuka tepat di seberang taman.",
            "Jumlah warga yang berolahraga jalan santai dan senam pagi di taman kota terlihat lebih ramai dibanding hari kerja.",
            "Pemerintah kota menyediakan kantong parkir terpadu berjarak dua ratus meter dari pintu masuk utama taman kota.",
            "Sebagian pedagang minuman dingin melaporkan stok dagangan mereka tetap habis sebelum pukul sepuluh pagi.",
            "Petugas kebersihan disiagakan di empat sudut taman untuk menjaga kawasan bebas dari sampah plastik.",
        ],
        0,
        "Adanya pesaing langsung (pusat kuliner baru dengan diskon besar) memberi penyebab alternatif atas turunnya omzet 25%, melemahkan tuduhan terhadap Car Free Day."
    ),
    # 13. Memperkuat (Kunci D)
    _arg_item(
        "Kampus Z mengganti sistem presensi tanda tangan kertas menjadi pemindaian wajah berbasis lokasi GPS. Tingkat keterlambatan dosen dan staf administrasi turun 50% pada semester berjalan. Pimpinan kampus menyimpulkan sistem biometrik meningkatkan disiplin.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan pimpinan kampus?",
        [
            "Perangkat pemindai wajah terintegrasi langsung dengan server cloud yang dikelola unit teknologi informasi kampus.",
            "Beberapa fakultas menambahkan ruang laktasi serta fasilitas pojok kopi di gedung layanan terpadu mahasiswa.",
            "Kebijakan jadwal perkuliahan pagi tetap dimulai pukul 07.30 WIB seperti tahun-tahun akademik sebelumnya.",
            "Tidak ada perubahan tunjangan, sanksi telat, atau jam kerja selama semester itu.",
            "Mahasiswa memberikan penilaian positif terhadap kecepatan proses pengurusan surat keterangan aktif kuliah.",
        ],
        3,
        "Dengan memastikan tidak ada perubahan insentif tunjangan atau sanksi lain selama semester berjalan, penyebab alternatif disingkirkan sehingga klaim efektivitas presensi biometrik menguat."
    ),
    # 14. Memperlemah (Kunci C)
    _arg_item(
        "Data kepolisian menunjukkan bahwa pengemudi yang menyalakan musik bertempo cepat di dalam mobil mengalami 30% lebih banyak insiden rem mendadak. Penulis menyimpulkan bahwa musik bertempo cepat membuat pengemudi menjadi agresif dan tidak aman.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan penulis tersebut?",
        [
            "Sebagian besar sistem audio mobil keluaran terbaru sudah dilengkapi pengatur volume otomatis saat kecepatan meningkat.",
            "Lagu pop dan elektronik merupakan genre yang paling sering diputar di platform streaming selama perjalanan darat.",
            "Pengemudi yang memang bertemperamen tergesa-gesa sejak awal cenderung lebih memilih mendengarkan musik bertempo cepat.",
            "Penggunaan sabuk pengaman di jalan tol antarprovinsi terus meningkat berkat kampanye keselamatan berkendara.",
            "Waktu tempuh kendaraan di jalur arteri perkotaan sangat dipengaruhi oleh kepadatan lalu lintas jam pulang kerja.",
        ],
        2,
        "Pilihan C menunjukkan arah kausalitas terbalik atau faktor ketiga (sifat bawaan pengemudi yang tergesa-gesa menyebabkan keduanya), sehingga menyalahkan musik melemah."
    ),
    # 15. Memperkuat (Kunci E)
    _arg_item(
        "Kelurahan Sukamaju memindahkan bak sampah dari pinggir jalan utama ke tempat pengumpulan terpadu dengan sistem jemput terpilah. Dalam enam bulan, laporan penyumbatan got akibat sampah plastik berkurang 70%. Lurah menyimpulkan sistem jemput terpilah sangat efektif.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan Lurah?",
        [
            "Warga menerima dua kantong pilah berwarna hijau dan kuning secara gratis pada minggu pertama sosialisasi.",
            "Karang taruna setempat membuat kerajinan tas daur ulang dari kemasan bungkus kopi instan warga.",
            "Truk pengangkut sampah milik dinas kebersihan kini beroperasi menggunakan rute baru melalui jalan lingkar.",
            "Biaya iuran kebersihan bulanan warga disesuaikan berdasarkan kesepakatan musyawarah seluruh ketua RW.",
            "Curah hujan selama enam bulan tersebut justru lebih tinggi dibanding periode sama tahun sebelumnya.",
        ],
        4,
        "Meski curah hujan (faktor pemicu genangan/sampah terbawa ke got) justru lebih tinggi, penyumbatan got tetap turun 70%. Ini sangat menguatkan efektivitas sistem pengelolaan sampah baru."
    ),
    # 16. Memperlemah (Kunci B)
    _arg_item(
        "Sekolah Menengah Atas Bintang mewajibkan siswa mengikuti les tambahan sore selama dua jam setiap hari. Nilai rata-rata UTBK lulusan tahun ini meningkat dari 540 menjadi 585. Kepala sekolah menyimpulkan program les sore terbukti ampuh mendongkrak skor.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan kepala sekolah?",
        [
            "Ruang kelas yang digunakan untuk les tambahan dilengkapi pendingin ruangan dan proyektor interaktif terbaru.",
            "Pada tahun yang sama, sistem penilaian UTBK secara nasional mengalami penyesuaian standar skor rata-rata naik 50 poin.",
            "Para guru pengajar les sore menerima honorarium tambahan dari alokasi dana komite sekolah setiap bulan.",
            "Siswa kelas XII juga diminta mengumpulkan portofolio karya tulis ilmiah sebagai syarat kelulusan sekolah.",
            "Jadwal ekstrakurikuler olahraga siswa dipindahkan seluruhnya ke hari Sabtu agar tidak bentrok dengan les sore.",
        ],
        1,
        "Jika standar skor nasional memang bergeser naik 50 poin, kenaikan 45 poin di sekolah tersebut tidak membuktikan efektivitas les sore (bahkan masih di bawah lonjakan rata-rata nasional)."
    ),
    # 17. Memperkuat (Kunci A)
    _arg_item(
        "Setelah UMKM Keripik Jaya beralih ke kemasan kedap udara berlabel izin PIRT dan informasi nilai gizi, penjualan melalui toko modern meningkat tiga kali lipat. Pemilik usaha menyimpulkan peningkatan kepercayaan toko modern berasal dari perbaikan standar kemasan.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan pemilik usaha?",
        [
            "Resep bumbu, harga jual per bungkus, serta anggaran promosi tetap sama persis dengan kondisi sebelum ganti kemasan.",
            "Pabrik percetakan kemasan menerima minimal pemesanan dua ribu lembar plastik aluminium foil per varian rasa.",
            "Varian rasa balado pedas masih menjadi produk terlaris dibandingkan varian rasa original maupun keju manis.",
            "Karyawan bagian pengemasan menggunakan mesin penyegel panas semi-otomatis untuk mempercepat produksi harian.",
            "Pemilik usaha mengikuti pameran produk unggulan daerah yang diselenggarakan dinas koperasi bulan lalu.",
        ],
        0,
        "Dengan menjaga resep, harga jual, dan promosi tetap konstan, variabel pembeda tinggal perubahan kemasan, sehingga memperkuat hubungan kausal tersebut."
    ),
    # 18. Memperlemah (Kunci D)
    _arg_item(
        "Kabupaten Meranti mencatat kasus demam berdarah (DBD) turun 65% setelah dilakukan pengasapan (fogging) masif di tiga kecamatan utama. Pejabat kesehatan setempat menyimpulkan fogging masif adalah cara utama memutus penularan DBD.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan pejabat kesehatan?",
        [
            "Cairan insektisida yang digunakan dalam kegiatan pengasapan telah mengantongi izin edar resmi Kementerian Kesehatan.",
            "Petugas pengasapan bekerja mulai pukul enam pagi sesuai jadwal kunjungan dari tiap ketua RT.",
            "Kegiatan pengasapan dipublikasikan melalui papan pengumuman balai desa sehari sebelum pelaksanaan berlangsung.",
            "Dua minggu sebelum fogging, warga serentak melakukan gerakan menguras bak dan menutup tempat penampungan air.",
            "Puskesmas menyiagakan stok obat penurun panas serta cairan infus di unit gawat darurat sepanjang musim hujan.",
        ],
        3,
        "Penurunan DBD 65% sangat mungkin dipicu oleh gerakan pemberantasan sarang nyamuk (3M Plus) dua minggu sebelumnya yang membasmi jentik nyamuk, bukan semata-mata fogging."
    ),
    # 19. Memperkuat (Kunci C)
    _arg_item(
        "Bank Daerah mengalihkan pengajuan kredit usaha rakyat (KUR) dari formulir kertas menjadi sistem verifikasi digital terintegrasi Dukcapil. Waktu pencairan rata-rata menyusut dari 14 hari kerja menjadi 3 hari kerja. Direktur operasional menyimpulkan integrasi digital mempercepat proses layanan.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan direktur operasional?",
        [
            "Nasabah kini dapat memantau status persetujuan kredit langsung melalui pesan WhatsApp otomatis dari bank.",
            "Suku bunga subsidi program kredit usaha rakyat ditetapkan oleh pemerintah pusat sebesar enam persen per tahun.",
            "Jumlah analis kredit dan volume berkas permohonan harian tidak mengalami penurunan selama masa transisi sistem.",
            "Kantor cabang pembantu menambah kursi tunggu ergonomis bagi nasabah prioritas serta penyandang disabilitas.",
            "Formulir kertas lama masih disimpan sementara sebagai cadangan apabila terjadi gangguan jaringan listrik gedung.",
        ],
        2,
        "Karena beban permohonan tidak turun dan jumlah analis tidak bertambah (bahkan tetap konstan), percepatan dari 14 hari ke 3 hari kuat disebabkan oleh integrasi verifikasi digital."
    ),
    # 20. Memperlemah (Kunci E)
    _arg_item(
        "Survei internal menunjukkan pegawai yang bekerja di ruang kantor berkonsep terbuka (open-plan) mengirim pesan email 40% lebih sedikit ke rekan satu divisi. Konsultan tata ruang menyimpulkan konsep terbuka memicu komunikasi tatap muka lebih efektif.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan konsultan tersebut?",
        [
            "Meja kerja berkonsep terbuka dilengkapi sekat rendah berbahan peredam suara agar ruangan tetap terlihat lapang.",
            "Biaya pemasangan instalasi pendingin udara sentral menjadi lebih efisien pada ruangan tanpa banyak sekat permanen.",
            "Sebagian pegawai menggunakan headphone peredam bising saat menyusun laporan analisis keuangan akhir bulan.",
            "Setiap lantai disediakan dua ruang rapat kedap suara berkapasitas enam orang untuk diskusi proyek rahasia.",
            "Perusahaan baru saja mewajibkan seluruh koordinasi internal pindah dari email ke grup aplikasi chat instan.",
        ],
        4,
        "Berkurangnya email sebesar 40% disebabkan oleh aturan baru berpindah ke aplikasi chat instan, bukan karena pegawai lebih banyak berkomunikasi tatap muka di ruang terbuka."
    ),
    # 21. Memperkuat (Kunci B)
    _arg_item(
        "Petani cabai di dataran tinggi yang memakai sistem irigasi tetes otomatis melaporkan hasil panen meningkat 35% dan penggunaan air berkurang separuh dibanding musim sebelumnya. Penyuluh menyimpulkan irigasi tetes meningkatkan efisiensi budidaya.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan penyuluh?",
        [
            "Pipa plastik irigasi tetes berwarna hitam dipasang memanjang mengikuti bedengan mulsa tanaman cabai.",
            "Kebun sebelahnya yang ditanami varietas cabai sama tanpa irigasi tetes tetap menghasilkan panen seperti musim lalu.",
            "Harga pupuk organik cair mengalami kenaikan ringan di kios sarana produksi pertanian tingkat kecamatan.",
            "Kelompok tani berencana mendaftarkan produk cabai merah keriting mereka ke pasar lelang komoditas daerah.",
            "Pemasangan alat pengatur waktu penyiraman membutuhkan pelatihan singkat selama setengah hari bagi ketua kelompok.",
        ],
        1,
        "Lahan pembanding dengan varietas sama tanpa irigasi tetes yang hasilnya stagnan memastikan bahwa peningkatan panen 35% memang berasal dari teknologi irigasi tetes."
    ),
    # 22. Memperlemah (Kunci A)
    _arg_item(
        "Selama enam bulan setelah larangan penggunaan kantong plastik sekali pakai di minimarket diberlakukan, jumlah sampah plastik di TPA kota turun 18%. Aktivis lingkungan menyimpulkan kebijakan minimarket tersebut berhasil menekan sampah kota secara signifikan.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan aktivis lingkungan?",
        [
            "Sejak enam bulan lalu pula, pengepul swasta mendirikan bank sampah besar yang menyerap plastik dari seluruh warga.",
            "Minimarket menjual tas belanja kain lipat di meja kasir dengan harga terjangkau bagi pembeli yang lupa membawa tas.",
            "Sebagian pelanggan memilih memakai kardus bekas kemasan minuman untuk membawa barang belanjaan dalam jumlah banyak.",
            "Pemerintah kota memasang spanduk edukasi pengurangan sampah plastik di seluruh persimpangan jalan raya utama.",
            "Produsen air minum dalam kemasan mulai memperkenalkan botol plastik yang lebih tipis guna menekan bahan baku.",
        ],
        0,
        "Kehadiran bank sampah besar yang aktif menyerap plastik warga menjadi faktor alternatif kuat penyebab berkurangnya sampah plastik di TPA kota sebesar 18%."
    ),
    # 23. Memperkuat (Kunci D)
    _arg_item(
        "Setelah instansi daerah menerapkan layanan satu pintu (Mall Pelayanan Publik), waktu pengurusan izin usaha rata-rata turun dari 10 hari menjadi 2 hari. Kepala dinas menyimpulkan penyatuan loket memotong birokrasi berbelit.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan kepala dinas?",
        [
            "Gedung Mall Pelayanan Publik berlokasi strategis di pusat kota dekat halte angkutan umum perkotaan.",
            "Pengunjung mendapatkan akses internet nirkabel gratis serta ruang bermain anak selama menunggu panggilan loket.",
            "Petugas informasi di pintu masuk mengenakan pakaian adat daerah setiap hari Kamis sesuai surat edaran.",
            "Persyaratan hukum maupun jumlah pemohon izin per bulan tetap sama seperti sebelumnya.",
            "Beberapa perbankan membuka konter pembayaran pajak daerah di area lobi lantai dasar gedung layanan.",
        ],
        3,
        "Dengan tetapnya persyaratan dokumen serta jumlah pemohon izin usaha, pemangkasan waktu dari 10 hari ke 2 hari kuat didukung oleh integrasi alur birokrasi satu pintu."
    ),
    # 24. Memperlemah (Kunci C)
    _arg_item(
        "Penelitian gizi mencatat balita yang rutin makan ikan laut tiga kali seminggu memiliki skor perkembangan motorik lebih baik daripada balita yang jarang makan ikan. Penulis menyimpulkan nutrisi ikan laut semata-mata mendorong perkembangan motorik.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan penulis?",
        [
            "Ikan kembung dan tongkol lokal mengandung asam lemak omega-3 yang setara dengan ikan salmon impor.",
            "Kader posyandu rutin mengadakan demo masak olahan otak-otak dan bakso ikan bagi para ibu setiap bulan.",
            "Keluarga yang rutin membeli ikan laut juga lebih mampu menyediakan susu, buah, serta stimulasi mainan edukatif.",
            "Penyimpanan ikan segar di pasar tradisional kini memanfaatkan kotak pendingin untuk menjaga kesegaran produk.",
            "Sebagian besar responden penelitian bertempat tinggal di wilayah pesisir yang dekat dengan tempat pelelangan ikan.",
        ],
        2,
        "Variabel status sosial ekonomi (asupan susu, buah, dan mainan edukatif) menjadi faktor perancu kuat bahwa perkembangan motorik tidak semata-mata disebabkan oleh konsumsi ikan laut."
    ),
    # 25. Memperkuat (Kunci E)
    _arg_item(
        "Perusahaan logistik memasang sensor penghemat bahan bakar dan pelatihan eco-driving pada 40 truk ekspedisi. Konsumsi solar turun rata-rata 14% per kilometer dibanding tahun lalu. Manajer armada menyimpulkan inovasi itu berhasil menekan pemborosan bahan bakar.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan manajer armada?",
        [
            "Seluruh pengemudi truk ekspedisi mendapatkan seragam rompi keselamatan kerja berbahan reflektif baru.",
            "Bengkel mitra perusahaan melakukan pengecekan tekanan angin ban secara berkala di setiap pos singgah.",
            "Perusahaan meluncurkan fitur notifikasi estimasi waktu tiba barang secara langsung ke ponsel penerima paket.",
            "Rute pengiriman antarkota sebagian besar melewati ruas jalan tol lintas provinsi yang baru diresmikan.",
            "Truk lain di divisi sama tanpa sensor dan pelatihan tidak mengalami penurunan solar.",
        ],
        4,
        "Adanya kelompok pembanding dalam divisi yang sama (truk tanpa sensor/pelatihan yang konsumsi solarnya stagnan) mengukuhkan efektivitas intervensi pada 40 truk tersebut."
    ),
    # 26. Memperlemah (Kunci B)
    _arg_item(
        "Setelah jam malam diberlakukan bagi pelajar di Kota Harapan mulai pukul 22.00 WIB, laporan tawuran remaja pada akhir pekan turun 45%. Wali kota menyimpulkan aturan jam malam sukses menciptakan ketertiban remaja.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan wali kota?",
        [
            "Petugas Satpol PP melakukan patroli gabungan menyusuri area taman dan warung kopi tepi jalan secara rutin.",
            "Sejak enam bulan sebelum aturan jam malam terbit, tren tawuran sudah terus menurun tajam berkat program ekstrakurikuler.",
            "Orang tua siswa diminta menandatangani surat pernyataan pengawasan anak di rumah masing-masing oleh pihak sekolah.",
            "Penerangan jalan umum di beberapa titik rawan telah diganti dengan lampu LED berdaya pancar lebih terang.",
            "Sekolah kejuruan meniadakan kegiatan nongkrong di area lapangan olahraga pada malam hari menjelang ujian akhir.",
        ],
        1,
        "Jika tren penurunan tawuran sudah terjadi secara tajam selama 6 bulan sebelum aturan jam malam ada, kesimpulan bahwa jam malam penyebabnya menjadi sangat lemah."
    ),
    # 27. Memperkuat (Kunci A)
    _arg_item(
        "Kantor Pelayanan Pajak memasang panduan interaktif pengisian SPT Tahunan dengan video pendek di portal daring. Jumlah wajib pajak yang salah mengisi kolom penghasilan turun 62%. Kepala kantor menyimpulkan video panduan berhasil meningkatkan akurasi pelaporan.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan kepala kantor?",
        [
            "Wajib pajak yang menonton video panduan mencatat salah jauh lebih sedikit dari lainnya.",
            "Server portal pelaporan daring diperbesar kapasitasnya guna mengantisipasi lonjakan akses di akhir bulan Maret.",
            "Formulir laporan pajak elektronik kini menampilkan desain latar belakang bernuansa biru cerah yang lebih modern.",
            "Kantor membuka layanan konsultasi tatap muka tambahan pada hari Sabtu di pusat perbelanjaan terbesar kota.",
            "Wajib pajak dapat mengunduh bukti penerimaan elektronik secara langsung segera setelah menekan tombol kirim.",
        ],
        0,
        "Korelasi langsung di dalam populasi (pengakses video salah jauh lebih sedikit daripada non-pengakses) menguatkan klaim dampak video panduan."
    ),
    # 28. Memperlemah (Kunci D)
    _arg_item(
        "Sebuah studi menunjukkan warga kota yang tinggal di dekat rute kereta ringan (LRT) memiliki indeks massa tubuh lebih ideal dibanding warga yang tinggal di pinggiran. Peneliti menyimpulkan keberadaan LRT mendorong warga aktif berjalan kaki.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan peneliti?",
        [
            "Jadwal keberangkatan kereta ringan setiap sepuluh menit sekali memudahkan penumpang berangkat kerja tepat waktu.",
            "Trotoar pejalan kaki menuju stasiun LRT dilengkapi jalur pemandu khusus bagi penyandang disabilitas netra.",
            "Tarif langganan bulanan penumpang LRT lebih ekonomis daripada biaya parkir harian kendaraan pribadi di gedung kantor.",
            "Kawasan sekitar stasiun LRT dipenuhi pusat kebugaran, taman lari, dan pangan sehat.",
            "Stasiun LRT terhubung langsung dengan koridor bus kota sehingga memudahkan perpindahan antarmoda bagi penumpang.",
        ],
        3,
        "Lingkungan sekitar stasiun LRT yang kaya pusat kebugaran dan taman lari menawarkan faktor alternatif pembentuk indeks massa tubuh ideal selain sekadar berjalan kaki ke stasiun."
    ),
    # 29. Memperkuat (Kunci C)
    _arg_item(
        "Desa Wisata Melati menerapkan sistem reservasi daring kuota harian bagi pengunjung demi menjaga kebersihan dan kelestarian mata air. Pendapatan warga dari sektor penginapan justru naik 28% meski jumlah pengunjung dibatasi. Kepala desa menyimpulkan pembatasan kuota meningkatkan kualitas wisata.\nPernyataan manakah yang paling MEMPERKUAT kesimpulan kepala desa?",
        [
            "Sistem reservasi daring menerima pembayaran melalui transfer antarbank nasional serta gerai ritel terdekat.",
            "Pemandu wisata lokal mengikuti ujian sertifikasi kompetensi bahasa Inggris dasar yang diadakan dinas pariwisata.",
            "Wisatawan menilai suasana desa lebih tenang sehingga memperpanjang lama menginap rata-rata dari satu menjadi tiga malam.",
            "Warga menanam seribu bibit pohon bambu dan beringin di sepanjang daerah aliran sungai bagian hulu desa.",
            "Pengelola desa wisata menerbitkan peta jalur pendakian bukit beserta daftar titik istirahat resmi bagi pengunjung.",
        ],
        2,
        "Meningkatnya lama menginap wisatawan (dari 1 ke 3 malam) karena suasana lebih tenang menjelaskan langsung bagaimana pembatasan kuota justru menaikkan pendapatan penginapan 28%."
    ),
    # 30. Memperlemah (Kunci E)
    _arg_item(
        "Pengelola perpustakaan daerah menambah koleksi 500 novel fiksi populer dan menyediakan sudut kafe baca. Total kunjungan harian meningkat dua kali lipat dalam tiga bulan. Pengelola menyimpulkan minat baca buku sastra masyarakat sedang meningkat pesat.\nPernyataan manakah yang paling MEMPERLEMAH kesimpulan pengelola perpustakaan?",
        [
            "Sebagian besar novel baru yang dipajang di rak utama merupakan karya penulis lokal yang masuk daftar terlaris.",
            "Jam buka perpustakaan daerah diperpanjang hingga pukul 19.00 WIB termasuk pada hari Minggu dan libur nasional.",
            "Katalog daring perpustakaan memudahkan pemustaka memeriksa ketersediaan buku sebelum datang langsung ke lokasi.",
            "Pengelola memasang sistem peminjaman mandiri berbasis RFID untuk mempercepat proses administrasi pengembalian buku.",
            "Data peminjaman buku fiksi hampir tidak berubah, dan mayoritas pengunjung hanya memakai Wi-Fi cepat di sudut kafe.",
        ],
        4,
        "Jika peminjaman buku tidak bertambah dan pengunjung hanya memanfaatkan Wi-Fi di sudut kafe, klaim meningkatnya minat baca buku melemah telak."
    ),
]


# =========================================================
# 3. 7 GENERATORS SOAL HOTS BARU (TIU 2026)
# =========================================================

def gen_estimasi_pecahan(rng, seen_stems):
    """Tipe Gambar 2 & 5: Estimasi terdekat dari (A x B) / C."""
    for _ in range(400):
        step = rng.choice([10, 20, 50, 100])
        target_pos = rng.randint(0, 4)
        base_mult = rng.randint(4, 18) if step == 100 else rng.randint(6, 25)
        ans_val = base_mult * step
        start_val = ans_val - target_pos * step
        if start_val <= step:
            continue

        # Pick C in 13..89, and (A, B) so exact = (A*B)/C is near ans_val, not exact whole mult of step
        c = rng.choice([17, 19, 21, 23, 27, 29, 31, 37, 41, 43, 47, 51, 59, 61, 67, 71, 79, 81, 83, 89])
        target_prod = ans_val * c
        b_approx = max(18, min(95, int(math.sqrt(target_prod / rng.uniform(4.5, 11.0)))))
        b = b_approx + rng.choice([-3, -2, -1, 1, 2, 3])
        if b < 15 or math.gcd(b, c) == c:
            continue
        a = int(round(target_prod / b))
        a += rng.choice([-4, -3, -2, -1, 1, 2, 3, 4])
        if a <= b or a < 100 or a > 999:
            continue

        exact = Fraction(a * b, c)
        err = abs(float(exact) - ans_val)
        if err > 0.30 * step or exact == ans_val:
            continue

        key_sig = f"ESTIMASI|{a}|{b}|{c}"
        if key_sig in seen_stems:
            continue
        seen_stems.add(key_sig)

        opts_vals = [start_val + i * step for i in range(5)]
        opts_str = [fmt_int_id(v) for v in opts_vals]
        ans_str = fmt_int_id(ans_val)
        opsi = {LETTERS[i]: opts_str[i] for i in range(5)}
        kunci = LETTERS[opts_vals.index(ans_val)]

        # Approximated clean numbers for explanation
        b_round = round(b / 5) * 5 or b
        c_round = round(c / 5) * 5 or c
        approx_f = float(exact)

        soal = rng.choice([
            "Estimasi terdekat dari perhitungan pecahan berikut adalah ...",
            "Hasil yang paling mendekati dari operasi hitung berikut adalah ...",
        ])
        return {
            "subtest": "TIU",
            "kategori": "Numerik - Berhitung",
            "soal": soal,
            "svg": render_fraction_svg(a, b, c),
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Gunakan metode pembulatan cepat:\n"
                f"• ({a} × {b}) / {c} ≈ ({round(a, -1)} × {b_round}) / {c_round}\n"
                f"• Nilai eksak = {a * b:,} / {c} ≈ {approx_f:,.2f}\n"
                f"Bilangan pada pilihan yang paling dekat dengan {approx_f:,.2f} adalah {ans_str}."
            ).replace(",", "."),
            "sumber": "Soal Orisinal Terverifikasi Python (Tipe Estimasi Cepat Viracun / SKD 2026 & CAT BKN)",
            "sumberLinks": [
                {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
                {"label": "SmartCASN", "url": "https://smartcasn.com"},
            ],
        }
    raise RuntimeError("Failed to generate unique estimasi_pecahan")


def gen_pasangan_perkalian_sama(rng, seen_stems):
    """Tipe Gambar 4 (Latsolia): Pasangan perkalian yang hasilnya SAMA?"""
    for _ in range(500):
        # Build 4 prime/small factors p*q*r*s -> group 1: (p*q) x (r*s), group 2: (p*r) x (q*s)
        f = [rng.randint(2, 9) for _ in range(4)]
        a1, b1 = f[0] * f[1], f[2] * f[3]
        a2, b2 = f[0] * f[2], f[1] * f[3]
        if min(a1, b1, a2, b2) < 12 or max(a1, b1, a2, b2) > 96:
            continue
        if {a1, b1} == {a2, b2}:
            continue
        prod_ans = a1 * b1
        assert prod_ans == a2 * b2

        correct_pair = f"{a1} × {b1} dan {a2} × {b2}"
        # Sort normalized signature so unordered duplicates don't occur
        sig_pairs = tuple(sorted([(min(a1, b1), max(a1, b1)), (min(a2, b2), max(a2, b2))]))
        key_sig = f"MULPAIR|{sig_pairs}"
        if key_sig in seen_stems:
            continue

        # Generate 4 strictly unequal distractor pairs (mix close products & matching last digits)
        distractors = []
        used_texts = {correct_pair}
        for attempt in range(80):
            da1 = max(12, min(95, a1 + rng.choice([-6, -4, -2, 2, 4, 6])))
            db1 = max(12, min(95, b1 + rng.choice([-5, -3, -1, 1, 3, 5])))
            da2 = max(12, min(95, a2 + rng.choice([-6, -4, -2, 2, 4, 6])))
            # Pick db2 near da1*db1/da2 so products look deceivingly close
            db2_approx = int(round((da1 * db1) / da2))
            db2 = max(12, min(95, db2_approx + rng.choice([-2, -1, 1, 2])))
            if da1 * db1 == da2 * db2:
                continue
            cand = f"{da1} × {db1} dan {da2} × {db2}"
            if cand not in used_texts:
                used_texts.add(cand)
                distractors.append((cand, da1, db1, da2, db2))
            if len(distractors) == 4:
                break

        if len(distractors) < 4:
            continue

        seen_stems.add(key_sig)
        dist_strs = [d[0] for d in distractors]
        opsi, kunci = pack_opts(correct_pair, dist_strs, rng)
        return {
            "subtest": "TIU",
            "kategori": "Numerik - Berhitung",
            "soal": "Manakah di antara pasangan perkalian berikut yang memiliki hasil SAMA?",
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Tidak perlu mengalikan seluruh opsi satu per satu; gunakan cek digit satuan atau pemfaktoran:\n"
                f"• Pada pilihan {kunci}: {a1} × {b1} = ({f[0]}×{f[1]}) × ({f[2]}×{f[3]}) dan "
                f"{a2} × {b2} = ({f[0]}×{f[2]}) × ({f[1]}×{f[3]}).\n"
                f"• Keduanya bernilai sama persis yaitu {fmt_int_id(prod_ans)}, sedangkan keempat pasangan lain memiliki hasil berbeda."
            ),
            "sumber": "Soal Orisinal Terverifikasi Python (Tipe Hitung Cepat Latsolia / SKD 2026 & CAT BKN)",
            "sumberLinks": [
                {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
                {"label": "SmartCASN", "url": "https://smartcasn.com"},
            ],
        }
    raise RuntimeError("Failed to generate unique pasangan_perkalian_sama")


DATA_SUFFICIENCY_OPTS = [
    "Pernyataan (1) saja cukup, tetapi (2) saja tidak cukup.",
    "Pernyataan (2) saja cukup, tetapi (1) saja tidak cukup.",
    "Kedua pernyataan bersama-sama cukup, tetapi masing-masing saja tidak cukup.",
    "Pernyataan (1) saja cukup dan (2) saja cukup.",
    "Kedua pernyataan tidak cukup.",
]


def gen_kelengkapan_data(pkg_idx, rng, seen_stems):
    """Tipe Gambar 3: Soal Kelengkapan Data (Pernyataan (1) & (2))."""
    target_case = (pkg_idx - 1) % 5  # Evenly balances all 5 DS cases across 100 packages!

    for _ in range(300):
        variant = rng.randint(0, 2)
        if target_case == 0:
            # (1) saja cukup
            a = rng.randint(2, 8)
            x_val = rng.randint(4, 24)
            rhs1 = a * x_val
            y_val = rng.randint(3, 18)
            rhs2 = x_val + y_val
            if variant == 0:
                q_line = "Berapakah nilai x?"
                s1 = f"{a}x = {rhs1}"
                s2 = f"x + y = {rhs2}"
                expl = f"Dari (1), x = {rhs1}/{a} = {x_val} (cukup). Dari (2) saja, ada dua variabel (x dan y) sehingga nilai x tidak tunggal (tidak cukup)."
            elif variant == 1:
                q_line = "Berapakah usia Andi saat ini?"
                s1 = f"{a} kali usia Andi adalah {rhs1} tahun"
                s2 = f"Jumlah usia Andi dan Budi adalah {rhs2} tahun"
                expl = f"Dari (1), usia Andi = {rhs1}/{a} = {x_val} tahun (cukup). Dari (2), usia Budi belum diketahui (tidak cukup)."
            else:
                q_line = "Berapakah panjang sisi sebuah persegi?"
                s1 = f"Keliling persegi tersebut {4 * x_val} cm"
                s2 = f"Jumlah panjang sisi persegi dan lebar persegi panjang adalah {rhs2} cm"
                expl = f"Dari (1), sisi persegi = {4 * x_val}/4 = {x_val} cm (cukup). Dari (2) saja, lebar persegi panjang belum diketahui (tidak cukup)."

        elif target_case == 1:
            # (2) saja cukup
            b = rng.randint(2, 9)
            x_val = rng.randint(5, 25)
            rhs2 = b * x_val
            k = rng.randint(6, 20)
            if variant == 0:
                q_line = "Berapakah nilai x?"
                s1 = f"x - y = {k}"
                s2 = f"{b}x = {rhs2}"
                expl = f"Pernyataan (1) memuat dua variabel tak diketahui (tidak cukup). Dari (2), x = {rhs2}/{b} = {x_val} (cukup)."
            elif variant == 1:
                q_line = "Berapakah harga 1 buku tulis?"
                s1 = f"Selisih harga buku tulis dan pulpen adalah Rp{fmt_int_id(k * 500)}"
                s2 = f"Harga {b} buku tulis adalah {fmt_rp_id(b * x_val * 500)}"
                expl = f"Dari (1) saja harga pulpen tidak diketahui (tidak cukup). Dari (2), harga 1 buku = {fmt_rp_id(b * x_val * 500)}/{b} = {fmt_rp_id(x_val * 500)} (cukup)."
            else:
                q_line = "Berapakah nilai bilangan bulat positif p?"
                s1 = f"p + q = {x_val + k}"
                s2 = f"p² = {x_val * x_val}"
                expl = f"Dari (1), p masih bergantung q (tidak cukup). Dari (2) karena syarat p positif, p = {x_val} (cukup)."

        elif target_case == 2:
            # Bersama-sama cukup
            x_val = rng.randint(6, 22)
            y_val = rng.randint(3, x_val - 2)
            s_sum = x_val + y_val
            s_diff = x_val - y_val
            if variant == 0:
                q_line = "Berapakah nilai x?"
                s1 = f"x + y = {s_sum}"
                s2 = f"x - y = {s_diff}"
                expl = f"Masing-masing pernyataan memuat dua variabel sehingga tidak cukup sendirian. Dengan eliminasi bersama-sama: 2x = {s_sum + s_diff} → x = {x_val}."
            elif variant == 1:
                q_line = "Berapakah luas sebuah persegi panjang?"
                s1 = f"Keliling persegi panjang tersebut {2 * (x_val + y_val)} cm"
                s2 = f"Selisih panjang dan lebarnya adalah {s_diff} cm"
                expl = f"Dari (1) didapat p + l = {s_sum}, dan dari (2) didapat p - l = {s_diff}. Keduanya bersama-sama menghasilkan p = {x_val} cm dan l = {y_val} cm sehingga luasnya {x_val * y_val} cm²."
            else:
                p_harga = rng.randint(4, 15) * 1000
                q_harga = rng.randint(2, 9) * 1000
                if p_harga == q_harga:
                    continue
                q_line = "Berapakah harga 1 kilogram apel?"
                s1 = f"Harga 1 kg apel dan 1 kg jeruk adalah {fmt_rp_id(p_harga + q_harga)}"
                s2 = f"Harga 2 kg apel dan 1 kg jeruk adalah {fmt_rp_id(2 * p_harga + q_harga)}"
                expl = f"Satu persamaan dua variabel tidak cukup. Menggabungkan (2) - (1) langsung memberi harga 1 kg apel = {fmt_rp_id(p_harga)}."

        elif target_case == 3:
            # Masing-masing saja cukup
            x_val = rng.randint(6, 20)
            if variant == 0:
                a1 = rng.randint(2, 6)
                a2 = rng.randint(7, 11)
                q_line = "Berapakah nilai bilangan positif m?"
                s1 = f"{a1}m + 5 = {a1 * x_val + 5}"
                s2 = f"m² = {x_val * x_val}"
                expl = f"Dari (1), m = {x_val} (cukup). Dari (2), karena m positif maka m = {x_val} juga tunggal (cukup). Jadi masing-masing saja cukup."
            elif variant == 1:
                q_line = "Berapakah panjang sisi sebuah persegi?"
                s1 = f"Keliling persegi adalah {4 * x_val} cm"
                s2 = f"Luas persegi adalah {x_val * x_val} cm²"
                expl = f"Dari (1), sisi = {4 * x_val}/4 = {x_val} cm. Dari (2), sisi = √{x_val * x_val} = {x_val} cm. Masing-masing cukup."
            else:
                rate = rng.randint(2, 8)
                q_line = "Berapakah waktu tempuh kendaraan dalam jam?"
                s1 = f"Jarak {rate * x_val} km ditempuh dengan kecepatan {rate * 10 // 10} km/jam"
                s2 = f"Waktu tempuh ditambah 4 jam sama dengan {x_val + 4} jam"
                expl = f"Dari (1) diperoleh t = {x_val} jam, dan dari (2) diperoleh t = {x_val + 4} - 4 = {x_val} jam. Masing-masing cukup."

        else:
            # Kedua tidak cukup
            c1 = rng.randint(8, 30)
            k = rng.randint(2, 5)
            if variant == 0:
                q_line = "Berapakah nilai x?"
                s1 = f"x + y = {c1}"
                s2 = f"{k}x + {k}y = {k * c1}"
                expl = f"Persamaan (2) hanyalah kelipatan {k} dari persamaan (1), sehingga keduanya setara dan tidak memberikan dua persamaan independen. Nilai x tidak dapat ditentukan."
            elif variant == 1:
                q_line = "Berapakah luas persegi panjang ABCD?"
                s1 = f"Keliling persegi panjang adalah {2 * c1} cm"
                s2 = f"Jumlah panjang dan lebar adalah {c1} cm"
                expl = f"Kedua pernyataan menyampaikan informasi identik (p + l = {c1}), sehingga panjang dan lebar punya banyak kemungkinan nilai. Data tidak cukup."
            else:
                q_line = "Berapakah jumlah kelereng Budi saat ini?"
                s1 = f"Kelereng Andi lebih banyak {k} butir dari kelereng Rina"
                s2 = f"Jumlah kelereng Andi dan Rina adalah {c1} butir"
                expl = f"Kedua pernyataan hanya membahas kelereng Andi dan Rina, tidak memuat informasi apa pun tentang kelereng Budi. Data tidak cukup."

        stem = (
            f"Putuskan apakah pernyataan (1) dan (2) berikut cukup untuk menjawab pertanyaan:\n"
            f"\"{q_line}\"\n\n"
            f"Diketahui:\n"
            f"(1) {s1}\n"
            f"(2) {s2}"
        )
        if stem in seen_stems:
            continue
        seen_stems.add(stem)

        # Keep fixed standard order A-E for Data Sufficiency as commonly tested (shuffle happens at runtime if user toggles Auto-Flip options)
        opsi = {LETTERS[i]: DATA_SUFFICIENCY_OPTS[i] for i in range(5)}
        kunci = LETTERS[target_case]
        return {
            "subtest": "TIU",
            "kategori": "Numerik - Perbandingan Kuantitatif",
            "soal": stem,
            "svg": None,
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": expl,
            "sumber": "Soal Orisinal Terverifikasi Python (Tipe Kelengkapan Data SKD CPNS 2026 & CAT BKN)",
            "sumberLinks": [
                {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
                {"label": "SkillAcademy", "url": "https://www.skillacademy.com"},
            ],
        }
    raise RuntimeError("Failed to generate unique kelengkapan_data")


def gen_pola_tabel_3kolom(pkg_idx, rng, seen_stems):
    """Tipe Gambar 6 (Viracun): Tabel 3 Kolom dengan nilai x."""
    rules = [
        ("2×Kolom 1 - Kolom 2", lambda a, b: 2 * a - b),
        ("2×Kolom 1 + Kolom 2", lambda a, b: 2 * a + b),
        ("Kolom 1 + 2×Kolom 2", lambda a, b: a + 2 * b),
        ("3×Kolom 1 - Kolom 2", lambda a, b: 3 * a - b),
        ("Kolom 1 × Kolom 2 + 3", lambda a, b: a * b + 3),
        ("(Kolom 1 + Kolom 2) × 2", lambda a, b: (a + b) * 2),
        ("Kolom 1² - Kolom 2", lambda a, b: a * a - b),
    ]
    for offset_try in range(200):
        rule_name, fn = rules[(pkg_idx + offset_try) % len(rules)]
        rows_full = []
        ok = True
        for r in range(4):
            k1 = rng.randint(5 + r * 3, 14 + r * 6) if "²" not in rule_name else rng.randint(4 + r * 2, 10 + r * 3)
            k2 = rng.randint(4 + r * 2, 12 + r * 4)
            k3 = fn(k1, k2)
            if k3 <= 0 or k3 > 450:
                ok = False
                break
            rows_full.append((k1, k2, k3))
        if not ok:
            continue

        x_row = 0 if pkg_idx % 2 == 1 else 3
        ans_val = rows_full[x_row][2]
        display_rows = [
            (r[0], r[1], "x" if idx == x_row else r[2])
            for idx, r in enumerate(rows_full)
        ]
        key_sig = f"TBL3|{tuple(rows_full)}|{x_row}"
        if key_sig in seen_stems:
            continue
        seen_stems.add(key_sig)

        dists = []
        for delta in [-4, -2, -1, 1, 2, 3, 4, 6]:
            cand = str(ans_val + delta)
            if ans_val + delta > 0 and cand != str(ans_val) and cand not in dists:
                dists.append(cand)
            if len(dists) == 4:
                break
        opsi, kunci = pack_opts(str(ans_val), dists, rng)
        target_k1, target_k2, _ = rows_full[x_row]
        return {
            "subtest": "TIU",
            "kategori": "Numerik - Deret Angka",
            "soal": "Perhatikan pola bilangan pada tabel tiga kolom di bawah ini. Nilai x yang tepat untuk melengkapi tabel adalah ...",
            "svg": render_table_3col_svg(display_rows),
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Pada setiap baris berlaku pola Kolom 3 = {rule_name}.\n"
                f"• Baris pembanding membuktikan aturan konsisten pada seluruh baris.\n"
                f"• Untuk baris target (Kolom 1 = {target_k1}, Kolom 2 = {target_k2}): nilai x = {ans_val}."
            ),
            "sumber": "Soal Orisinal Terverifikasi Python (Tipe Pola Tabel 3 Kolom Viracun / SKD 2026)",
            "sumberLinks": [
                {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
                {"label": "Drillo", "url": "https://drillo.id"},
            ],
        }
    raise RuntimeError("Failed to generate unique pola_tabel_3kolom")


def gen_pola_tabel_suku(pkg_idx, rng, seen_stems):
    """Tipe Gambar 8 (CND / DosenDeso): Tabel Suku ke-n dan Nilai."""
    for _ in range(300):
        a = rng.randint(4, 14)
        b = rng.randint(-9, 15)
        gaps = rng.sample(range(2, 8), 4)
        n1 = rng.randint(2, 5)
        ns = [n1, n1 + gaps[0], n1 + gaps[0] + gaps[1], n1 + gaps[0] + gaps[1] + gaps[2]]
        rows = [(n, a * n + b) for n in ns]
        if any(v <= 0 for _, v in rows):
            continue

        ask_order = pkg_idx % 2 == 1
        target_n = rng.randint(ns[1] + 1, ns[2] + 5)
        while target_n in ns:
            target_n += 1
        target_val = a * target_n + b

        key_sig = f"SUKU|{tuple(rows)}|{target_n}|{ask_order}"
        if key_sig in seen_stems:
            continue
        seen_stems.add(key_sig)

        b_str = f"+ {b}" if b >= 0 else f"- {abs(b)}"
        if ask_order:
            soal = f"Amati hubungan antara nomor suku dan nilainya pada tabel berikut. Nilai {target_val} ada pada urutan ke-..."
            ans_str = str(target_n)
            dists = []
            for d in [-3, -2, -1, 1, 2, 3]:
                if target_n + d > 0 and str(target_n + d) != ans_str:
                    dists.append(str(target_n + d))
                if len(dists) == 4:
                    break
            expl = (
                f"Cek selisih antar-nilai dibagi selisih antar-suku: ({rows[1][1]} - {rows[0][1]}) / ({ns[1]} - {ns[0]}) = {a}.\n"
                f"Sehingga rumus suku adalah U(n) = {a}n {b_str}.\n"
                f"{a}n {b_str} = {target_val} → {a}n = {target_val - b} → n = {target_n}."
            )
        else:
            soal = f"Amati hubungan antara nomor suku dan nilainya pada tabel berikut. Nilai pada suku ke-{target_n} adalah ..."
            ans_str = str(target_val)
            dists = [str(target_val + d) for d in [-a, a, -2 * a, 2 * a]]
            expl = (
                f"Dari perbandingan selisih nilai terhadap selisih urutan suku diperoleh beda konstan = {a}, sehingga U(n) = {a}n {b_str}.\n"
                f"Untuk suku ke-{target_n}: ({a} × {target_n}) {b_str} = {target_val}."
            )

        opsi, kunci = pack_opts(ans_str, dists, rng)
        return {
            "subtest": "TIU",
            "kategori": "Numerik - Deret Angka",
            "soal": soal,
            "svg": render_table_suku_svg(rows),
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": expl,
            "sumber": "Soal Orisinal Terverifikasi Python (Tipe Pola Angka Tabel Suku ke-n / SKD 2026)",
            "sumberLinks": [
                {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
                {"label": "Drillo", "url": "https://drillo.id"},
            ],
        }
    raise RuntimeError("Failed to generate unique pola_tabel_suku")


def gen_deret_tabel_3x3(pkg_idx, rng, seen_stems):
    """Tipe Gambar 9 (BerkarirASN): Deret Tabel Kotak 3x3."""
    rules = [
        ("Kolom 1² + Kolom 2", lambda a, b: a * a + b),
        ("Kolom 1² - Kolom 2", lambda a, b: a * a - b),
        ("(Kolom 1 × Kolom 2) + 4", lambda a, b: a * b + 4),
        ("(Kolom 1 + Kolom 2) × 3", lambda a, b: (a + b) * 3),
        ("Kolom 1 × (Kolom 2 + 2)", lambda a, b: a * (b + 2)),
        ("4×Kolom 1 - Kolom 2", lambda a, b: 4 * a - b),
    ]
    for off in range(250):
        rname, fn = rules[(pkg_idx + off) % len(rules)]
        grid_full = []
        ok = True
        for r in range(3):
            a = rng.randint(2, 8) if "²" in rname else rng.randint(3, 14)
            b = rng.randint(1, 9)
            c = fn(a, b)
            if c <= 0 or c > 150:
                ok = False
                break
            grid_full.append([a, b, c])
        if not ok:
            continue

        q_row = 0 if pkg_idx % 2 == 1 else 2
        ans_val = grid_full[q_row][2]
        display = [
            [row[0], row[1], "?" if r_idx == q_row else row[2]]
            for r_idx, row in enumerate(grid_full)
        ]
        key_sig = f"GRID3X3|{tuple(tuple(x) for x in grid_full)}|{q_row}"
        if key_sig in seen_stems:
            continue
        seen_stems.add(key_sig)

        dists = []
        for d in [-5, -3, -2, -1, 1, 2, 3, 5, 7]:
            if ans_val + d > 0 and str(ans_val + d) not in dists and ans_val + d != ans_val:
                dists.append(str(ans_val + d))
            if len(dists) == 4:
                break
        opsi, kunci = pack_opts(str(ans_val), dists, rng)
        return {
            "subtest": "TIU",
            "kategori": "Numerik - Deret Angka",
            "soal": "Perhatikan susunan bilangan pada deret tabel 3×3 berikut. Bilangan yang tepat menggantikan tanda tanya (?) adalah ...",
            "svg": render_grid_3x3_svg(display),
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Setiap baris memenuhi pola Kolom 3 = {rname}.\n"
                f"• Baris referensi memvalidasi pola yang sama.\n"
                f"• Maka untuk baris target ({grid_full[q_row][0]} dan {grid_full[q_row][1]}), hasilnya adalah {ans_val}."
            ),
            "sumber": "Soal Orisinal Terverifikasi Python (Tipe Deret Tabel Kotak 3×3 BerkarirASN / SKD 2026)",
            "sumberLinks": [
                {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
                {"label": "MisiPNS", "url": "https://misipns.com"},
            ],
        }
    raise RuntimeError("Failed to generate unique deret_tabel_3x3")


def gen_optimalisasi_biaya(pkg_idx, rng, seen_stems):
    """Tipe Gambar 7 (Viracun): Optimalisasi Biaya Paket A vs Paket B."""
    buyers = ["Ani", "Budi", "Citra", "Dina", "Eka", "Fajar", "Gita", "Hadi", "Intan", "Joko"]
    items_cfg = [
        ("buku tulis", "kegiatan kelas"),
        ("map arsip", "kebutuhan administrasi"),
        ("pulpen gel", "perlengkapan ujian"),
        ("botol air mineral", "acara rapat desa"),
        ("kertas catatan", "pelatihan peserta"),
        ("baterai AA", "operasional peralatan kantor"),
    ]
    for _ in range(300):
        buyer = buyers[(pkg_idx - 1) % len(buyers)]
        unit_name, context = rng.choice(items_cfg)
        q_a = rng.choice([3, 4, 5])
        q_b = rng.choice([6, 8, 9, 10])
        if q_b <= q_a or math.gcd(q_a, q_b) == q_a and rng.random() < 0.3:
            pass
        u_a = rng.randint(7, 14) * 1000
        # Make Paket B cheaper per unit than Paket A
        p_a = q_a * u_a
        discount_b = rng.randint(3, 12) * 1000
        p_b = q_b * u_a - discount_b
        if p_b <= p_a or p_b % 1000 != 0:
            continue

        target_qty = rng.randint(q_b + 3, q_b * 3 + 4)

        # Exhaustive exact global minimum cost search for a*q_a + b*q_b >= target_qty
        max_a = math.ceil(target_qty / q_a) + 1
        max_b = math.ceil(target_qty / q_b) + 1
        best_cost = None
        best_combo = None
        all_feasible_costs = set()
        for a_cnt in range(max_a + 1):
            for b_cnt in range(max_b + 1):
                if a_cnt * q_a + b_cnt * q_b >= target_qty:
                    c = a_cnt * p_a + b_cnt * p_b
                    all_feasible_costs.add(c)
                    if best_cost is None or c < best_cost:
                        best_cost = c
                        best_combo = (a_cnt, b_cnt)

        key_sig = f"OPT|{unit_name}|{q_a}|{p_a}|{q_b}|{p_b}|{target_qty}"
        if key_sig in seen_stems:
            continue

        # Distractors: feasible suboptimal costs plus close steps above/near minimum
        higher_feasible = sorted([c for c in all_feasible_costs if c > best_cost])
        cand_dists = higher_feasible[:3]
        for extra in [2000, 4000, 6000, 8000, 12000, -4000]:
            val = best_cost + extra
            if val > 0 and val != best_cost and val not in cand_dists:
                # Only add lower distractor if it is strictly infeasible (< best_cost) - actually negative extras would only happen if not feasible
                if val > best_cost:
                    cand_dists.append(val)
        cand_dists = sorted(set(cand_dists))[:4]
        if len(cand_dists) < 4:
            continue

        seen_stems.add(key_sig)
        ans_str = fmt_rp_id(best_cost)
        dist_strs = [fmt_rp_id(c) for c in cand_dists]
        opsi, kunci = pack_opts(ans_str, dist_strs, rng)
        ba, bb = best_combo
        got_qty = ba * q_a + bb * q_b
        return {
            "subtest": "TIU",
            "kategori": "Numerik - Soal Cerita",
            "soal": (
                f"{buyer} ingin membeli minimal {target_qty} {unit_name} untuk {context}. "
                f"Di toko tersedia dua pilihan paket pada tabel berikut. "
                f"Berapa biaya minimum yang harus dibayar {buyer}?"
            ),
            "svg": render_paket_harga_svg(unit_name, q_a, p_a, q_b, p_b),
            "opsi": opsi,
            "kunci": kunci,
            "skor": None,
            "pembahasan": (
                f"Bandingkan harga satuan dan semua kombinasi memenuhi minimal {target_qty} {unit_name}:\n"
                f"• Paket A: {fmt_rp_id(p_a)} / {q_a} = {fmt_rp_id(p_a // q_a)} per unit\n"
                f"• Paket B: {fmt_rp_id(p_b)} / {q_b} ≈ {fmt_rp_id(p_b // q_b)} per unit (lebih hemat)\n"
                f"• Kombinasi paling hemat adalah {ba} Paket A + {bb} Paket B (total {got_qty} {unit_name}) "
                f"dengan total biaya = {ba}×{fmt_rp_id(p_a)} + {bb}×{fmt_rp_id(p_b)} = {ans_str}."
            ),
            "sumber": "Soal Orisinal Terverifikasi Python (Tipe Optimalisasi Biaya Viracun / SKD 2026 & CAT BKN)",
            "sumberLinks": [
                {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
                {"label": "SkillAcademy", "url": "https://www.skillacademy.com"},
            ],
        }
    raise RuntimeError("Failed to generate unique optimalisasi_biaya")
