# -*- coding: utf-8 -*-
"""65 HOTS TIU Verbal questions: 20 Silogisme, 15 Induktif, 15 Analitis, + 15 Argumen Extra."""

import hashlib
import random

LETTERS = ["A", "B", "C", "D", "E"]


def _tiuv(kategori, soal, opts, kunci_idx, pembahasan):
    seed = int(hashlib.md5(soal.encode("utf-8")).hexdigest()[:8], 16)
    order = list(range(5))
    random.Random(seed).shuffle(order)
    shuffled_opts = [opts[i] for i in order]
    new_kunci_idx = order.index(kunci_idx)
    return {
        "subtest": "TIU",
        "kategori": kategori,
        "soal": soal,
        "svg": None,
        "opsi": {LETTERS[i]: shuffled_opts[i] for i in range(5)},
        "kunci": LETTERS[new_kunci_idx],
        "skor": None,
        "pembahasan": pembahasan,
        "sumber": "Soal Orisinal HOTS 2026 (KepmenPANRB No. 674/2026, Silogisme & Penalaran Kritis CAT BKN)",
        "sumberLinks": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "JadiASN", "url": "https://jadiasn.id"},
        ],
    }


HOTS_TIU_VERBAL_BANK = {
    "Verbal - Silogisme": [
        _tiuv(
            "Verbal - Silogisme",
            "Jika audit keamanan selesai dan persetujuan direktur diterbitkan, maka sistem layanan baru diluncurkan bulan ini. Sistem layanan baru TIDAK diluncurkan bulan ini, padahal audit keamanan sudah selesai. Simpulan yang paling sah adalah ...",
            [
                "Persetujuan direktur belum diterbitkan bulan ini.",
                "Audit keamanan sebenarnya belum selesai seluruhnya.",
                "Persetujuan direktur sudah diterbitkan sejak awal bulan.",
                "Sistem layanan baru akan diluncurkan pada bulan depan.",
                "Jika persetujuan direktur terbit, audit keamanan batal dilakukan.",
            ],
            0,
            "Misal (A ∧ B) -> C. Fakta: ~C dan A. Dari modus tollens: ~(A ∧ B), yang dengan Hukum De Morgan menjadi ~A ∨ ~B. Karena A benar, maka ~B pasti benar (persetujuan direktur belum diterbitkan)."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Suatu usulan anggaran disetujui HANYA JIKA dokumen kajian teknis lengkap dan pagu tidak melampaui batas. Usulan Divisi K tidak melampaui batas pagu, tetapi tidak memperoleh persetujuan maupun menyelesaikan kajian teknis. Simpulan yang pasti sesuai pernyataan tersebut adalah ...",
            [
                "Apabila kajian teknis lengkap, usulan Divisi K pasti langsung disetujui oleh pimpinan.",
                "Belum lengkapnya kajian teknis konsisten dengan tidak disetujuinya usulan Divisi K.",
                "Semua usulan yang melampaui batas pagu tetap dapat disetujui jika kajiannya lengkap.",
                "Usulan Divisi K gagal disetujui semata-mata karena melampaui batas pagu anggaran.",
                "Tidak ada usulan dengan kajian teknis lengkap yang pernah ditolak oleh tim anggaran.",
            ],
            1,
            "'P hanya jika (Q ∧ R)' berarti P -> (Q ∧ R) (bukan sebaliknya!). Tidak terpenuhinya Q (~Q) menyebabkan ~P konsisten, tetapi Q ∧ R tidak menjamin P pasti terjadi."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Semua arsip yang memuat data pribadi wajib disimpan di peladen terenkripsi. Tidak ada berkas di peladen terenkripsi yang boleh diunduh lewat jaringan publik. Sebagian dokumen survei lapangan merupakan arsip yang memuat data pribadi. Simpulan yang tepat adalah ...",
            [
                "Sebagian dokumen survei lapangan tidak boleh diunduh lewat jaringan publik.",
                "Semua dokumen survei lapangan dilarang diunduh lewat jaringan publik terbuka.",
                "Tidak ada dokumen survei lapangan yang disimpan di dalam peladen terenkripsi.",
                "Semua berkas yang tidak boleh diunduh lewat jaringan publik adalah dokumen survei.",
                "Sebagian berkas di peladen terenkripsi wajib diunduh melalui jaringan publik.",
            ],
            0,
            "Sebagian dokumen survei ⊂ arsip data pribadi ⊂ peladen terenkripsi ⊂ dilarang diunduh lewat jaringan publik. Maka sebagian dokumen survei tidak boleh diunduh lewat jaringan publik."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Apabila curah hujan di hulu tinggi, maka debit sungai naik kecuali pintu air waduk dibuka penuh. Apabila debit sungai naik, maka jalur lintas barat macet atau tanggul rendah tergenang. Hari ini curah hujan di hulu tinggi, pintu air waduk tidak dibuka penuh, dan tanggul rendah tidak tergenang. Simpulan yang sah adalah ...",
            [
                "Jalur lintas barat hari ini mengalami kemacetan lalu lintas.",
                "Debit sungai hari ini berhasil diturunkan oleh pintu air waduk.",
                "Jalur lintas barat hari ini dipastikan lancar tanpa hambatan apa pun.",
                "Pintu air waduk hari ini dibuka penuh sehingga tanggul tetap kering.",
                "Jika jalur lintas barat lancar, maka curah hujan di hulu sedang tinggi.",
            ],
            0,
            "Curah hujan tinggi ∧ pintu air tidak dibuka penuh -> debit sungai naik -> (macet ∨ tergenang). Karena tidak tergenang, disjungsi silogisme memastikan jalur lintas barat macet."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Tidak seorang pun peserta pelatihan lanjutan yang belum lulus uji modul dasar. Sebagian pegawai Unit Pemetaan sedang mengikuti pelatihan lanjutan, dan semua pegawai Unit Pemetaan sudah menyerahkan laporan bulanan. Simpulan yang sah adalah ...",
            [
                "Sebagian pegawai yang sudah menyerahkan laporan bulanan telah lulus uji modul dasar.",
                "Semua pegawai Unit Pemetaan dipastikan sedang mengikuti pelatihan lanjutan saat ini.",
                "Semua peserta yang lulus uji modul dasar pasti berasal dari Unit Pemetaan daerah.",
                "Sebagian peserta pelatihan lanjutan belum menyerahkan laporan bulanan ke pimpinan.",
                "Tidak ada pegawai Unit Pemetaan yang pernah mengikuti ujian modul dasar sebelumnya.",
            ],
            0,
            "Sebagian Unit Pemetaan ∈ Pelatihan lanjutan ⊂ Lulus modul dasar; seluruh Unit Pemetaan ⊂ Sudah serahkan laporan. Irisannya: sebagian yang menyerahkan laporan sudah lulus modul dasar."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Negasi yang setara secara logika dari pernyataan: 'Semua koordinator wilayah menyerahkan peta tepat waktu DAN menandatangani berita acara validasi' adalah ...",
            [
                "Ada koordinator wilayah yang tidak menyerahkan peta tepat waktu atau tidak menandatangani berita acara validasi.",
                "Semua koordinator wilayah tidak menyerahkan peta tepat waktu dan tidak menandatangani berita acara validasi.",
                "Sebagian koordinator wilayah menyerahkan peta tepat waktu tetapi tetap wajib menandatangani berita acara.",
                "Tidak ada koordinator wilayah yang bersedia menyerahkan peta tepat waktu maupun menandatangani berita acara.",
                "Jika semua koordinator menyerahkan peta tepat waktu, maka berita acara validasi pasti sudah ditandatangani.",
            ],
            0,
            "Negasi dari '∀x (P(x) ∧ Q(x))' adalah '∃x (~P(x) ∨ ~Q(x))', yaitu ada koordinator wilayah yang tidak menyerahkan peta tepat waktu ATAU tidak menandatangani berita acara validasi."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Jika server cadangan aktif, maka layanan tetap berjalan meskipun listrik padam. Jika listrik padam dan generator tidak menyala, maka ruang pendingin berhenti bekerja. Saat ini listrik padam, server cadangan aktif, dan ruang pendingin tidak berhenti bekerja. Simpulan yang paling tepat adalah ...",
            [
                "Layanan tetap berjalan dan generator ruang pendingin sedang menyala.",
                "Layanan berhenti berjalan meskipun server cadangan dalam kondisi aktif.",
                "Listrik tidak padam karena ruang pendingin tetap beroperasi normal.",
                "Server cadangan tidak aktif sehingga generator terpaksa dinyalakan.",
                "Jika layanan tetap berjalan, maka ruang pendingin pasti dimatikan.",
            ],
            0,
            "Listrik padam ∧ server cadangan aktif -> layanan berjalan. Karena listrik padam tetapi ruang pendingin TIDAK berhenti (~C), kontraposisi (P ∧ ~G) -> C memberi ~(~G) = G (generator menyala)."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Pernyataan: 'Jika pegawai tidak memperbarui kata sandi berkala, maka akses portal kepegawaian dibekukan sementara.' Pernyataan mana yang secara logika EKUIVALEN dengan pernyataan tersebut?",
            [
                "Pegawai memperbarui kata sandi berkala atau akses portal kepegawaian dibekukan sementara.",
                "Jika akses portal kepegawaian dibekukan sementara, maka pegawai pasti lupa memperbarui kata sandi.",
                "Jika pegawai memperbarui kata sandi berkala, maka akses portal kepegawaian tidak mungkin dibekukan.",
                "Pegawai tidak memperbarui kata sandi berkala dan akses portal kepegawaian tidak pernah dibekukan.",
                "Akses portal kepegawaian hanya dibekukan apabila pegawai memperbarui kata sandi lebih dari sekali.",
            ],
            0,
            "Bentuk '~P -> Q' ekuivalen dengan kontraposisinya '~Q -> P' DAN dengan disjungsinya '~~P ∨ Q ≡ P ∨ Q': 'Pegawai memperbarui kata sandi berkala ATAU akses portal dibekukan sementara.'"
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Semua peserta jalur afirmasi yang memperoleh nilai di atas ambang batas berhak mengikuti tahap wawancara. Sebagian pendaftar dari kabupaten kepulauan adalah peserta jalur afirmasi. Ternyata, seluruh pendaftar dari kabupaten kepulauan belum mencapai nilai ambang batas. Simpulan yang tepat adalah ...",
            [
                "Seluruh pendaftar dari kabupaten kepulauan tidak termasuk yang berhak wawancara melalui jalur di atas.",
                "Sebagian pendaftar dari kabupaten kepulauan berhak mengikuti tahap wawancara bersama jalur umum.",
                "Tidak ada peserta jalur afirmasi di tingkat nasional yang memperoleh nilai di atas ambang batas.",
                "Semua peserta yang tidak mencapai ambang batas berasal dari wilayah kabupaten kepulauan.",
                "Sebagian pendaftar jalur afirmasi dari kabupaten kepulauan sudah dinyatakan lulus tahap wawancara.",
            ],
            0,
            "Premis menyebut syarat 'memperoleh nilai di atas ambang batas' berlaku bagi jalur afirmasi yang berhak wawancara; namun seluruh pendaftar kepulauan belum mencapai ambang batas, sehingga tak satu pun dari mereka memenuhi aturan berhak wawancara tersebut."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Setiap desa yang menerima dana penguatan pangan wajib membentuk koperasi tani aktif atau memiliki lumbung cadangan desa. Desa Suka Maju menerima dana penguatan pangan, namun hingga akhir triwulan belum memiliki lumbung cadangan desa. Bila suatu desa belum membentuk koperasi tani aktif, ia dikenai pembinaan khusus. Ternyata Desa Suka Maju TIDAK dikenai pembinaan khusus. Simpulan yang sah adalah ...",
            [
                "Desa Suka Maju sudah membentuk koperasi tani aktif sebelum akhir triwulan.",
                "Desa Suka Maju sebenarnya tidak pernah menerima dana penguatan pangan tahun ini.",
                "Desa Suka Maju telah membangun lumbung cadangan desa pada awal bulan lalu.",
                "Seluruh desa penerima dana penguatan pangan wajib memiliki lumbung cadangan desa.",
                "Desa yang memiliki lumbung cadangan desa otomatis selalu dikenai pembinaan khusus.",
            ],
            0,
            "Tidak dikenai pembinaan khusus -> (modus tollens) sudah membentuk koperasi tani aktif. Konsisten pula dengan syarat disjungsi 'koperasi aktif ∨ lumbung cadangan'."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Jika pelatihan analisis spasial digelar luring, maka biaya akomodasi naik atau durasi pelatihan dipangkas dua hari. Pelatihan analisis spasial digelar secara luring, padahal pagu biaya akomodasi tidak naik sama sekali. Simpulan yang pasti benar adalah ...",
            [
                "Durasi pelatihan analisis spasial dipangkas dua hari.",
                "Pelatihan analisis spasial akhirnya dipindahkan menjadi daring penuh.",
                "Biaya akomodasi naik diam-diam meskipun tidak tercatat di pagu anggaran.",
                "Durasi pelatihan diperpanjang dua hari agar materi spasial tuntas penuh.",
                "Jika durasi dipangkas dua hari, maka biaya akomodasi pasti meningkat.",
            ],
            0,
            "Luring -> (Akomodasi naik ∨ Durasi dipangkas). Fakta: Luring dan ~Akomodasi naik. Oleh sebab itu, durasi pelatihan pasti dipangkas dua hari."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Sebagian perangkat pengukur lapangan di Gudang Barat sudah dikalibrasi ulang. Semua perangkat yang sudah dikalibrasi ulang diberi segel biru. Tidak ada perangkat bersegel biru yang boleh dipinjam tanpa formulir izin kepala seksi. Simpulan yang sah adalah ...",
            [
                "Sebagian perangkat pengukur lapangan di Gudang Barat tidak boleh dipinjam tanpa formulir izin kepala seksi.",
                "Semua perangkat pengukur lapangan di Gudang Barat wajib dipinjam menggunakan formulir izin kepala seksi.",
                "Semua perangkat yang diberi segel biru merupakan peralatan ukur yang disimpan di Gudang Barat.",
                "Sebagian perangkat di Gudang Barat yang sudah dikalibrasi ulang tidak memperoleh segel berwarna biru.",
                "Tidak ada perangkat di Gudang Barat yang perlu dikalibrasi ulang sebelum dipinjamkan ke lapangan.",
            ],
            0,
            "Sebagian Gudang Barat -> dikalibrasi ulang -> bersegel biru -> dilarang dipinjam tanpa formulir izin kepala seksi."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Apabila indeks integritas unit di bawah 75, maka inspektorat melakukan audit investigatif. Apabila indeks transparansi layanan di atas 80, maka unit memperoleh piagam zona integritas. Tahun ini Unit M tidak memperoleh piagam zona integritas atau indeks integritasnya di bawah 75. Informasi bahwa indeks transparansi Unit M mencapai 84 memastikan simpulan ...",
            [
                "Pernyataan 'indeks integritas Unit M di bawah 75 atau tidak mendapat piagam' membuat audit pasti berjalan.",
                "Unit M otomatis memperoleh piagam zona integritas meskipun indeks integritasnya masih rendah.",
                "Inspektorat tidak mungkin melakukan audit investigatif terhadap Unit M pada tahun berjalan.",
                "Indeks transparansi layanan di atas 80 tidak ada hubungannya dengan piagam zona integritas.",
                "Unit M pasti memiliki indeks integritas di atas 85 karena indeks transparansinya mencapai 84.",
            ],
            0,
            "Karena transparansi Unit M = 84 (>80), premis 2 menjamin Unit M PASTI memperoleh piagam (~(~Piagam)). Pada disjungsi (~Piagam ∨ Integritas < 75), gugurnya ~Piagam memaksa Integritas < 75 benar -> audit investigatif pasti dilakukan!"
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Tidak ada laporan keuangan yang valid jika lampiran bukti transaksi belum lengkap. Sebagian berkas pertanggungjawaban bulan Juni memiliki lampiran bukti transaksi yang belum lengkap. Semua laporan yang ditolak sistem perbendaharaan wajib direvisi dalam lima hari kerja. Manakah pernyataan yang PASTI benar?",
            [
                "Sebagian berkas pertanggungjawaban bulan Juni bukan merupakan laporan keuangan yang valid.",
                "Semua berkas pertanggungjawaban bulan Juni wajib direvisi dalam waktu lima hari kerja.",
                "Sebagian berkas pertanggungjawaban bulan Juni sudah pasti ditolak sistem perbendaharaan.",
                "Semua laporan keuangan yang valid otomatis diterima sistem tanpa perlu tanda tangan pejabat.",
                "Tidak ada berkas pertanggungjawaban bulan Juni yang memiliki lampiran bukti transaksi lengkap.",
            ],
            0,
            "Hati-hati! Premis tidak menyatakan bahwa 'laporan tidak valid pasti ditolak sistem', jadi opsi C belum pasti. Yang pasti dari kontraposisi premis 1: sebagian berkas Juni belum lengkap buktinya -> bukan laporan valid."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Setiap pegawai yang bertugas di pos perbatasan harus menguasai bahasa daerah setempat atau didampingi penerjemah resmi. Jika seorang pegawai didampingi penerjemah resmi, maka jadwal kunjungannya disesuaikan dengan agenda sekretariat kabupaten. Roni bertugas di pos perbatasan dan jadwal kunjungannya TIDAK disesuaikan dengan agenda sekretariat kabupaten. Simpulan yang tepat adalah ...",
            [
                "Roni menguasai bahasa daerah setempat.",
                "Roni bertugas di pos perbatasan bersama dua penerjemah resmi.",
                "Jadwal kunjungan seluruh pegawai pos perbatasan ditentukan sekretariat kabupaten.",
                "Roni tidak diizinkan melaksanakan tugas wawancara di pos perbatasan.",
                "Pegawai yang menguasai bahasa daerah tidak wajib bertugas di pos perbatasan.",
            ],
            0,
            "Tidak disesuaikan jadwal sekretariat -> (modus tollens) Roni TIDAK didampingi penerjemah resmi. Karena wajib (menguasai bahasa daerah ∨ didampingi penerjemah), Roni pasti menguasai bahasa daerah."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Jika permintaan sertifikat halal meningkat tajam, maka jam layanan verifikasi diperpanjang atau jumlah penyelia ditambah. Jika jam layanan verifikasi diperpanjang, maka honorarium lembur dialokasikan. Ternyata honorarium lembur tidak dialokasikan dan jumlah penyelia tidak ditambah. Simpulan yang sah adalah ...",
            [
                "Permintaan sertifikat halal tidak meningkat tajam.",
                "Jumlah penyelia tetap ditambah meskipun tanpa honorarium lembur.",
                "Jam layanan verifikasi tetap diperpanjang menggunakan anggaran rutin.",
                "Permintaan sertifikat halal meningkat tajam pada akhir triwulan ini.",
                "Jika honorarium lembur tidak ada, penyelia wajib bekerja tanpa batas waktu.",
            ],
            0,
            "~Honorarium lembur -> ~Jam layanan diperpanjang. Diketahui juga ~Penyelia ditambah. Maka ~(~A ∨ ~B menjadi ~(A ∨ B)), sehingga modus tollens atas premis 1 menghasilkan ~Permintaan meningkat tajam."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Semua berkas lelang bernilai di atas dua miliar rupiah melewati reviu probity audit. Sebagian paket pengadaan infrastruktur digital memiliki nilai di atas dua miliar rupiah. Tidak satu pun proyek yang melewati reviu probity audit boleh memulai tanda tangan kontrak sebelum catatan auditor ditindaklanjuti. Simpulan yang pasti benar adalah ...",
            [
                "Sebagian paket pengadaan digital tidak boleh menandatangani kontrak sebelum catatan auditor selesai.",
                "Seluruh paket pengadaan infrastruktur digital bernilai di atas dua miliar rupiah dan melewati probity audit.",
                "Semua proyek yang dilarang menandatangani kontrak lebih awal berasal dari paket pengadaan infrastruktur digital.",
                "Sebagian berkas lelang di bawah dua miliar rupiah tidak perlu menindaklanjuti catatan pemeriksa internal.",
                "Tidak ada paket pengadaan infrastruktur digital yang lolos melewati tahapan reviu probity audit tahun ini.",
            ],
            0,
            "Sebagian pengadaan digital (>2M) -> melewati probity audit -> dilarang teken kontrak sebelum catatan auditor ditindaklanjuti."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Bila tarif retribusi parkir dinaikkan tanpa perbaikan kualitas fasilitas, keluhan warga meningkat. Bila keluhan warga meningkat, dewan pengawas memanggil kepala dinas. Kepala dinas tidak dipanggil dewan pengawas meskipun tarif retribusi parkir benar-benar dinaikkan. Simpulan yang paling konsisten adalah ...",
            [
                "Perbaikan kualitas fasilitas parkir ikut dilakukan bersamaan dengan kenaikan tarif retribusi.",
                "Keluhan warga tetap meningkat tinggi meski dewan pengawas menunda pemanggilan kepala dinas.",
                "Tarif retribusi parkir batal dinaikkan oleh pemerintah daerah karena khawatir ditolak masyarakat.",
                "Dewan pengawas hanya memanggil kepala dinas apabila pendapatan daerah turun di bawah target.",
                "Tidak ada warga yang menyampaikan keluhan tentang layanan fasilitas publik sepanjang tahun ini.",
            ],
            0,
            "Tidak dipanggil dewan pengawas -> ~keluhan meningkat -> ~(tarif naik ∧ ~perbaikan fasilitas). Karena tarif benar-benar naik, maka ~(~perbaikan fasilitas) = perbaikan kualitas fasilitas benar dilakukan."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Setiap peserta yang masuk tiga besar kompetisi inovasi pelayanan memperoleh rekomendasi beasiswa S2, KECUALI mereka yang telah menempuh pendidikan pascasarjana sebelumnya. Dira adalah juara kedua kompetisi tersebut dan saat ini berstatus lulusan sarjana terapan (D-IV). Simpulan yang sah adalah ...",
            [
                "Dira memperoleh rekomendasi beasiswa S2.",
                "Dira tidak berhak memperoleh rekomendasi beasiswa S2 karena lulusan D-IV.",
                "Seluruh juara kompetisi inovasi pelayanan otomatis menjadi penerima beasiswa penuh.",
                "Hanya peserta bergelar D-IV yang diizinkan mendaftar kompetisi inovasi pelayanan.",
                "Dira wajib menunda kuliah S2 sampai tiga tahun kerja setelah kompetisi selesai.",
            ],
            0,
            "Dira masuk tiga besar (juara 2) dan belum menempuh pascasarjana (D-IV setara S1/sarjana terapan), sehingga pengecualian tidak berlaku dan Dira memperoleh rekomendasi beasiswa S2."
        ),
        _tiuv(
            "Verbal - Silogisme",
            "Beberapa modul e-learning ASN sudah dilengkapi takarir (subtitle) ramah tunarungu. Semua modul yang memuat video praktikum lapangan diwajibkan menyertakan panduan teks ringkas. Semua modul yang dilengkapi takarir ramah tunarungu justru tidak memuat video praktikum lapangan. Simpulan yang pasti benar adalah ...",
            [
                "Ada modul e-learning ASN yang tidak memuat video praktikum lapangan.",
                "Semua modul e-learning ASN wajib memuat panduan teks ringkas tanpa video.",
                "Sebagian modul yang memuat panduan teks ringkas memiliki takarir ramah tunarungu.",
                "Tidak ada modul e-learning ASN yang menyediakan takarir maupun panduan teks ringkas.",
                "Semua modul video praktikum lapangan telah dilengkapi takarir ramah tunarungu terbaru.",
            ],
            0,
            "Premis 1: ∃x (Modul(x) ∧ Takarir(x)). Premis 3: ∀x (Takarir(x) -> ~VideoPraktikum(x)). Gabung keduanya: ada modul e-learning ASN yang tidak memuat video praktikum lapangan."
        ),
    ],
    "Verbal - Penalaran Induktif": [
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Pada 2025, jumlah kecelakaan lalu lintas di Kota X meningkat dari 140 kasus menjadi 196 kasus (+40%). Namun, data dinas perhubungan menunjukkan jumlah kendaraan terdaftar bermotor aktif di Kota X melonjak dari 80.000 menjadi 160.000 unit (+100%) akibat pembukaan dua kawasan industri baru. Simpulan induktif yang paling akurat dari data tersebut adalah ...",
            [
                "Meskipun jumlah absolut kasus meningkat, tingkat risiko kecelakaan per unit kendaraan justru mengalami penurunan.",
                "Pembukaan kawasan industri baru terbukti memperburuk kualitas aspal seluruh jalan raya di wilayah Kota X.",
                "Pelanggaran lalu lintas di Kota X pada 2025 berlangsung dua kali lebih fatal dibandingkan tahun sebelumnya.",
                "Kebijakan pembatasan kepemilikan sepeda motor segera menghapus seluruh kasus kecelakaan di kawasan industri.",
                "Data kecelakaan lalu lintas tidak memiliki kaitan sama sekali dengan pertumbuhan jumlah armada kendaraan aktif.",
            ],
            0,
            "Ini jebakan base-rate: kasus absolut naik 40% (140 -> 196), tetapi populasi kendaraan naik 100% (80rb -> 160rb). Rasio kecelakaan turun dari 1,75 per 1.000 kendaraan menjadi 1,225 per 1.000 kendaraan."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Survei terhadap 600 pelaku usaha mikro yang masih bertahan setelah tiga tahun pandemi memperlihatkan 82% di antaranya menggunakan pembukuan aplikasi kasir digital. Sebaliknya, survei tidak menyertakan pelaku usaha yang sudah tutup pada periode yang sama. Kesimpulan manakah yang paling berhati-hati dan didukung bukti tersebut?",
            [
                "Aplikasi kasir populer di usaha yang bertahan, namun dampaknya belum pasti tanpa data usaha tutup.",
                "Penggunaan aplikasi kasir digital secara langsung menjamin setiap usaha mikro terhindar dari risiko kebangkrutan.",
                "Delapan belas persen usaha mikro yang tidak memakai aplikasi kasir digital pasti mengalami kerugian besar tahun depan.",
                "Seluruh pelaku usaha mikro yang bangkrut saat pandemi disebabkan oleh penolakan terhadap pencatatan keuangan modern.",
                "Pemerintah daerah tidak perlu lagi memberikan pelatihan manajemen pasar karena aplikasi kasir sudah cukup menopang omzet.",
            ],
            0,
            "Sampel hanya mengambil usaha yang bertahan (survivorship bias). Tanpa mengetahui berapa persen usaha yang tutup yang juga memakai aplikasi kasir digital, klaim kausalitas belum dapat disimpulkan."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Di Kabupaten Utara, desa-desa dengan persentase rumah tangga berlangganan internet cepat tinggi juga tercatat memiliki rata-rata nilai literasi numerasi siswa SD 15 poin lebih tinggi daripada desa pedalaman. Namun, desa-desa tersebut sekaligus memiliki rasio guru berpendidikan S1 lebih merata serta rata-rata pendapatan keluarga 2,4 kali lebih besar. Simpulan yang paling tepat adalah ...",
            [
                "Korelasi internet cepat dan nilai numerasi tidak dapat langsung dianggap sebab-akibat tunggal karena dipengaruhi faktor guru dan ekonomi keluarga.",
                "Pemasangan jaringan internet berkecepatan tinggi secara otomatis menaikkan nilai numerasi seluruh siswa di desa pedalaman sebesar 15 poin.",
                "Pendapatan keluarga tidak memengaruhi capaian belajar siswa selama sekolah dasar sudah terhubung dengan layanan internet nirkabel.",
                "Seluruh desa dengan pendapatan keluarga rendah memiliki mutu tenaga pengajar yang lebih buruk dalam mengajar literasi numerasi.",
                "Pengadaan buku teks matematika cetak tidak lagi relevan dibandingkan pemasangan jaringan serat optik di tiap ruang kelas sekolah dasar.",
            ],
            0,
            "Adanya variabel perancu (confounding variables: rasio guru S1 dan ekonomi keluarga) melarang penarikan hubungan kausal langsung hanya dari korelasi antara internet dan skor numerasi."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Sejak rumah sakit daerah menerapkan pendaftaran antrean poliklinik melalui aplikasi ponsel, rata-rata waktu tunggu pasien di ruang lobi turun dari 75 menit menjadi 22 menit. Di sisi lain, pusat pengaduan mencatat lonjakan keluhan warga lanjut usia yang datang tanpa pendamping karena kesulitan mendaftar sebelum tiba di loket. Simpulan induktif yang paling komprehensif adalah ...",
            [
                "Aplikasi antrean memangkas durasi tunggu di ruang lobi secara nyata, tetapi memunculkan hambatan akses baru bagi kelompok lansia nondigital.",
                "Seluruh warga lanjut usia di daerah tersebut menolak perkembangan teknologi layanan kesehatan karena merasa sistem lama lebih nyaman.",
                "Penerapan aplikasi antrean sebaiknya dibatalkan sepenuhnya agar antrean kembali normal menjadi tujuh puluh lima menit di ruang tunggu.",
                "Penurunan waktu tunggu membuktikan bahwa jumlah dokter spesialis di rumah sakit daerah tersebut bertambah dua kali lipat tahun ini.",
                "Keluhan warga lanjut usia tidak perlu diperhatikan karena mayoritas pasien usia muda sangat puas memakai aplikasi ponsel terbaru.",
            ],
            0,
            "Data memuat dua dampak bersamaan: efisiensi waktu tunggu (75 -> 22 menit) dan eksklusi/kendala bagi lansia. Simpulan seimbang merangkum kedua temuan tanpa mengabaikan salah satunya."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Data ekspor komoditas kopi Kecamatan Lembah selama 2022–2025 menunjukkan volume pengiriman biji mentah (green bean) naik 25%, namun nilai total penerimaan devisa petani hanya tumbuh 4% karena harga komoditas global berfluktuasi. Sementara itu, kelompok tani yang mengolah 30% panennya menjadi kopi sangrai bersertifikat indikasi geografis mencatat kenaikan pendapatan bersih 34%. Simpulan yang paling didukung data adalah ...",
            [
                "Hilirisasi bernilai tambah dan sertifikasi mutu melonjakkan pendapatan petani di atas ekspor mentah.",
                "Seluruh petani kopi di Kecamatan Lembah sebaiknya langsung membakar stok biji mentah agar harga kopi sangrai dunia segera naik drastis.",
                "Fluktuasi harga komoditas global hanya memengaruhi pendapatan petani yang memproduksi kopi bersertifikat indikasi geografis.",
                "Kenaikan volume ekspor bahan mentah sebesar 25% secara otomatis menurunkan kesejahteraan ekonomi seluruh rumah tangga petani daerah.",
                "Sertifikasi indikasi geografis hanya dapat diperoleh oleh koperasi besar yang mengekspor kopi mentah di atas seratus ton per bulan.",
            ],
            0,
            "Kontras angka data (volume mentah +25% hanya menghasilkan nilai +4%, sedangkan olahan sangrai + sertifikat naik +34%) secara kuat mendukung kesimpulan keunggulan hilirisasi nilai tambah."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Pemerintah kota memasang sensor kualitas udara di 12 ruas jalan utama selama enam bulan. Rata-rata indeks pencemaran partikulat tercatat paling tinggi antara pukul 07.00–09.00 dan 16.30–18.30 pada hari kerja, kemudian menurun 48% pada hari libur nasional meski suhu udara siang hari sama panasnya. Berdasarkan pola data tersebut, simpulan yang paling valid adalah ...",
            [
                "Lonjakan pencemaran partikulat di ruas jalan utama berpola kuat mengikuti jam sibuk arus komuter kendaraan pada hari kerja.",
                "Suhu udara siang hari merupakan penyebab tunggal kenaikan partikulat berbahaya di seluruh kawasan permukiman kota.",
                "Hari libur nasional menyebabkan warga kota menghentikan seluruh aktivitas memasak sehingga kualitas udara menjadi bersih sempurna.",
                "Sensor kualitas udara di kedua belas ruas jalan utama tidak bekerja akurat pada hari kerja karena terpapar getaran kendaraan berat.",
                "Pemindahan jam kerja pegawai menjadi dua puluh menit lebih siang pasti menghilangkan seluruh emisi partikulat di pusat kota.",
            ],
            0,
            "Pola temporal (puncak di jam berangkat & pulang kerja, anjlok 48% pada hari libur saat suhu siang identik) mengindikasikan kontribusi utama lalu lintas komuter harian."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Dalam uji coba pembelajaran menggunakan modul video interaktif di Sekolah P, rata-rata nilai ulangan harian naik dari 68 menjadi 81 dalam empat minggu. Namun, pengawas mencatat bahwa selama uji coba berlangsung, jam belajar tambahan sore hari juga ditingkatkan dari 0 menjadi 4 jam per pekan dengan bimbingan langsung dua guru matematika. Simpulan yang paling tepat atas efektivitas modul video adalah ...",
            [
                "Peningkatan nilai belum murni berasal dari modul video karena jam bimbingan guru juga bertambah.",
                "Modul video interaktif terbukti empat kali lebih efektif daripada bimbingan tatap muka guru dalam menaikkan nilai siswa Sekolah P.",
                "Tanpa modul video interaktif, bimbingan tambahan empat jam per pekan oleh guru matematika dipastikan tidak akan mengubah nilai ujian.",
                "Kenaikan nilai dari 68 menjadi 81 membuktikan bahwa kurikulum tatap muka konvensional tidak lagi relevan diterapkan di sekolah mana pun.",
                "Siswa Sekolah P hanya mengalami peningkatan pemahaman pada materi pengantar karena durasi uji coba baru berjalan selama empat minggu.",
            ],
            0,
            "Dua intervensi berjalan bersamaan (modul video + 4 jam les tambahan tatap muka) menciptakan efek perancu sehingga kontribusi tunggal modul video tidak bisa dipisahkan."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Evaluasi proyek irigasi mikro di 20 desa kering memperlihatkan bahwa 12 desa yang dikelola kelompok petani pemakai air (P3A) berizin tetap mengalirkan air optimal hingga tahun ketiga, sedangkan 6 dari 8 desa tanpa kepengurusan P3A aktif mengalami pendangkalan saluran setelah bulan ke-14. Simpulan induktif yang paling sesuai adalah ...",
            [
                "Keberlanjutan fungsi irigasi desa sangat bergantung pada tata kelola petani, bukan sekadar bangun fisik.",
                "Pembangunan fisik saluran irigasi di delapan desa tanpa P3A dipastikan menggunakan material bangunan yang seluruhnya di bawah standar teknis.",
                "Seluruh kelompok P3A di dua belas desa tersebut memperoleh dana pemeliharaan tambahan rahasia dari perusahaan konstruksi swasta.",
                "Wilayah pertanian kering sebaiknya tidak dibangun saluran irigasi mikro sebelum seluruh petani lulus pelatihan teknik sipil dasar.",
                "Pendangkalan saluran air terjadi otomatis setelah bulan keempat belas di semua desa terlepas dari ada atau tidaknya pemeliharaan warga.",
            ],
            0,
            "Perbandingan antara 12/12 desa berkelompok P3A aktif vs 6/8 desa tanpa P3A aktif menunjukkan peran penting kelembagaan tata kelola pasca-konstruksi."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Data kepegawaian sebuah instansi mencatat tingkat pengunduran diri (turnover) pegawai muda usia 23–28 tahun pada divisi operasional mencapai 19% per tahun, jauh lebih tinggi dibanding divisi perencanaan sebesar 4%. Wawancara keluar (exit interview) mengungkapkan 74% pegawai divisi operasional merasa jenuh dengan tugas input data manual berulang tanpa jenjang pengembangan kompetensi jelas. Simpulan yang paling relevan adalah ...",
            [
                "Otomasi tugas rutin dan pemetaan jalur karier berpeluang menekan pengunduran diri staf muda.",
                "Pegawai usia 23–28 tahun secara alami kurang memiliki dedikasi kerja dibandingkan pegawai senior yang sudah bekerja di atas sepuluh tahun.",
                "Divisi perencanaan tidak mengalami masalah turnover semata-mata karena beban kerjanya jauh lebih ringan daripada divisi operasional.",
                "Seluruh pegawai muda yang keluar dari divisi operasional dipastikan pindah bekerja ke perusahaan teknologi multinasional di luar negeri.",
                "Menaikkan batas usia minimal rekrutmen pegawai menjadi 35 tahun akan langsung menghilangkan seluruh keluhan kejenuhan kerja di kantor.",
            ],
            0,
            "Akar temuan exit interview (74% jenuh pada entri manual berulang + kurang kejelasan jenjang kompetensi) langsung mengarah pada solusi otomasi tugas rutin dan kejelasan pengembangan karier."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Pada tahun ajaran 2025, tingkat kelulusan siswa SMA di Kecamatan R pada seleksi masuk PTN naik dari 18% menjadi 27%. Namun, penelusuran alumni menunjukkan jumlah pendaftar PTN asal Kecamatan R turun dari 400 siswa menjadi 260 siswa (banyak siswa memilih langsung bekerja), sementara jumlah yang diterima hanya berubah tipis dari 72 menjadi 70 siswa. Simpulan yang paling akurat membaca fenomena tersebut adalah ...",
            [
                "Kenaikan persentase kelulusan terutama dipicu oleh menyusutnya jumlah pendaftar (penyebut), bukan karena lonjakan jumlah siswa yang diterima.",
                "Kualitas persiapan ujian masuk PTN di SMA Kecamatan R mengalami kemajuan luar biasa sehingga jumlah yang diterima bertambah sangat pesat.",
                "Penurunan jumlah pendaftar PTN membuktikan seluruh lulusan SMA di Kecamatan R telah memperoleh upah tinggi di sektor manufaktur.",
                "Setiap kali jumlah pendaftar seleksi PTN menurun di suatu kecamatan, jumlah siswa yang diterima otomatis naik di atas seratus orang.",
                "Kebijakan seleksi masuk PTN tahun 2025 memberikan kuota afirmasi khusus berlipat ganda bagi seluruh siswa di wilayah Kecamatan R.",
            ],
            0,
            "Cek angkanya: 72/400 = 18%, lalu 70/260 ≈ 26,9% (~27%). Jumlah diterima justru turun tipis (72 -> 70), tetapi persentase naik karena penyebut menyusut tajam (400 -> 260)!"
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Analisis keluhan pengadaan di portal e-katalog daerah menemukan bahwa 65% keterlambatan kirim terjadi pada kontrak yang ditandatangani pada tiga minggu terakhir bulan November, meskipun penyedia barangnya sama dengan penyedia berkinerja cepat di bulan Mei. Penyedia mengungkapkan penumpukan pesanan serentak dari puluhan instansi memicu kelangkaan armada angkut. Simpulan induktif yang paling tepat adalah ...",
            [
                "Penumpukan kontrak akhir tahun memicu kemacetan logistik sehingga percepatan lelang awal diperlukan.",
                "Penyedia barang di e-katalog daerah sengaja menurunkan kecepatan layanan pengiriman barang menjelang pergantian tahun kalender.",
                "Pembelian barang di bulan Mei selalu memiliki harga satuan lebih murah daripada harga barang yang sama pada bulan November.",
                "Solusi paling efektif untuk mencegah keterlambatan adalah memutus kontrak seluruh penyedia lokal yang kehabisan armada di bulan November.",
                "Penambahan jumlah penyedia baru tidak diperlukan karena masalah keterlambatan sepenuhnya disebabkan oleh gangguan cuaca musim hujan.",
            ],
            0,
            "Vendor yang sama cepat di Mei menjadi lambat di akhir November akibat puncak pesanan serentak (bottleneck musiman), mendukung solusi pemerataan jadwal eksekusi pengadaan lebih awal."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Sebuah bank daerah meluncurkan layanan verifikasi pembukaan rekening secara swadaya di aplikasi, yang menurunkan biaya pemrosesan per nasabah hingga 60%. Akan tetapi, dalam tiga bulan pertama, rasio pembatalan pengajuan di tengah proses mencapai 42%, terutama terhenti di tahap pemindaian wajah pencahayaan rendah dan unggah KTP. Simpulan yang paling didukung data tersebut adalah ...",
            [
                "Efisiensi biaya per transaksi aplikasi terhambat oleh kendala pengalaman pengguna dan keandalan deteksi verifikasi identitas di perangkat beragam.",
                "Nasabah bank daerah lebih memercayai transaksi tunai melalui kantor cabang fisik karena menganggap seluruh aplikasi perbankan digital rawan gangguan.",
                "Penurunan biaya pemrosesan sebesar 60% membuktikan bahwa bank daerah tidak lagi membutuhkan pegawai customer service di seluruh kantor cabang.",
                "Rasio pembatalan 42% terjadi akibat tarif administrasi bulanan rekening digital jauh lebih mahal dibanding tabungan reguler.",
                "Kualitas kamera seluruh ponsel nasabah di daerah tersebut tidak memenuhi standar minimal untuk menjalankan aplikasi keuangan modern.",
            ],
            0,
            "Data menunjuk titik friksi teknis spesifik (step pemindaian wajah kondisi cahaya rendah & unggah KTP) yang menghalangi realisasi potensi efisiensi layanan mandiri."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Di antara 10 kabupaten pada Provinsi Z, tiga kabupaten dengan anggaran kesehatan per kapita tertinggi mencatat angka kesakitan diare anak paling rendah (<4%). Namun, ketiga kabupaten tersebut juga merupakan kabupaten dengan cakupan akses air bersih perpipaan di atas 88%, sedangkan tujuh kabupaten lain memiliki cakupan air bersih di bawah 45%. Simpulan yang paling tepat adalah ...",
            [
                "Rendahnya diare anak berkaitan dengan tingginya air bersih yang kemungkinan ditopang anggaran daerah.",
                "Anggaran kesehatan per kapita yang besar tidak memiliki pengaruh apa pun apabila seluruh penduduk kabupaten belum bekerja di sektor perkotaan.",
                "Pembangunan rumah sakit rujukan bertingkat merupakan satu-satunya faktor yang mampu menekan kasus diare anak di bawah empat persen.",
                "Tujuh kabupaten dengan cakupan air bersih rendah dipastikan mengalokasikan nol persen anggaran daerahnya untuk pencegahan penyakit menular.",
                "Akses air bersih perpipaan di atas 88% otomatis menjamin nol kasus penyakit menular pada seluruh kelompok umur sepanjang tahun.",
            ],
            0,
            "Simpulan induktif yang hati-hati mengakui keterkaitan kuat kedua faktor terukur (air bersih >88% dan anggaran memadai) tanpa mengklaim secara ekstrem atau mengabaikan fakta komparatif."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Dalam program pelatihan pengkodean (coding) bagi pencari kerja, kelas pagi mencatat tingkat penyelesaian tugas 88%, sedangkan kelas malam hanya 54%. Data kehadiran memperlihatkan 70% peserta kelas malam adalah pekerja penuh waktu yang sering lembur, sementara 90% peserta kelas pagi adalah lulusan baru yang belum bekerja. Simpulan yang paling adil atas selisih capaian tersebut adalah ...",
            [
                "Selisih penyelesaian tugas mencerminkan keterbatasan waktu peserta kelas malam, bukan semata mutu ajar.",
                "Kualitas instruktur kelas malam jauh lebih rendah dibandingkan instruktur kelas pagi dalam menyampaikan materi pemrograman dasar.",
                "Pekerja penuh waktu sebaiknya dilarang mendaftar pelatihan pemrograman karena tingkat ketuntasan belajarnya selalu rendah.",
                "Materi pelatihan pemrograman hanya cocok dipelajari pada pagi hari saat kondisi jaringan internet di pusat pelatihan masih sepi.",
                "Lulusan baru yang belum bekerja memiliki kemampuan kognitif pemrograman jauh lebih tinggi daripada pekerja yang sudah berpengalaman.",
            ],
            0,
            "Profil peserta berbeda signifikan (pekerja lembur vs full-time job seeker), sehingga selisih penyelesaian tugas dijelaskan secara logis oleh beban waktu/kelelahan peserta, bukan serta-merta mutu dosen atau bakat."
        ),
        _tiuv(
            "Verbal - Penalaran Induktif",
            "Statistik kunjungan portal layanan data menunjukkan lonjakan 300% unduhan tabel kemiskinan dan ketenagakerjaan pada hari rilis berita resmi, tetapi 76% pengunjung keluar dari halaman tabel kurang dari 20 detik sebelum sempat memfilter indikator kecamatan. Sementara itu, infografis ringkas satu halaman di portal yang sama dibagikan ulang 12 kali lebih sering. Simpulan yang paling didukung perilaku pengguna tersebut adalah ...",
            [
                "Mayoritas pengunjung butuh ringkasan visual yang mudah dicerna sebelum masuk ke tabel rinci.",
                "Sebanyak 76% pengguna portal data tidak berminat mengetahui informasi kemiskinan dan ketenagakerjaan di tingkat kecamatan.",
                "Tabel rinci tingkat kecamatan sebaiknya dihapus seluruhnya dari portal resmi karena jarang diunduh oleh pengunjung awam.",
                "Lonjakan kunjungan 300% pada hari rilis disebabkan oleh kesalahan sistem penghitung lalu lintas peladen portal berita resmi.",
                "Penyediaan data dalam bentuk infografis menggantikan sepenuhnya kebutuhan peneliti dan pemda atas tabel mikro terperinci.",
            ],
            0,
            "Perilaku bounce cepat pada tabel kompleks (<20 detik) vs tingginya keterlibatan pada infografis menunjukkan perlunya desain berjenjang: visual ringkas sebagai pintu masuk menuju tabel rinci."
        ),
    ],
    "Verbal - Penalaran Analitis": [
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Delapan pejabat eselon—A, B, C, D, E, F, G, dan H—duduk mengelilingi meja rapat bundar berjarak sama menghadap ke pusat meja. Ketentuan tempat duduk:\n1. A duduk tepat berseberangan dengan E.\n2. C duduk tepat dua posisi searah jarum jam dari A, dan G duduk tepat di antara A dan C.\n3. D duduk tepat di antara C dan E.\n4. B duduk tepat di sebelah E dan F, sedangkan F duduk tepat di sebelah H.\n\nBerdasarkan ketentuan tersebut, siapakah yang duduk tepat berseberangan dengan H?",
            [
                "C, karena jaraknya terpaut tiga kursi searah jarum jam dari posisi H",
                "D, sehingga susunan melingkarnya menempatkan posisi D tepat berseberangan dengan H",
                "E, sebab E mengapit D dan B yang simetris terhadap garis tengah H",
                "F, karena F dan H membentuk pasangan sejajar di sisi kiri meja rapat",
                "G, sebab G menempati satu-satunya kursi yang terpisah tiga langkah dari A",
            ],
            1,
            "Tetapkan kursi 0..7 searah jarum jam. A=0 -> berseberangan E=4. Dari (2), C=2 dan G=1. Dari (3), D antara C(2) dan E(4) -> D=3. Sisa kursi 5, 6, 7 ditempati B, F, H; karena B bersebelahan dengan E(4), maka B=5, F=6, H=7. Kursi yang berseberangan dengan H(7) adalah (7+4) mod 8 = 3, yaitu D."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Sebuah balai diklat menjadwalkan 6 narasumber (P, Q, R, S, T, U) untuk mengisi 6 topik berbeda (Anggaran, Bahasa, Data, GIS, Hukum, Siber) secara tunggal dari Senin hingga Sabtu:\n1. R mengisi hari Senin dengan topik Anggaran.\n2. Q mengisi hari Rabu dengan topik Data.\n3. Topik Bahasa dijadwalkan lebih awal daripada topik Data.\n4. P tidak membawakan GIS maupun Data, dan jadwalnya tepat dua hari sebelum T.\n5. U membawakan materi Hukum yang berlangsung tepat sehari sebelum materi Siber.\n\nKombinasi narasumber dan topik pada hari Kamis serta Sabtu berturut-turut adalah ....",
            [
                "T (GIS) pada hari Kamis dan S (Siber) pada hari Sabtu",
                "U (Hukum) pada hari Kamis dan T (GIS) pada hari Sabtu",
                "P (Bahasa) pada hari Kamis dan S (Siber) pada hari Sabtu",
                "T (Siber) pada hari Kamis dan U (Hukum) pada hari Sabtu",
                "S (GIS) pada hari Kamis dan T (Bahasa) pada hari Sabtu",
            ],
            0,
            "Senin=R(Anggaran), Rabu=Q(Data). Karena Bahasa lebih awal dari Data, maka Selasa bertopik Bahasa. Karena P tepat dua hari sebelum T, satu-satunya pasangan hari tersisa yang berjarak 2 hari adalah Selasa-Kamis (sebab Senin-Rabu terisi R-Q dan Kamis-Sabtu menghalangi blok berurutan Hukum-Siber). Jadi Selasa=P(Bahasa), Kamis=T(GIS). Sisa Jumat-Sabtu untuk pasangan berurutan U(Hukum) lalu S(Siber)."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Tujuh peserta seleksi—A, B, C, D, E, F, dan G—memperoleh peringkat tunggal 1 (tertinggi) hingga 7 (terendah) tanpa nilai kembar:\n1. C menempati tepat satu peringkat di bawah A dan tepat satu peringkat di atas G.\n2. D selalu lebih rendah daripada sedikitnya dua peserta lain, namun lebih tinggi daripada sedikitnya tiga peserta lain.\n3. F berada di peringkat yang lebih baik daripada E, tetapi lebih buruk daripada D.\n4. B tidak bersebelahan peringkat dengan D.\n\nBerdasarkan informasi tersebut, pernyataan manakah yang PASTI SALAH?",
            [
                "A meraih peringkat ke-1 sekaligus memuncaki klasemen akhir seleksi",
                "G berada di peringkat ke-3 tepat di atas posisi D",
                "B memperoleh peringkat ke-4 tepat di antara G dan F",
                "F berada di peringkat ke-5 di atas posisi B dan E",
                "E berada di peringkat ke-7 sebagai peserta dengan skor terendah",
            ],
            2,
            "Syarat (2) membatasi D pada peringkat 3 atau 4. Jika D=3, syarat (3) menuntut F dan E berada di {4,5,6,7}; sementara blok berurutan A-C-G membutuhkan 3 kursi berturut-turut sehingga hanya bisa mengisi {4,5,6} atau {5,6,7}—keduanya tidak menyisakan cukup ruang di bawah D=3 sekaligus menjaga kelayakan semua syarat jika diuji. Satu-satunya posisi D yang konsisten penuh adalah D=4 (dengan blok A-C-G di {1,2,3}, dan {5,6,7} diisi F, B, E di mana F lebih baik dari E serta B tidak di 5). Jadi D=4, sehingga mustahil B menempati peringkat ke-4."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Sebuah gedung kementerian bertingkat enam (Lantai 1 hingga Lantai 6) menempatkan tepat satu unit per lantai: Arsip, Data, Hukum, Keuangan, Layanan, dan SDM.\n1. Unit Keuangan berada dua lantai di atas unit SDM.\n2. Unit Hukum berada tepat satu lantai di bawah unit Layanan.\n3. Unit Arsip berada di lantai yang lebih rendah daripada unit Hukum dan tidak bersebelahan lantai dengan unit Layanan maupun unit Data.\n4. Unit Data tidak berada di Lantai 1 maupun Lantai 6, serta berada lebih tinggi daripada unit Layanan.\n\nUnit manakah yang menempati Lantai 2 dan Lantai 5 secara berturut-turut?",
            [
                "Arsip di Lantai 2 dan Keuangan di Lantai 5 yang mengapit ruang layanan terpadu",
                "Hukum di Lantai 2 dan Data di Lantai 5 dalam susunan lantai vertikal terpadu",
                "Layanan di Lantai 2 dan SDM di Lantai 5 berdasarkan selisih dua tingkat kantor",
                "SDM di Lantai 2 dan Layanan di Lantai 5 agar posisi Data tetap di puncak",
                "Data di Lantai 2 dan Hukum di Lantai 5 sesuai urutan kebutuhan koordinasi teknis",
            ],
            1,
            "Keuangan = SDM + 2 dengan Layanan = Hukum + 1 serta Data > Layanan dan Data bukan Lantai 1 atau 6. Jika SDM=4, Keuangan=6, dan Data=5, maka sisa Lantai 1, 2, 3 diisi Arsip < Hukum < Layanan sehingga diperoleh Arsip=1, Hukum=2, Layanan=3. Arsip(1) tidak bersebelahan dengan Layanan(3) maupun Data(5). Susunan tunggal yang memenuhi seluruh syarat adalah Lantai 1..6: Arsip, Hukum, Layanan, SDM, Data, Keuangan. Maka Lantai 2 = Hukum dan Lantai 5 = Data."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Panitia pengawas seleksi beranggotakan 4 orang dipilih dari 3 auditor senior wanita (W1, W2, W3) dan 4 auditor muda pria (M1, M2, M3, M4), dengan kuota wajib 2 wanita dan 2 pria:\n1. W1 dan M4 tidak boleh masuk dalam tim yang sama.\n2. M1 dan M3 menolak ditempatkan dalam tim yang sama.\n3. W2 hanya bersedia bergabung apabila W3 juga terpilih, begitu pula sebaliknya.\n4. Jika W2 terpilih, maka M3 maupun M4 tidak dapat dipilih.\n5. Apabila W1 terpilih, maka M2 wajib ikut terpilih.\n\nKomposisi 4 anggota panitia yang PASTI terbentuk sesuai seluruh syarat di atas adalah ....",
            [
                "W1, W2, M1, dan M2 dengan komposisi dua senior dan dua auditor muda",
                "W1, W3, M2, dan M3 untuk memenuhi keseimbangan representasi tim",
                "M1, M2, W2, dan W3 karena W2-W3 berpasangan dan menyingkirkan M3-M4",
                "M2, M4, W1, dan W3 sesuai syarat keikutsertaan wajib anggota M2",
                "M1, M4, W2, dan W3 setelah menyingkirkan opsi penolakan tim internal",
            ],
            2,
            "Dari kuota 2 wanita dari {W1, W2, W3} dan syarat (3) bahwa W2 dan W3 wajib berpasangan jika hadir: opsi memilih W1 harus memasangkannya dengan tepat 1 wanita lain yang tidak mungkin W2/W3 karena W2 wajib membawa W3 (menjadikan 3 wanita). Oleh sebab itu, dua wanita terpilih PASTI W2 dan W3. Dari syarat (4), terpilihnya W2 melarang M3 dan M4, sehingga dari empat pria tersisa hanya M1 dan M2 yang memenuhi kuota 2 pria. Jadi susunan tunggalnya adalah M1, M2, W2, W3."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Enam loket layanan publik (A, B, C, D, E, F) ditata dalam dua baris sejajar yang saling berhadapan (baris Utara nomor 1–3 dari Barat ke Timur, berhadapan langsung dengan baris Selatan nomor 1–3 dari Barat ke Timur):\n1. Loket A berada di baris Utara tepat di antara loket C dan loket B.\n2. Loket D berada di ujung paling Barat (nomor 1) baris Selatan dan tepat berhadapan dengan loket C.\n3. Loket E berada di baris Selatan, tidak berhadapan dengan C dan bukan berada di ujung Timur.\n\nBerdasarkan denah loket tersebut, loket yang berada di ujung paling Timur (nomor 3) baris Utara dan baris Selatan berturut-turut adalah ....",
            [
                "Loket C di ujung Timur Utara dan Loket D di ujung Timur Selatan",
                "Loket A di ujung Timur Utara dan Loket E di ujung Timur Selatan",
                "Loket B di ujung Timur Utara dan Loket E di ujung Timur Selatan",
                "Loket B di ujung Timur Utara dan Loket F di ujung Timur Selatan",
                "Loket F di ujung Timur Utara dan Loket B di ujung Timur Selatan",
            ],
            3,
            "Dari (2), Selatan-1 = D dan Utara-1 = C. Dari (1), A di tengah Utara (Utara-2) di antara C(Utara-1) dan B, sehingga Utara-3 = B. Dari (3), E berada di Selatan bukan nomor 1 (sudah D) dan bukan ujung Timur (nomor 3), sehingga Selatan-2 = E. Tersisa loket F yang otomatis menempati Selatan-3 (ujung Timur Selatan). Jadi ujung Timur adalah B (Utara) dan F (Selatan)."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Tim inspeksi berencana mengunjungi enam kabupaten (Q, R, S, T, U, V) secara berurutan dari urutan ke-1 hingga ke-6:\n1. Kabupaten V wajib menjadi tujuan pertama.\n2. Kabupaten T dikunjungi tepat setelah Kabupaten S.\n3. Kabupaten Q dikunjungi lebih awal daripada Kabupaten S.\n4. Kabupaten U dikunjungi lebih akhir daripada Kabupaten T.\n5. Kabupaten R dijadwalkan sebagai kunjungan penutup terakhir (urutan ke-6).\n\nKabupaten manakah yang dikunjungi pada urutan ke-2 dan ke-4 berturut-turut?",
            [
                "Q (urutan ke-2) dan T (urutan ke-4)",
                "S (urutan ke-2) dan U (urutan ke-4)",
                "Q (urutan ke-2) dan U (urutan ke-4)",
                "T (urutan ke-2) dan S (urutan ke-4)",
                "S (urutan ke-2) dan T (urutan ke-4)",
            ],
            0,
            "Urutan ke-1 = V dan ke-6 = R. Tersisa posisi 2, 3, 4, 5 untuk Q, S, T, U. Karena T tepat setelah S (S-T), Q sebelum S (Q < S), dan U setelah T (T < U), rantai tunggalnya adalah Q(2) - S(3) - T(4) - U(5). Maka urutan ke-2 adalah Q dan ke-4 adalah T."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Lima peserta uji kompetensi (A, B, C, D, E) diperingkat tunggal 1 (terbaik) sampai 5 berdasarkan dua aspek: Nilai dan Kecepatan. Tidak ada peserta yang memiliki angka peringkat yang sama pada kedua aspek tersebut.\n1. Pada Nilai: D meraih peringkat ke-1; urutan peringkat memburuk berantai A lebih baik dari B dan B lebih baik dari C; sementara E lebih baik daripada B.\n2. Pada Kecepatan: C meraih peringkat ke-2; urutan kecepatan memburuk berantai E lebih cepat dari D, D lebih cepat dari A; serta B lebih cepat daripada A.\n\nPeserta yang menempati peringkat ke-5 pada aspek Nilai dan peringkat ke-5 pada aspek Kecepatan berturut-turut adalah ....",
            [
                "C pada aspek Nilai dan B pada aspek Kecepatan",
                "B pada aspek Nilai dan E pada aspek Kecepatan",
                "C pada aspek Nilai dan A pada aspek Kecepatan",
                "E pada aspek Nilai dan D pada aspek Kecepatan",
                "A pada aspek Nilai dan C pada aspek Kecepatan",
            ],
            2,
            "Pada Nilai, D=1, E < B < C, dan A < B < C sehingga tidak ada satu pun yang kalah dari C -> Nilai peringkat ke-5 adalah C. Pada Kecepatan, C=2, dan E < D < A serta B < A, sementara C tidak di posisi 5 (C=2), sehingga tidak ada yang lebih lambat dari A -> Kecepatan peringkat ke-5 adalah A (konsisten dengan larangan peringkat kembar karena A pada Nilai hanya mungkin di 2 atau 3, dan C pada Nilai=5 sementara Kecepatan=2)."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Jadwal piket posko 3 hari berturut-turut (Hari 1, Hari 2, Hari 3) masing-masing terbagi atas sesi Pagi dan sesi Sore untuk 6 petugas berbeda (F, G, H, J, K, L):\n1. G bertugas pada sesi Pagi Hari ke-1.\n2. L bertugas pada sesi Sore Hari ke-2, pada hari yang sama dengan F.\n3. H bertugas lebih awal daripada F, tetapi tidak pada hari yang sama dengan F.\n4. J bertugas tepat satu sesi sebelum K, dan keduanya dijadwalkan pada hari setelah Hari ke-2.\n\nPetugas manakah yang mengisi sesi Sore Hari ke-1 dan sesi Pagi Hari ke-3 secara berturut-turut?",
            [
                "H pada Sore Hari ke-1 dan J pada Pagi Hari ke-3",
                "F pada Sore Hari ke-1 dan K pada Pagi Hari ke-3",
                "H pada Sore Hari ke-1 dan K pada Pagi Hari ke-3",
                "J pada Sore Hari ke-1 dan H pada Pagi Hari ke-3",
                "F pada Sore Hari ke-1 dan J pada Pagi Hari ke-3",
            ],
            0,
            "Hari 1 Pagi = G. Hari 2 Sore = L, dan satu hari dengan F -> Hari 2 Pagi = F. Karena H lebih awal dari F dan tidak pada Hari ke-2 -> H = Hari 1 Sore. Sisa sesi Pagi dan Sore Hari ke-3 ditempati J tepat sebelum K -> Hari 3 Pagi = J, Hari 3 Sore = K."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Lima tim instansi (P, Q, R, S, T) mengikuti liga setengah kompetisi (setiap tim bertemu tepat satu kali: menang = 3 poin, seri = 1 poin, kalah = 0 poin):\n1. T menyapu bersih seluruh pertandingannya dengan kemenangan.\n2. P hanya kalah dari T dan hanya bermain imbang melawan Q.\n3. Q tidak pernah menang selain melawan S, tetapi mampu menahan imbang P dan R.\n4. R tidak pernah meraih satu pun kemenangan, dan sepanjang turnamen hanya terdapat dua hasil seri (keduanya melibatkan Q).\n\nBerdasarkan klasemen akhir poin, tim manakah yang menempati peringkat ke-4?",
            [
                "Tim Q karena hanya meraih satu kemenangan tunggal atas S",
                "Tim P karena poinnya tertahan oleh satu kekalahan dari tim T",
                "Tim R sebab berhasil menahan imbang salah satu tim papan atas",
                "Tim S yang mencatat total 3 poin dari satu kemenangan",
                "Tim T karena selisih golnya lebih kecil dibandingkan tim lain",
            ],
            3,
            "Setiap tim memainkan 4 laga. T menang semua = 12 poin. P kalah T(0), seri Q(1), menang R & S(6) = 7 poin. Q menang S(3), seri P & R(2), kalah T(0) = 5 poin. Karena hanya ada dua laga seri (P-Q dan Q-R), laga S vs R pasti memiliki pemenang; karena R tidak pernah menang, S menang atas R -> S = 3 poin (menang R; kalah T, P, Q) dan R = 1 poin (seri Q; kalah T, P, S). Peringkat akhir: T(12), P(7), Q(5), S(3), R(1). Peringkat ke-4 adalah S."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Enam modul pelatihan wajib (M1, M2, M3, M4, M5, M6) harus diselesaikan secara berurutan 1 hingga 6 dengan ketentuan prasyarat:\n1. M1 wajib diselesaikan lebih awal daripada M3, dan M3 harus diselesaikan di urutan ke-2.\n2. M5 wajib diselesaikan tepat setelah M3.\n3. M2 diselesaikan tepat sebelum M4.\n4. M6 diselesaikan setelah M5 tetapi sebelum M2.\n\nUrutan penyelesaian modul yang benar untuk posisi ke-4 dan ke-6 berturut-turut adalah ....",
            [
                "M5 di urutan ke-4 dan M2 di urutan ke-6",
                "M2 di urutan ke-4 dan M4 di urutan ke-6",
                "M6 di urutan ke-4 dan M4 di urutan ke-6",
                "M6 di urutan ke-4 dan M5 di urutan ke-6",
                "M3 di urutan ke-4 dan M4 di urutan ke-6",
            ],
            2,
            "M3 = urutan ke-2 dan M1 < M3 -> M1 = ke-1. M5 tepat setelah M3 -> M5 = ke-3. Karena M6 setelah M5(3) dan sebelum M2, serta M4 tepat setelah M2, maka sisa posisi 4, 5, 6 secara tunggal diisi M6(4), M2(5), M4(6). Urutan lengkap: M1, M3, M5, M6, M2, M4."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Tujuh pemohon layanan (A, B, C, D, E, F, G) berdiri dalam satu baris antrean nomor 1 (terdepan) hingga 7 (terbelakang):\n1. B berdiri di nomor 1, sedangkan G berdiri paling belakang (nomor 7).\n2. E berada tepat di tengah antrean (nomor 4).\n3. C dan D sama-sama berdiri di depan E, sedangkan A dan F sama-sama berada di belakang E.\n\nPernyataan manakah yang PASTI BENAR mengenai posisi A dan D?",
            [
                "A tepat di belakang E pada nomor 5 dan C tepat di belakang B pada nomor 2",
                "D berada di depan E (nomor 2 atau 3), sedangkan A di belakang E (nomor 5 atau 6)",
                "A berdiri tepat di depan F sehingga nomor urut F selalu tepat di belakang E",
                "D dan F terpisah tepat satu orang karena E selalu berada di tengah antara keduanya",
                "C berada di nomor 3 tepat di belakang A yang telah berpindah ke sisi depan",
            ],
            1,
            "Nomor 1=B, 4=E, 7=G. Karena C dan D keduanya di depan E(4), mereka hanya bisa mengisi {2,3}. Karena A dan F keduanya di belakang E(4), mereka hanya bisa mengisi {5,6}. Jadi D pasti di {2,3} (di depan E) dan A pasti di {5,6} (di belakang E)."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Tim audit akan memeriksa enam kantor cabang (J, K, L, M, N, O) secara berurutan ke-1 sampai ke-6:\n1. Kantor J diperiksa pertama kali.\n2. Kantor N diperiksa lebih awal daripada O, dan O diperiksa lebih awal daripada L.\n3. Kantor K diperiksa setelah L.\n\nApabila Kantor M ditetapkan sebagai penutup pemeriksaan pada urutan ke-6, maka kantor cabang yang diperiksa pada urutan ke-3 dan ke-5 berturut-turut adalah ....",
            [
                "O pada urutan ke-3 dan K pada urutan ke-5",
                "N pada urutan ke-3 dan L pada urutan ke-5",
                "L pada urutan ke-3 dan O pada urutan ke-5",
                "K pada urutan ke-3 dan N pada urutan ke-5",
                "O pada urutan ke-3 dan M pada urutan ke-5",
            ],
            0,
            "Dengan J=1 dan M=6, tersisa empat slot {2,3,4,5} untuk rantai wajib N < O < L < K. Oleh karena itu urutan lengkap tunggalnya adalah J(1), N(2), O(3), L(4), K(5), M(6). Jadi urutan ke-3 = O dan ke-5 = K."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Delapan anggota forum duduk pada dua baris saling berhadapan masing-masing 4 kursi dari Barat (nomor 1) ke Timur (nomor 4). Baris Utara diisi R, T, V, X; Baris Selatan diisi S, U, W, Y.\n1. R duduk di kursi paling Barat baris Utara (U1), tepat berhadapan dengan U (S1).\n2. X duduk di kursi paling Timur baris Utara (U4), tepat di sebelah T (U3).\n3. W duduk tepat berhadapan dengan V serta di sebelah Barat dari posisi Y.\n4. S duduk di kursi paling Timur baris Selatan (S4).\n\nPasangan yang duduk saling berhadapan di kursi nomor 2 dan kursi nomor 3 berturut-turut adalah ....",
            [
                "V-W di nomor 2 dan T-Y di nomor 3 yang mengapit posisi ujung",
                "T-W di nomor 2 dan V-Y di nomor 3 berdasarkan posisi Barat ke Timur",
                "V-Y di nomor 2 dan T-W di nomor 3 sesuai garis hadap dua baris",
                "R-U di nomor 2 dan X-S di nomor 3 dalam rotasi ruang rapat panel",
                "W-T di nomor 2 dan Y-V di nomor 3 setelah menggeser posisi awal S",
            ],
            0,
            "Baris Utara: U1=R, U3=T, U4=X -> sisa U2=V. Baris Selatan: S1=U, S4=S. Karena W tepat berhadapan dengan V(U2), maka S2=W, sehingga sisa S3=Y (konsisten W di sebelah Barat Y). Jadi nomor 2 berhadapan V-W dan nomor 3 berhadapan T-Y."
        ),
        _tiuv(
            "Verbal - Penalaran Analitis",
            "Lima tim proyek (Alpha, Beta, Gamma, Delta, Epsilon) harus didistribusikan ke dalam tepat 3 klaster kerja berbeda: Riset, Data, dan Audit (setiap klaster minimal terisi satu tim):\n1. Alpha dan Epsilon harus berada dalam klaster yang sama.\n2. Gamma dan Delta harus berada dalam klaster yang sama, namun berbeda klaster dengan Alpha.\n3. Beta tidak diperbolehkan masuk ke klaster Riset maupun klaster Data.\n4. Klaster Riset tidak boleh diisi oleh Gamma.\n\nPenempatan yang PASTI BENAR sesuai seluruh aturan tersebut adalah ....",
            [
                "Alpha & Epsilon di Data; Gamma & Delta di Audit; Beta di Riset",
                "Alpha & Beta di Riset; Gamma & Delta di Audit; Epsilon di Data",
                "Alpha & Epsilon di Riset; Gamma & Delta di Data; Beta di Audit",
                "Gamma & Beta di Audit; Alpha & Delta di Riset; Epsilon di Data",
                "Epsilon & Gamma di Riset; Alpha & Delta di Data; Beta di Audit",
            ],
            2,
            "Karena setiap klaster minimal memiliki 1 tim dan Beta dilarang di Riset maupun Data, maka Beta PASTI masuk klaster Audit. Tersisa dua pasang tim {Alpha, Epsilon} dan {Gamma, Delta} yang harus mengisi minimal klaster Riset dan Data agar keduanya tidak kosong. Karena Riset tidak boleh diisi Gamma (sehingga pasangan Gamma & Delta tidak di Riset), maka {Gamma, Delta} mengisi Data dan {Alpha, Epsilon} mengisi Riset."
        ),
    ],
}


HOTS_ARGUMEN_EXTRA = [
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Kebijakan satu data ASN menargetkan integrasi penuh basis data kepegawaian 514 pemda ke portal pusat dalam 12 bulan. Evaluasi kuartal II mencatat baru 18% pemda yang menyelesaikan pembersihan data, terutama karena ketiadaan format standar riwayat jabatan dan masih adanya entri ganda PNS daerah yang mutasi.\n\nManakah langkah evaluasi yang PALING TEPAT untuk menguji apakah hambatan utama terletak pada format standar dan entri ganda?",
        [
            "Membandingkan kecepatan integrasi pemda yang sudah menerapkan skema baku dan pembersihan entri ganda dengan pemda yang belum melakukannya",
            "Menghitung ulang persentase pemda yang terhubung ke jaringan serat optik nasional tanpa memeriksa kualitas struktur baris data pegawai",
            "Mengeluarkan surat teguran administratif serentak kepada seluruh kepala BKD pemda yang capaian integrasinya masih di bawah target triwulanan",
            "Mengganti seluruh perangkat keras peladen pusat dengan kapasitas komputasi lebih tinggi meskipun format unggahan daerah belum seragam",
            "Menghapus kewajiban pelaporan riwayat jabatan dari portal pusat agar seluruh pemda dapat menaikkan angka serapan unggahan secara instan",
        ],
        0,
        "Untuk menguji klaim bahwa hambatan utama adalah skema baku dan entri ganda, diperlukan perbandingan terkontrol antara kelompok pemda yang sudah menyelesaikan kedua prasyarat teknis tersebut dengan kelompok yang belum, sehingga efek variabel lain seperti kapasitas perangkat tidak mengaburkan sebab utama."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Sebuah kajian internal menemukan bahwa unit kerja dengan tingkat rotasi pegawai tinggi memiliki tingkat pelanggaran SOP 40% lebih rendah dibandingkan unit kerja yang personelnya bertahan di jabatan yang sama lebih dari 7 tahun. Peneliti menyimpulkan bahwa rotasi berkala memperkuat kepatuhan terhadap SOP.\n\nAsumsi tersembunyi manakah yang PALING RENTAN mematahkan kesimpulan kausal peneliti tersebut?",
        [
            "Unit kerja ber-rotasi tinggi umumnya justru berada di unit layanan berisiko rendah yang memang sejak awal sedikit memiliki potensi pelanggaran",
            "Beberapa pegawai senior yang telah bekerja di atas tujuh tahun ternyata memiliki nilai kinerja individu tinggi di luar aspek kepatuhan SOP",
            "Proses serah terima jabatan saat rotasi membutuhkan masa adaptasi administratif selama dua minggu di hampir setiap kantor instansi",
            "Sistem pemantauan SOP berbasis elektronik baru mulai diterapkan pada tiga tahun terakhir di kantor pusat maupun kantor perwakilan",
            "Pegawai baru yang masuk lewat mekanisme mutasi rata-rata telah mengikuti pelatihan etika profesi dasar ketika masih menjadi CPNS",
        ],
        0,
        "Kesalahan klasik korelasi vs kausalitas: jika unit ber-rotasi tinggi kebetulan merupakan unit dengan kompleksitas risiko kecil sejak awal (confounding factor / bias seleksi), maka rendahnya pelanggaran bukan disebabkan oleh rotasi, melainkan oleh karakteristik beban tugas unit tersebut."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Wacana publik mengusulkan penggantian seluruh layanan tatap muka perizinan usaha menjadi aplikasi swadaya daring untuk memberantas pungutan liar. Namun, survei UMKM di tiga provinsi menunjukkan 58% pelaku usaha mikro tetap menggunakan jasa perantara berbayar karena bingung mengisi formulir klasifikasi baku lapangan usaha (KBLI) daring.\n\nSimpulan evaluasi kebijakan manakah yang PALING DIDUKUNG oleh kedua data tersebut?",
        [
            "Digitalisasi semata tidak meniadakan perantara selama bahasa formulir daring belum disederhanakan",
            "Seluruh aplikasi perizinan daring sebaiknya ditutup kembali agar pelaku UMKM dapat mengurus izin langsung melalui loket kecamatan terdekat",
            "Pelaku usaha mikro di ketiga provinsi tersebut terbukti menolak menggunakan teknologi ponsel pintar karena alasan budaya usaha tradisional",
            "Pungutan liar di loket fisik akan hilang sepenuhnya pada bulan pertama setelah peraturan penghentian layanan tatap muka mulai diberlakukan",
            "Jasa perantara berbayar merupakan solusi resmi yang disiapkan pemerintah daerah untuk menggantikan petugas meja informasi perizinan usaha",
        ],
        0,
        "Data survei memperlihatkan bahwa meskipun layanan sudah daring, 58% pengguna tetap bergantung pada perantara berbayar akibat kebingungan istilah KBLI. Ini langsung mendukung kesimpulan bahwa otomatisasi tanpa penyederhanaan antarmuka/pendampingan tidak meniadakan praktik perantara."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Setelah sistem presensi biometrik wajah dipasang pada Januari, rata-rata keterlambatan pegawai turun dari 14 menit menjadi 2 menit. Namun pada bulan April, catatan capaian output bulanan per pegawai justru tidak berubah dibandingkan tahun sebelumnya.\n\nPenjelasan yang PALING LOGIS untuk menjembatani penurunan keterlambatan dan stagnannya capaian output adalah ....",
        [
            "Ketepatan hadir pagi belum disertai perbaikan distribusi kerja dan target harian pegawai",
            "Mesin pemindai biometrik wajah di lobi gedung mengalami gangguan pembacaan sidik jari ketika jam pulang sore di hari Jumat",
            "Pegawai yang datang tepat waktu cenderung memanfaatkan 15 menit pertama di kantor untuk berolahraga ringan sebelum menyalakan komputer kerja",
            "Kenaikan tunjangan kinerja tahunan baru dibayarkan oleh bagian keuangan setelah evaluasi laporan triwulan pertama resmi ditandatangani",
            "Jumlah hari libur nasional pada bulan April tahun berjalan lebih banyak dua hari dibandingkan rata-rata bulan Januari hingga Maret",
        ],
        0,
        "Ketepatan jam datang hanya mengukur kehadiran fisik (input waktu), bukan produktivitas (output). Penjelasan yang paling logis adalah adanya hambatan proses kerja internal seperti rapat tidak efisien atau alokasi tugas yang belum membaik."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Kepala biro menyatakan bahwa pengadaan laptop seragam bagi seluruh analis akan meningkatkan kecepatan penyusunan naskah kebijakan sebesar 35%. Untuk menguji efektivitas investasi tersebut secara objektif pada triwulan awal, indikator perbandingan manakah yang PALING TEPAT dipakai?",
        [
            "Membandingkan durasi naskah antara analis ber-laptop baru dan kelompok lama pada naskah setara",
            "Menghitung jumlah total unit laptop yang telah didistribusikan dan ditandatangani berita acara serah terimanya oleh masing-masing kepala bagian",
            "Mewawancarai staf bagian pengadaan mengenai tingkat kepuasan mereka terhadap kecepatan pengiriman vendor pemenang tender elektronik",
            "Membandingkan total anggaran belanja modal komputer tahun berjalan terhadap pagu anggaran operasional biro pada tahun anggaran sebelumnya",
            "Mencatat rata-rata waktu menyalakan perangkat hingga layar beranda terbuka di meja kerja seluruh analis setiap pagi hari kerja",
        ],
        0,
        "Pengujian dampak kebijakan menuntut kelompok kontrol/pembanding yang setara (menggunakan tugas sejenis) dan mengukur metrik outcome yang langsung diklaim (waktu penyusunan naskah kebijakan), bukan sekadar output serapan pengadaan atau booting time."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Sebuah kota menerapkan tarif parkir progresif tiga kali lipat di kawasan pusat bisnis dengan tujuan mengurangi kemacetan akibat kendaraan pribadi. Enam bulan kemudian, kepadatan lalu lintas di kawasan tersebut ternyata tidak berkurang, sementara okupansi gedung parkir resmi justru anjlok 45%.\n\nApakah fenomena pengganggu yang PALING MUNGKIN menyebabkan tujuan kebijakan tersebut gagal tercapai?",
        [
            "Pengendara beralih memarkirkan kendaraannya di bahu jalan liar atau gang sekitar pusat bisnis yang luput dari penindakan petugas pengawas",
            "Perusahaan bus kota menambah armada listrik berkapasitas besar di jalur lingkar luar yang tidak bersinggungan dengan kawasan pusat bisnis",
            "Tarif pajak kendaraan bermotor tahunan di tingkat provinsi tetap dihitung berdasarkan nilai jual kendaraan bermotor sebelum kebijakan parkir",
            "Jam buka gedung perkantoran di kawasan pusat bisnis diseragamkan menjadi pukul 08.00 waktu setempat pada hari kerja Senin hingga Jumat",
            "Petugas pengelola gedung parkir resmi mengganti karcis kertas menjadi kartu uang elektronik agar proses pembayaran di gerbang keluar lebih cepat",
        ],
        0,
        "Turunnya okupansi parkir resmi hingga 45% sementara lalu lintas di kawasan sama tetap padat mengindikasikan jumlah mobil yang masuk tidak berkurang, melainkan berpindah tempat parkir ke area parkir liar/bahu jalan yang belum ditertibkan—yang malah makin mempersempit ruas jalan."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Semua proyek infrastruktur strategis yang mengalami keterlambatan pencairan dana di triwulan I menunjukkan deviasi fisik di atas 12% pada akhir semester I. Proyek X menunjukkan deviasi fisik sebesar 15% pada akhir semester I.\n\nPernyataan evaluasi yang PALING TEPAT terhadap argumen jika disimpulkan bahwa 'Proyek X pasti mengalami keterlambatan pencairan dana di triwulan I' adalah ....",
        [
            "Kesimpulan tidak sah karena terlambat cair hanyalah kondisi cukup, bukan penyebab tunggal deviasi",
            "Kesimpulan tersebut sah secara mutlak sebab angka 15% melampaui batas ambang deviasi fisik 12% yang ditetapkan pada awal proyek",
            "Kesimpulan tersebut salah hanya jika Proyek X sudah melampaui masa pemeliharaan konstruksi sebelum akhir triwulan pertama berjalan",
            "Argumen menjadi benar secara otomatis apabila seluruh tenaga pengawas lapangan proyek tersebut berstatus pegawai kontrak tahunan",
            "Deviasi fisik sebesar 15% membuktikan bahwa kualitas bahan bangunan Proyek X tidak memenuhi standar nasional beton bertulang",
        ],
        0,
        "Secara logika formal: 'Jika P (terlambat cair) maka Q (deviasi > 12%)' tidak berarti 'Jika Q maka P' (kesesatan affirming the consequent). Deviasi 15% bisa saja disebabkan faktor cuaca ekstrem, sengketa lahan, atau kelangkaan material."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Laporan tahunan menyebutkan jumlah aduan masyarakat ke kanal pengawasan internal naik 65% dibandingkan tahun lalu. Seorang pengamat menyimpulkan kinerja pelayanan publik instansi tersebut memburuk secara drastis.\n\nInformasi tambahan manakah yang paling kuat MELEMAHKAN simpulan pengamat tersebut?",
        [
            "Pada tahun berjalan instansi memperluas akses pelaporan lewat aplikasi anonim satu-klik dan gencar menyosialisasikannya kepada seluruh pemohon layanan",
            "Persentase aduan yang ditindaklanjuti dan diselesaikan dalam kurun waktu maksimal lima hari kerja turun sedikit dibandingkan tahun sebelumnya",
            "Sebagian besar aduan yang masuk pada tahun berjalan berkaitan dengan lambatnya penerbitan dokumen fisik di kantor layanan cabang terpencil",
            "Anggaran operasional unit pengawasan internal pada tahun berjalan disesuaikan untuk membiayai pemeliharaan jaringan pusat data pengaduan",
            "Jumlah total kunjungan pemohon layanan tatap muka pada tahun ini sama persis dengan rata-rata kunjungan pemohon layanan selama tiga tahun terakhir",
        ],
        0,
        "Kenaikan jumlah aduan yang tercatat tidak otomatis menandakan kualitas layanan memburuk bila terjadi peningkatan drastis kemudahan pelaporan (deteksi/reporting rate naik akibat kanal baru yang jauh lebih mudah diakses masyarakat)."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Dalam rapat penyusunan pedoman seleksi beasiswa, terdapat dua usulan: (1) memberikan bobot 70% pada nilai ujian akademik, atau (2) mewajibkan syarat minimum esai kontribusi daerah dengan bobot wawancara 50%. Data alumni lima tahun terakhir menunjukkan pendaftar dari daerah tertinggal dengan nilai akademik rata-rata justru memiliki tingkat retensi pengabdian di daerah 3x lebih tinggi daripada peraih nilai ujian tertinggi.\n\nBerdasarkan data alumni tersebut, manakah arah kebijakan seleksi yang PALING RASIONAL jika tujuan utama program adalah menjaga ketersediaan tenaga ahli di daerah tertinggal?",
        [
            "Mengombinasikan ambang batas kelayakan akademik yang realistis dengan bobot signifikan pada rekam jejak komitmen pengabdian daerah",
            "Menghapus seluruh komponen ujian tertulis akademik agar seratus persen kuota beasiswa otomatis diisi oleh pendaftar berdomisili daerah tertinggal",
            "Menetapkan bobot 90% pada nilai ujian akademik murni sambil memendekkan masa kontrak wajib kembali ke daerah menjadi satu semester",
            "Mengganti sistem wawancara dengan pemeringkatan tunggal berdasarkan peringkat akreditasi perguruan tinggi asal pendaftar secara nasional",
            "Membatasi beasiswa hanya untuk pelamar yang berdomisili di ibu kota provinsi namun bersedia menandatangani surat pernyataan mutasi sementara",
        ],
        0,
        "Karena tujuan utama program adalah retensi tenaga ahli di daerah tertinggal—dan data membuktikan komitmen daerah + latar belakang lokal memprediksi retensi 3x lebih tinggi—kebijakan optimal menyeimbangkan standar kelayakan akademik minimum dengan pembobotan kuat pada komitmen pengabdian."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Pemerintah daerah mewajibkan seluruh restoran memajang stiker indeks kepatuhan pajak di pintu masuk. Tiga bulan berselang, setoran pajak restoran naik 24%, namun jumlah restoran yang memilih pindah ke sistem pesan-antar murni (tanpa ruang makan) ikut meningkat.\n\nManakah kesimpulan berimbang yang PALING TEPAT atas temuan awal tersebut?",
        [
            "Stiker pajak mendongkrak penerimaan sekaligus mendorong sebagian usaha beralih ke pesan-antar murni",
            "Kenaikan setoran pajak sebesar 24% membuktikan bahwa seluruh pemilik restoran di daerah tersebut telah memiliki kesadaran pajak sukarela tanpa pengawasan",
            "Seluruh restoran berruang makan dipastikan akan tutup permanen dalam enam bulan akibat tingginya biaya pencetakan stiker kepatuhan dari dinas pajak",
            "Peralihan restoran ke sistem pesan-antar murni merupakan strategi pemasaran musiman yang sama sekali tidak berkaitan dengan kebijakan pajak daerah",
            "Dinas pendapatan daerah harus segera mencabut aturan pemasangan stiker agar tidak ada lagi pelaku usaha kuliner yang memanfaatkan layanan pesan-antar",
        ],
        0,
        "Fakta menampilkan dua efek nyata secara simultan: kenaikan setoran pajak (+24%) dan pergeseran model usaha menghindari ruang makan fisik yang wajib tempel stiker. Kesimpulan paling berimbang merangkum kedua dampak insentif tersebut."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Sebuah aplikasi pelatihan daring mengklaim tingkat kelulusan pesertanya mencapai 92% dan jauh mengungguli pelatihan klasikal (64%). Namun, laporan teknis mencatat bahwa aplikasi tersebut menghitung tingkat kelulusan hanya dari peserta yang mengikuti ujian akhir, sementara 55% pendaftar awal mengundurkan diri sebelum ujian.\n\nKelemahan metodologis utama pada klaim aplikasi daring tersebut adalah ....",
        [
            "Bias penyintas (survivorship bias) karena mengabaikan separuh lebih pendaftar yang gugur di tengah jalan",
            "Jumlah soal ujian akhir pada pelatihan klasikal berisi materi hafalan pasal yang tidak diujikan lagi dalam kurikulum pelatihan daring",
            "Peserta pelatihan daring mengakses materi video melalui jaringan seluler sehingga mengalami perbedaan resolusi tampilan antarmuka",
            "Durasi masa pelatihan klasikal berlangsung lima hari kerja penuh sedangkan pelatihan daring dibuka fleksibel selama dua pekan",
            "Instruktur pelatihan klasikal melakukan penilaian sikap di dalam kelas selain memeriksa lembar jawaban pilihan ganda akhir pelatihan",
        ],
        0,
        "Jika 55% peserta drop-out sebelum ujian akhir dikecualikan dari penyebut, rasio kelulusan 92% hanya mengukur mereka yang bertahan (survivor). Jika dihitung dari pendaftar awal (45% × 92% ≈ 41,4%), angka kelulusan riil justru lebih rendah dari kelas klasikal (64%)."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Dua kecamatan bertetangga, Utara dan Selatan, menerima dana stimulan UMKM dengan besaran per unit usaha yang sama persis. Setahun kemudian, omzet UMKM Kecamatan Utara tumbuh 28% sedangkan Selatan hanya 9%. Diketahui Kecamatan Utara mewajibkan penerima dana mengikuti klinik pembukuan dan akses pasar lokal bulanan, sementara Selatan menyalurkan dana tanpa pendampingan.\n\nSaran kebijakan tindak lanjut yang PALING DIDUKUNG oleh perbandingan tersebut adalah ....",
        [
            "Mengintegrasikan modul pendampingan pembukuan dan akses pasar ke dalam syarat penyaluran dana stimulan di Kecamatan Selatan dan kecamatan lain",
            "Menghentikan sepenuhnya pemberian modal usaha di Kecamatan Selatan karena pelakunya dinilai tidak memiliki bakat mengelola omzet usaha mikro",
            "Melipatgandakan nominal tunai bantuan per UMKM di Kecamatan Selatan tanpa mengubah skema penyaluran guna menambal selisih pertumbuhan",
            "Mewajibkan seluruh UMKM Kecamatan Selatan memindahkan lokasi berjualannya ke wilayah Kecamatan Utara agar menerima dampak pasar lokal",
            "Menyerahkan pengelolaan klinik pembukuan Kecamatan Utara kepada pihak perbankan swasta supaya anggaran daerah dapat dipakai untuk pembangunan fisik",
        ],
        0,
        "Kedua kecamatan bertetangga menerima modal identik; pembeda kebijakan utama adalah komponen wajib klinik pembukuan & akses pasar. Tindak lanjut berbasis bukti paling rasional adalah mereplikasi komponen pendampingan tersebut."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Hasil audit menunjukkan dua unit layanan publik sama-sama memenuhi target indeks kepuasan masyarakat (nilai > 85). Unit X mencapai skor 89 melalui survei di loket tepat setelah pemohon selesai dilayani oleh petugas yang mendampingi pengisian kuesioner; Unit Y mencapai skor 86 melalui tautan survei anonim yang dikirimkan via SMS tiga hari setelah layanan selesai.\n\nPenilaian kualitas data evaluasi manakah yang PALING TEPAT terhadap perbandingan skor kedua unit tersebut?",
        [
            "Skor Unit X rentan bias tekanan sosial di depan petugas sehingga unggul 3 poin belum tentu lebih baik",
            "Unit X terbukti memberikan layanan yang secara objektif jauh lebih cepat dan ramah dibandingkan Unit Y karena nilai indeks akhirnya unggul 3 poin",
            "Metode SMS tiga hari pasca-layanan pada Unit Y tidak sah digunakan karena pemohon layanan publik dipastikan sudah melupakan seluruh pengalamannya",
            "Kedua metode survei memiliki tingkat objektivitas yang identik sehingga pimpinan cukup memeringkat unit secara langsung dari nilai akhir 89 vs 86",
            "Unit Y wajib diberikan sanksi penurunan tunjangan kinerja karena skornya tertinggal di bawah rata-rata pencapaian standar maksimal nasional",
        ],
        0,
        "Pengisian kuesioner langsung di depan petugas pendamping memicu social desirability bias / courtesy bias sehingga skor Unit X cenderung terkatrol artifisial dibandingkan survei anonim tertunda milik Unit Y."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Kebijakan bekerja dari rumah (WFH) penuh dua hari sepekan diusulkan untuk menghemat biaya listrik kantor sebesar Rp1,2 miliar per tahun. Bagian keuangan memperingatkan bahwa pengurangan jam penggunaan gedung kantor justru menaikkan biaya subsidi paket data pegawai sebesar Rp950 juta dan memicu perlambatan koordinasi proyek lintas bidang bernilai Rp3 miliar.\n\nManakah kerangka analisis biaya-manfaat yang PALING TEPAT untuk memutuskan usulan kebijakan tersebut?",
        [
            "Menghitung manfaat bersih dengan membandingkan penghematan listrik terhadap tambahan biaya subsidi data serta estimasi nilai kerugian akibat keterlambatan proyek",
            "Menyetujui usulan WFH segera karena nominal penghematan tagihan listrik Rp1,2 miliar secara angka bruto lebih besar daripada subsidi data Rp950 juta",
            "Menolak usulan WFH tanpa analisis lanjutan karena angka risiko keterlambatan proyek lintas bidang lebih besar dibandingkan pagu anggaran listrik",
            "Menghapus seluruh anggaran subsidi paket data pegawai terlebih dahulu agar nilai penghematan bruto tagihan listrik tetap utuh Rp1,2 miliar",
            "Memindahkan seluruh kegiatan rapat lintas bidang ke akhir pekan tanpa biaya lembur supaya penggunaan pendingin ruangan gedung tetap hemat",
        ],
        0,
        "Analisis biaya-manfaat kebijakan harus memperhitungkan biaya langsung tambahan (Rp950 juta) DAN biaya tidak langsung/eksternalitas (potensi perlambatan proyek atau mitigasi koordinasinya), bukan membandingkan penghematan bruto secara parsial."
    ),
    _tiuv(
        "Verbal - Penalaran Induktif",
        "Penelitian kesehatan kerja menemukan bahwa instansi yang menerapkan waktu istirahat peregangan wajib selama 10 menit setiap dua jam mencatat penurunan keluhan nyeri punggung pegawai sebesar 32% tanpa mengurangi total dokumen yang diselesaikan setiap hari.\n\nManakah kesimpulan yang PALING TERUKUR dan sah ditarik dari temuan penelitian tersebut?",
        [
            "Penerapan jeda peregangan singkat berkala dapat menekan keluhan fisik pegawai tanpa harus mengorbankan volume penyelesaian tugas harian",
            "Seluruh jenis penyakit kronis pegawai perkantoran dapat disembuhkan total hanya dengan melakukan senam peregangan sepuluh menit setiap pagi",
            "Pegawai yang tidak mengikuti program peregangan dipastikan memproduksi dokumen lebih sedikit daripada rekan kerja yang aktif berolahraga berat",
            "Waktu kerja harian standar aparatur sipil negara sebaiknya dipangkas dua jam agar tingkat keluhan kesehatan kerja turun menjadi nol persen",
            "Instansi yang tidak memiliki anggaran pengadaan kursi kerja ergonomis tidak akan pernah mampu menjaga target penyelesaian dokumen tahunan",
        ],
        0,
        "Kesimpulan terukur tepat membatasi klaim sesuai data: jeda 10 menit per 2 jam menurunkan keluhan nyeri punggung (-32%) sementara output dokumen harian tidak turun. Pilihan lain melakukan overclaim atau membicarakan hal di luar ruang lingkup bukti."
    ),
]

