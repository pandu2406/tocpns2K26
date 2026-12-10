"""Bank soal HOTS TKP SKD CPNS 2026 (90 butir dilema etika & prioritas BerAKHLAK, 15 per aspek).

Setiap butir memiliki 5 opsi yang seluruhnya terdengar santun dan rasional, sehingga peserta
harus menimbang skala prioritas nilai inti ASN (bukan menebak opsi yang paling panjang
atau menghindari opsi kasar). Kunci (skor 5) terdistribusi merata pada A..E.
"""

from typing import Dict, List


_KEY_ORDERS = [
    (5, 4, 3, 2, 1),  # A=5
    (4, 5, 2, 3, 1),  # B=5
    (3, 4, 5, 1, 2),  # C=5
    (2, 3, 4, 5, 1),  # D=5
    (4, 2, 3, 1, 5),  # E=5
    (5, 3, 4, 1, 2),  # A=5
    (3, 5, 4, 2, 1),  # B=5
    (4, 2, 5, 3, 1),  # C=5
    (1, 4, 3, 5, 2),  # D=5
    (3, 4, 2, 1, 5),  # E=5
]
_ORDER_CURSOR = 0


def _tkp(
    kategori: str,
    soal: str,
    ranked_opts: List[str],  # [skor5, skor4, skor3, skor2, skor1]
    pembahasan: str,
) -> Dict:
    """Bentuk 1 item TKP tervalidasi dari daftar opsi terurut [5, 4, 3, 2, 1]."""
    global _ORDER_CURSOR
    perm = _KEY_ORDERS[_ORDER_CURSOR % len(_KEY_ORDERS)]
    _ORDER_CURSOR += 1
    labels = ["A", "B", "C", "D", "E"]
    opsi = {}
    skor = {}
    kunci = "A"
    for idx, sc in enumerate(perm):
        lbl = labels[idx]
        opsi[lbl] = ranked_opts[5 - sc]
        skor[lbl] = sc
        if sc == 5:
            kunci = lbl
    return {
        "subtest": "TKP",
        "kategori": kategori,
        "soal": soal,
        "svg": None,
        "opsi": opsi,
        "kunci": kunci,
        "skor": skor,
        "pembahasan": pembahasan,
    }


HOTS_TKP_BANK: Dict[str, List[Dict]] = {
    "Pelayanan Publik": [
        _tkp(
            "Pelayanan Publik",
            "Seorang lansia difabel datang pukul 15.40 menjelang penutupan loket untuk mengurus surat keterangan mendesak bagi pengobatan besok pagi, namun berkas fotokopi KTP-nya buram dan loket verifikasi sudah mulai merekap laporan harian.",
            [
                "Memverifikasi keaslian via NIK di sistem kependudukan resmi, mencetakkan salinan terbaca, serta menuntaskan layanan hari itu sesuai SOP kelompok rentan",
                "Tetap menerima berkasnya sambil mempercepat pengecekan data di komputer agar ia tidak perlu kembali esok pagi sebelum jadwal rumah sakitnya",
                "Memberikan formulir prioritas kelompok rentan dan mengarahkan ke petugas piket jaga agar berkas diproses paling awal besok pukul 07.30",
                "Menjelaskan dengan ramah mengenai standar kejelasan fotokopi berkas sehingga pemohon dapat memperbaikinya di gerai terdekat terlebih dahulu",
                "Menyarankan keluarga yang mendampingi untuk mengunggah ulang pindaian KTP beresolusi tinggi melalui aplikasi layanan daring dari rumah",
            ],
            "Pelayanan Publik HOTS menuntut responsivitas, empati bagi kelompok rentan, akuntabilitas SOP (verifikasi digital resmi), dan penyelesaian tuntas hari itu tanpa mengabaikan aturan."
        ),
        _tkp(
            "Pelayanan Publik",
            "Sistem antrean daring di unit pelayanan mengalami gangguan sinkronisasi selama 40 menit sehingga puluhan pemohon yang datang sesuai jadwal di aplikasi marah karena pemohon walk-in telanjur dipanggil lebih dulu.",
            [
                "Meminta maaf secara terbuka di ruang tunggu, segera memetakan ulang pemohon daring sesuai jam pesanannya sambil membuka loket darurat bersama tim TI",
                "Menenangkan warga dengan menjelaskan gangguan teknis aplikasi serta membagi panggilan secara bergantian satu daring satu walk-in sementara waktu",
                "Mencatat seluruh nama pemohon daring yang terlewat di buku bantu manual lalu menyerahkan daftarnya kepada koordinator loket agar ditangani",
                "Memasang pengumuman resmi di papan informasi mengenai kendala sinkronisasi server pusat dan mengimbau warga menunggu perbaikan dari teknisi",
                "Melayani pemohon di meja dulu agar alur antrean tidak makin kacau",
            ],
            "Skor 5 menggabungkan akuntabilitas komunikasi publik, pemulihan hak prioritas pemohon daring (keadilan jadwal), dan koordinasi mitigasi teknis."
        ),
        _tkp(
            "Pelayanan Publik",
            "Anda mendapati syarat lampiran baru pada portal perizinan belum tercantum di brosur cetak meja informasi, menyebabkan lima pemohon dari luar kota tertolak verifikasi berkasnya dalam satu pagi.",
            [
                "Memeriksa alternatif sah aturan transisi, memproses yang lengkap, lalu memperbarui info loket ke atasan",
                "Membantu kelima pemohon menyusun berkas kekurangannya secara cepat di meja pendampingan agar tetap bisa masuk antrean hari yang sama",
                "Menghubungi pembuat kebijakan peraturan internal untuk menanyakan apakah pemohon hari tersebut masih dapat diberikan dispensasi kelonggaran batas waktu",
                "Meminta maaf atas perbedaan informasi brosur cetak dengan portal daring serta menandai bagian syarat terbaru dengan stabilo pada contoh formulir",
                "Mengarahkan mereka mengunduh daftar syarat baru di situs resmi kementerian",
            ],
            "Pelayan publik profesional bertanggung jawab atas kesenjangan informasi institusi dengan mencari solusi sah bagi korban disinformasi sekaligus memperbaiki sumber kesalahan."
        ),
        _tkp(
            "Pelayanan Publik",
            "Seorang warga memaksa agar permohonannya dipercepat dengan menawari Anda bingkisan oleh-oleh daerah bernilai sedang karena merasa rumahnya sangat jauh dan sudah menghabiskan biaya perjalanan.",
            [
                "Menolak halus bingkisan, memproses sesuai antrean, dan menginfokan lacak progres daring agar tidak bolak-balik",
                "Mengembalikan bingkisan secara santun dengan menjelaskan larangan gratifikasi dan memastikan berkasnya langsung dicek kelengkapannya supaya tidak ada revisi susulan",
                "Menolak penerimaan barang dan mengarahkan warga tersebut ke loket konsultasi khusus pemohon luar wilayah untuk mendapatkan penjelasan estimasi selesai",
                "Menjelaskan bahwa pelayanan instansi sudah bebas biaya dan transparan sehingga warga cukup menunggu pemberitahuan SMS status berkas",
                "Menitipkan bingkisan tersebut ke bagian pengaduan kepatuhan internal sambil tetap melanjutkan pemeriksaan berkas pemohon pada urutan berikutnya",
            ],
            "Skor 5 menolak gratifikasi secara bermartabat sekaligus memberi solusi konkret (pelacakan daring) atas kebutuhan sebenarnya warga (menghemat perjalanan ulang)."
        ),
        _tkp(
            "Pelayanan Publik",
            "Rekanan vendor pengembang mengundang unit Anda berdiskusi soal antarmuka formulir keluhan masyarakat yang sering dikeluhkan rumit, namun jadwal peluncuran versi revisi tinggal lima hari lagi.",
            [
                "Menghimpun log 10 keluhan tersering untuk uji cepat bersama vendor sebelum rilis",
                "Mengusulkan penyederhanaan kolom isian wajib dan penambahan contoh pengisian otomatis supaya pemohon awam lebih mudah menuntaskan laporan",
                "Meninjau draf tampilan antarmuka baru dari sudut pandang pengguna awam dan mengirimkan catatan tertulis daftar perbaikan prioritas kepada tim TI",
                "Meminta vendor menunda peluncuran selama dua pekan agar instansi dapat melaksanakan jajak pendapat terbuka kepada para pengguna layanan terlebih dahulu",
                "Menyetujui rancangan vendor sambil menyiapkan panduan PDF bagi warga bingung",
            ],
            "Berorientasi pelayanan berbasis bukti (data keluhan aktual) dan kolaboratif mengejar tenggat krusial mencerminkan skor tertinggi."
        ),
        _tkp(
            "Pelayanan Publik",
            "Saat Anda bertugas di loket pengaduan, seorang warga yang pendengarannya kurang tajam salah paham terhadap penjelasan rekan Anda dan mulai berteriak karena mengira permohonannya ditolak permanen.",
            [
                "Mengajak warga ke ruang tenang lalu menuliskan status berkas dan tenggat perbaikan berhuruf besar jelas",
                "Menghampiri dan berbicara dengan artikulasi pelan berhadapan langsung sehingga ia mengerti bahwa berkasnya hanya perlu dilengkapi, bukan ditolak",
                "Menenangkan situasi ruang tunggu lalu meminta izin memanggil pendamping keluarga pemohon apabila ikut hadir untuk membantu menyamakan pemahaman",
                "Menunjukkan lembar tanda terima resmi bertanda centang kolom perbaikan supaya warga tersebut melihat bukti tertulis bahwa berkas belum dibatalkan",
                "Melapor ke petugas keamanan ruangan agar ketertiban antrean tetap terjaga",
            ],
            "Pelayanan inklusif menyesuaikan media komunikasi (tertulis, jelas, ruang tenang) dengan hambatan penerima layanan sehingga hak informasi terpenuhi utuh."
        ),
        _tkp(
            "Pelayanan Publik",
            "Atasan meminta penurunan waktu tunggu rata-rata layanan dari 45 menit menjadi 20 menit, namun tim Anda melihat 60% keterlambatan justru disebabkan pemohon berulang kali datang membawa berkas tidak lengkap.",
            [
                "Merancang daftar cek pra-verifikasi singkat di kanal pendaftaran daring serta WhatsApp resmi agar syarat diperiksa warga sebelum berangkat ke kantor",
                "Membuka loket sortir kilat di pintu masuk ruang tunggu agar pemohon yang kurang berkasnya tidak menghabiskan jatah antrean verifikasi inti",
                "Menyusun video panduan singkat pengisian dokumen di layar televisi ruang tunggu sehingga warga dapat mengecek berkasnya sembari menunggu giliran",
                "Menambah kecepatan pemeriksaan petugas loket untuk berkas yang sudah rapi sambil mencatat statistik jenis syarat yang paling sering terlewat warga",
                "Mengusulkan penambahan jam operasional loket satu jam lebih lama setiap sore agar akumulasi antrean pemohon di siang hari tidak menumpuk",
            ],
            "Solusi hulu-ke-hilir (pra-verifikasi digital sebelum berangkat) paling efektif memangkas antrean sia-sia sekaligus menghemat waktu dan biaya masyarakat."
        ),
        _tkp(
            "Pelayanan Publik",
            "Anda menemukan kesalahan input satu digit tanggal lahir pada surat keputusan layanan yang baru saja diambil warga lima menit lalu, sementara warga tersebut baru saja meninggalkan parkiran kantor.",
            [
                "Menghubungi pemohon segera, mengakui kekeliruan input, dan menyiapkan ralat tanpa antre ulang",
                "Mencatat nomor registrasi dokumen dan memantau apabila pemohon kembali melakukan komplain agar langsung diprioritaskan pencetakan ulangnya di hari itu",
                "Melaporkan koreksi tersebut dalam berita acara perbaikan sistem arsip dan mengirimkan salinan pindaian versi benar melalui surel resmi yang terdaftar",
                "Memastikan rekan operator lain lebih teliti melakukan verifikasi ganda sebelum menyerahkan dokumen kepada pemohon berikutnya pada hari yang sama",
                "Menunggu arahan kepala seksi soal prosedur batal nomor sebelum menghubungi warga",
            ],
            "Akuntabilitas proaktif berarti segera memperbaiki kesalahan sendiri sebelum merugikan pemohon di instansi lain, tanpa mempersulit warga mengantre ulang."
        ),
        _tkp(
            "Pelayanan Publik",
            "Dalam survei kepuasan bulanan, indeks keramahan petugas mendapat nilai sangat tinggi, tetapi kecepatan tindak lanjut pengaduan daring mendapat skor terendah karena tim balasan tidak memiliki jadwal piket jelas.",
            [
                "Menerapkan kesepakatan jadwal piket bergilir kanal pengaduan daring dengan batas respons maksimal 1x24 jam dan penyusunan templat jawaban yang terstandar akurat",
                "Mengambil inisiatif membalas tumpukan aduan daring di sela jam luang loket sambil mengingatkan rekan satu divisi agar ikut mengecek dasbor pengaduan",
                "Membuat rekap klasifikasi keluhan daring yang paling sering masuk dan menyerahkannya dalam rapat evaluasi bulanan untuk dicarikan penanggung jawab tetap",
                "Memasang balasan otomatis pada kanal daring yang menjelaskan estimasi antrean pemeriksaan laporan supaya pelapor tidak merasa laporannya diabaikan",
                "Menjaga mutu layanan tatap muka sambil menunggu rekrutmen admin media sosial",
            ],
            "Penyelesaian kelemahan struktural menuntut tata kelola piket jelas, SLA terukur, dan standar respons akurat."
        ),
        _tkp(
            "Pelayanan Publik",
            "Pemohon dari daerah kepulauan terpencil meminta layanan konsultasi daring karena badai memutus penyeberangan tiga hari, padahal jenis permohonan tersebut lazimnya mewajibkan verifikasi tatap muka.",
            [
                "Memfasilitasi pra-verifikasi via panggilan video resmi lalu memberi slot prioritas saat penyeberangan pulih",
                "Memberikan rincian syarat dan contoh pengisian secara detail melalui pesan resmi instansi sambil menjadwalkan slot prioritas ketika cuaca membaik",
                "Menanyakan kepada atasan apakah ada mekanisme verifikasi berbantu petugas kantor penghubung kecamatan di pulau tersebut agar warga tetap terlayani",
                "Menjelaskan dengan empati ketentuan hukum verifikasi tatap muka serta mengirim tautan pemesanan ulang jadwal tanpa membatalkan antrean lamanya",
                "Meminta pemohon menyimpan seluruh dokumen asli dengan baik dan memantau prakiraan cuaca pelabuhan sebelum melakukan perjalanan menuju kantor pusat",
            ],
            "Mengombinasikan fleksibilitas saluran (pra-verifikasi video resmi + penjadwalan prioritas) meminimalkan risiko gagal dua kali bagi warga 3T tanpa melanggar aturan hukum."
        ),
        _tkp(
            "Pelayanan Publik",
            "Seorang jurnalis warga merekam proses pelayanan di loket Anda karena mengira petugas memperlambat proses verifikasi berkas kompleks yang memang wajib melewati tiga tahap validasi.",
            [
                "Menjelaskan terbuka tiga tahap validasi dan estimasi durasinya secara proporsional",
                "Tetap melayani dengan tenang dan profesional sesuai prosedur baku sambil menanyakan apakah ada poin tahapan yang ingin dikonfirmasi ulang secara langsung",
                "Mempersilakan pemohon tersebut melihat layar tampilan pelacakan progres sistem untuk membuktikan bahwa berkasnya benar sedang diproses sesuai urutan",
                "Mengarahkan pewawancara atau perekam ke petugas hubungan masyarakat di lantai dua agar penjelasan kebijakan disampaikan oleh pejabat berwenang",
                "Meminta perekam tidak menyorot data pribadi pemohon lain di layar komputer",
            ],
            "Transparansi edukatif yang tenang dan proporsional membangun kepercayaan publik tanpa bersikap defensif terhadap pengawasan warga."
        ),
        _tkp(
            "Pelayanan Publik",
            "Ketika jaringan listrik padam total selama 90 menit dan genset mengalami kendala teknis pada jam puncak layanan, sebagian pemohon meminta kepastian jadwal pengurusan ulang.",
            [
                "Mencatat kontak pemohon terdampak untuk diprioritaskan begitu pulih atau dijadwalkan ulang sesuai pilihan",
                "Mengumumkan perkiraan durasi pemulihan dari tim teknisi setiap 20 menit secara langsung agar warga di ruang tunggu dapat menentukan pilihan menunggu atau menjadwal ulang",
                "Membantu melayani pertanyaan konsultasi lisan dan pengecekan kelengkapan fisik berkas secara manual selama menunggu jaringan komputer dan pasokan listrik kembali hidup",
                "Membuka saluran informasi nomor resmi kantor agar pemohon yang memilih pulang lebih awal tetap dapat memeriksa apakah sistem pelayanan telah beroperasi kembali",
                "Menunggu kepastian teknisi soal hidupnya genset sebelum menjanjikan layanan",
            ],
            "Mitigasi force majeure berfokus pada kepastian hak antrean warga (pencatatan kontak & jadwal ulang prioritas) bukan sekadar menunggu pasif."
        ),
        _tkp(
            "Pelayanan Publik",
            "Rekan satu loket Anda terbiasa menggunakan istilah teknis hukum birokrasi ketika menjelaskan penolakan berkas sehingga banyak warga keluar loket dengan wajah bingung dan kembali bertanya kepada Anda.",
            [
                "Mengajak rekan berdiskusi positif seusai layanan untuk menyusun panduan istilah sederhana dan contoh perbaikan konkret bagi seluruh petugas loket pelayanan depan",
                "Membantu menerjemahkan poin kekurangan berkas warga yang datang kepada Anda menggunakan bahasa sehari-hari sambil menuliskan daftar dokumen penggantinya",
                "Mengusulkan pembuatan kartu ringkasan syarat dengan ilustrasi visual di tiap meja loket agar petugas tinggal menunjuk bagian yang perlu diperbaiki pemohon",
                "Menyampaikan secara halus dalam rapat briefing pagi bahwa penyederhanaan istilah komunikasi dapat mengurangi angka komplain berulang di meja layanan",
                "Mengarahkan warga yang terlihat masih ragu kembali ke meja informasi utama sebelum meninggalkan gedung agar tidak salah membawa berkas di kemudian hari",
            ],
            "Berorientasi pelayanan + jejaring kerja: mengedukasi rekan dengan solusi kolaboratif (bahasa sederhana) memecahkan akar kebingungan warga secara berkelanjutan."
        ),
        _tkp(
            "Pelayanan Publik",
            "Sebuah inovasi layanan jemput bola ke pasar tradisional diusulkan untuk menjangkau pedagang kecil, namun membutuhkan dua pegawai bergantian turun lapangan di luar ruangan setiap Rabu pagi.",
            [
                "Menyusun rotasi adil tim lapangan dan perangkat ringkas tanpa mengganggu loket induk",
                "Bersedia menjadi petugas gelombang pertama sebagai percontohan sekaligus mendokumentasikan kendala lapangan untuk perbaikan rute pelayanan berikutnya",
                "Membantu menyiapkan materi sosialisasi singkat bagi pengurus paguyuban pasar supaya pedagang sudah membawa syarat yang tepat saat tim datang",
                "Mengusulkan agar layanan jemput bola terlebih dahulu melayani pendaftaran berkas awal sementara pengambilan dokumen jadi tetap di kantor induk",
                "Memastikan pembagian beban kerja tertulis di surat tugas agar kinerja tercatat",
            ],
            "Komitmen layanan menjemput masyarakat yang membutuhkan tata kelola tim yang adil sehingga inovasi lapangan berjalan tanpa mengorbankan loket induk."
        ),
        _tkp(
            "Pelayanan Publik",
            "Pemohon mengeluhkan tarif resmi administrasi yang menurutnya memberatkan dibanding tahun lalu, padahal penyesuaian tarif tersebut baru ditetapkan berdasarkan peraturan pemerintah terbaru yang wajib dipatuhi.",
            [
                "Menjelaskan aturan tarif baru serta menginfokan jalur keringanan resmi bila memenuhi syarat",
                "Menunjukkan salinan resmi tabel tarif terbaru yang terpasang di papan pengumuman sekaligus menerangkan pos layanan tambahan yang kini didapatkan warga",
                "Mendengarkan keluhan warga secara empatik tanpa berdebat dan memastikan bukti setor resmi tercatat transparan sebagai penerimaan kas negara",
                "Mencatat masukan keberatan warga ke dalam log aspirasi layanan publik untuk dilaporkan dalam rekap umpan balik kebijakan kepada pimpinan unit",
                "Mengingatkan bahwa petugas hanya menjalankan tarif baku nontunai ke kas negara",
            ],
            "Menjelaskan regulasi secara akuntabel sekaligus menginformasikan jalur keringanan resmi bagi yang memenuhi syarat menunjukkan keadilan dan empati pelayan publik."
        ),
    ],
    "Jejaring Kerja": [
        _tkp(
            "Jejaring Kerja",
            "Proyek penyusunan basis data terpadu mandek karena Bidang Perencanaan menganggap format tabel milik Bidang Keuangan terlalu rinci, sementara Bidang Keuangan menilai format Perencanaan tidak memenuhi standar audit.",
            [
                "Menginisiasi pertemuan teknis lintas kedua bidang guna memetakan kolom irisan wajib bagi audit maupun perencanaan agar tercipta satu skema data standar bersama",
                "Memfasilitasi pertukaran contoh dokumen kebutuhan data antara kedua bidang supaya masing-masing tim memahami batasan regulasi pihak mitra",
                "Mengusulkan pembuatan dua tampilan laporan otomatis dari satu basis data dasar yang sama agar kebutuhan kedua unit terpenuhi tanpa input ganda",
                "Mengajak pimpinan kedua bidang duduk bersama menetapkan tenggat penyelesaian kesepakatan format supaya jadwal peluncuran tidak terus tertunda",
                "Menyesuaikan format kerja tim sendiri mengikuti standar Bidang Keuangan terlebih dahulu karena aspek audit memiliki konsekuensi pemeriksaan formal",
            ],
            "Skor 5 menonjolkan peran penghubung aktif yang mencari titik temu substansial (kebutuhan irisan kedua pihak) demi kelancaran tujuan bersama."
        ),
        _tkp(
            "Jejaring Kerja",
            "Anda ditugaskan dalam tim gugus tugas lintas instansi dengan anggota yang belum saling mengenal dan memiliki budaya kerja berbeda; pada rapat perdana beberapa anggota pasif karena sungkan dengan instansi koordinator.",
            [
                "Menyepakati peran instansi, kanal koordinasi cepat, serta ruang pendapat setara sejak awal rapat",
                "Menyapa aktif para perwakilan di sela istirahat rapat untuk memahami kendala internal instansi mereka agar kolaborasi tim terasa lebih cair dan nyaman",
                "Membuat ringkasan notula rapat yang merinci pembagian tenggat tugas awal sehingga seluruh instansi memiliki pijakan jelas untuk menindaklanjuti",
                "Mendorong ketua gugus tugas menunjuk satu narahubung dari tiap instansi agar koordinasi teknis sehari-hari tidak harus selalu menunggu rapat formal",
                "Berfokus menuntaskan porsi kerja instansi sendiri sebagai teladan profesional",
            ],
            "Membangun jejaring kerja menuntut inisiatif inklusif menciptakan rasa kepemilikan setara dan saluran komunikasi yang efektif antarmitra."
        ),
        _tkp(
            "Jejaring Kerja",
            "Seorang mitra kerja dari dinas lain sering terlambat mengirimkan data bulanan yang menjadi bahan laporan Anda ke pimpinan pusat, mengakibatkan tim Anda berulang kali lembur di hari terakhir tenggat.",
            [
                "Menghubungi narahubung dinas secara konstruktif lalu menyepakati pengiriman bertahap H-3",
                "Mengirimkan pengingat jadwal lebih awal disertai format isian pra-validasi yang mudah diisi agar rekan lintas dinas tidak terbebani di akhir bulan",
                "Menawarkan bantuan sesi sinkronisasi singkat 15 menit dua hari sebelum tenggat guna mengecek apakah ada kendala teknis pada kolom data yang mereka susun",
                "Mengusulkan kepada koordinator proyek bersama agar jadwal tenggat internal untuk pemasukan data antarunit dimajukan dua hari dari tenggat pusat",
                "Mencatat riwayat keterlambatan data pada arsip koordinasi evaluasi bulanan",
            ],
            "Skor 5 menggabungkan komunikasi empatik tanpa menyalahkan, penelusuran akar masalah mitra, dan desain alur bertahap (H-3) yang saling menguntungkan."
        ),
        _tkp(
            "Jejaring Kerja",
            "Pada konferensi daerah, Anda ditemani dua pegawai junior baru saat bertemu beberapa pimpinan asosiasi profesi dan pemangku kepentingan yang sebelumnya belum pernah bekerja sama dengan unit Anda.",
            [
                "Memperkenalkan kedua staf junior beserta keahliannya kepada para mitra, membahas potensi sinergi program kerja, serta bertukar kontak tindak lanjut secara konkret",
                "Mengajak kedua rekan junior berdiskusi ringan dengan narasumber kunci mengenai tantangan lapangan yang relevan dengan rencana program kerja unit tahun depan",
                "Meminta rekan junior aktif mencatat poin kesepakatan diskusi potensial sambil mendampingi mereka menyapa mitra strategis yang hadir di ruangan tersebut",
                "Berfokus menjaga percakapan profesional dengan pimpinan asosiasi utama guna membuka peluang perjanjian kerja sama jangka panjang bagi instansi",
                "Memastikan seluruh tim menjaga etika dan wibawa instansi sepanjang acara sekaligus mengumpulkan kartu nama mitra untuk diarsipkan di unit kerja",
            ],
            "Membangun jejaring kerja sejati sekaligus memberdayakan tim (membuka akses bagi junior) dan mengunci tindak lanjut kolaborasi nyata."
        ),
        _tkp(
            "Jejaring Kerja",
            "Unit Anda memenangkan penghargaan layanan terbaik dan dinas dari kabupaten tetangga meminta izin meniru langsung arsitektur proses kerja serta templat sistem yang Anda kembangkan dengan susah payah.",
            [
                "Berbagi dokumentasi non-rahasia dan mengundang diskusi virtual untuk adaptasi lokal",
                "Memberikan salinan SOP umum dan panduan implementasi yang sudah dipublikasikan sambil mendorong pertukaran balik praktik baik dari inovasi daerah mereka",
                "Mengomunikasikan permintaan tersebut kepada pimpinan unit guna memperoleh izin resmi berbagi paket replikasi sistem antarinstansi pemerintah",
                "Mengirimkan tautan repositori panduan terbuka instansi serta menyarankan kontak tenaga pendamping jika mereka mengalami kesulitan saat instalasi awal",
                "Menjelaskan garis besar alur kerja dalam paparan 30 menit sesuai kebutuhan lokal",
            ],
            "ASN berorientasi kolaborasi nasional memandang praktik baik pemerintah sebagai barang publik untuk saling memperkuat, sembari membangun kemitraan timbal balik."
        ),
        _tkp(
            "Jejaring Kerja",
            "Terjadi kesalahpahaman di grup WhatsApp koordinasi antarlembaga akibat pesan singkat yang bernada ketus dari staf mitra kerja sehingga suasana tim menjadi tegang dan diskusi mandek.",
            [
                "Mengalihkan bahasan sensitif ke panggilan singkat agar maksud dan solusi kembali jernih",
                "Menanggapi di grup dengan bahasa netral yang mengembalikan fokus pada tujuan bersama sambil menawarkan rangkuman poin yang sudah disepakati",
                "Menghubungi staf mitra tersebut secara pribadi dengan nada tenang untuk mengklarifikasi maksud pesan dan meluruskan informasi yang sempat terlewat",
                "Mengusulkan penghentian diskusi sementara di grup hingga masing-masing pihak mengecek ulang dokumen rujukan terbaru agar tidak berdebat asumsi",
                "Meminta ketua tim mengambil alih arahan grup agar komunikasi tertib satu pintu",
            ],
            "Mengelola konflik jejaring secara dewasa berarti memindahkan kanal teks rawan tafsir ke dialog langsung untuk memulihkan hubungan kerja tanpa mempermalukan mitra di grup."
        ),
        _tkp(
            "Jejaring Kerja",
            "Dalam penyusunan kajian kebijakan daerah, Anda melihat perguruan tinggi lokal dan komunitas warga memiliki data riset lapangan berharga, namun prosedur internal tim biasanya hanya mengandalkan data internal dinas.",
            [
                "Mengusulkan lokakarya verifikasi data bersama akademisi dan komunitas agar kajian lebih akurat",
                "Menghubungi peneliti universitas mitra untuk meminjam rujukan publikasi terbuka yang dapat memperkaya analisis latar belakang naskah kebijakan tim",
                "Mengajak rekan tim berdiskusi mengenai kemungkinan mengundang perwakilan masyarakat sebagai narasumber tambahan pada tahap finalisasi draf kajian",
                "Mencantumkan rekomendasi perlunya kemitraan riset dengan perguruan tinggi lokal pada bagian catatan tindak lanjut laporan kajian tahun berjalan",
                "Mengolah seluruh data resmi dinas terlebih dahulu sesuai jadwal baku sambil mencatat kesenjangan data yang mungkin perlu diklarifikasi dari sumber luar",
            ],
            "Tata kelola kolaboratif (pentahelix) membuka dialog formal berbasis bukti dengan akademisi dan masyarakat guna memperkaya kualitas serta legitimasi kebijakan."
        ),
        _tkp(
            "Jejaring Kerja",
            "Rekan sejawat dari bidang lain meminta bantuan Anda meninjau draf materi paparan mendadak untuk pimpinan, bertepatan saat pekerjaan rutin tim Anda juga sedang berjalan cukup padat.",
            [
                "Menyelesaikan prioritas mendesak lebih dulu lalu meluangkan waktu meninjau poin kritis paparannya",
                "Menyampaikan estimasi waktu luang yang realistis hari ini dan segera menandai poin data yang perlu diperbaiki tanpa harus mengubah seluruh format paparan",
                "Mengajak rekan tersebut berdiskusi cepat 15 menit sambil berjalan agar inti masukan strategis tersampaikan tepat waktu sebelum rapat pimpinannya",
                "Merekomendasikan kolega lain yang sedang lebih longgar jadwalnya serta lebih menguasai topik tersebut supaya ia tetap memperoleh bantuan bermutu",
                "Meminta maaf karena tenggat ketat dan menawarkan tinjauan bila rapat diundur",
            ],
            "Jejaring kerja sehat mengombinasikan kesediaan membantu dengan manajemen batas kapasitas realistis agar kedua pekerjaan tetap terjaga mutunya."
        ),
        _tkp(
            "Jejaring Kerja",
            "Pada acara penandatanganan kerja sama dengan lembaga mitra, pejabat penghubung dari mitra mendadak dipindahtugaskan sehingga mitra kebingungan melanjutkan komunikasi program triwulan ini.",
            [
                "Menghubungi sekretariat mitra untuk berkenalan dengan pengganti dan menjadwalkan orientasi progres",
                "Mengirimkan paket dokumen perjanjian kerja sama beserta catatan hasil rapat sebelumnya kepada kepala seksi mitra guna mempercepat proses alih tugas mereka",
                "Memberikan waktu penyesuaian satu pekan kepada mitra sambil menyiapkan daftar agenda program triwulan agar siap dibahas kapan saja mereka siap",
                "Meminta pimpinan unit Anda mengirimkan surat perkenalan resmi guna memastikan penunjukan narahubung baru tercatat sah dalam administrasi kerja sama",
                "Melanjutkan bagian pekerjaan unit sesuai jadwal sembari menunggu kabar pengganti",
            ],
            "Inisiatif menjaga kesinambungan relasi saat terjadi transisi personel mitra memastikan kemitraan tidak kehilangan momentum."
        ),
        _tkp(
            "Jejaring Kerja",
            "Dua senior di tim kerja Anda memiliki perbedaan pendapat tajam soal metode evaluasi program dan akhirnya enggan berkoordinasi langsung, memaksa anggota muda menjadi perantara pesan bolak-balik.",
            [
                "Mengajak kedua senior melakukan uji coba singkat keunggulan masing-masing metode pada satu kasus nyata lalu meninjau hasilnya secara bersama-sama, terbuka, dan objektif",
                "Mengusulkan kepada koordinator proyek untuk menggelar rapat panel kecil pembandingan kriteria evaluasi berbasis data capaian supaya diskusi kembali profesional",
                "Membuat ringkasan tertulis yang merangkum persamaan tujuan serta poin perbedaan metode keduanya agar mudah disepakati tanpa membawa sentimen pribadi",
                "Tetap menjalin komunikasi hormat kepada kedua senior tersebut sambil fokus menjalankan komponen tugas teknis yang sudah disetujui bersama tim",
                "Menyampaikan secara santun kepada kedua senior agar masukan teknis dirangkum di dalam satu dokumen kolaboratif sehingga alur pesan lebih efektif",
            ],
            "Mengalihkan friksi personal antarsenior menuju pembuktian objektif berbasis kasus uji memulihkan komunikasi langsung dan keharmonisan kerja."
        ),
        _tkp(
            "Jejaring Kerja",
            "Anda diundang menghadiri rapat koordinasi nasional, namun di hari yang sama terdapat agenda rutin internal bidang yang sebenarnya dapat diwakilkan oleh rekan setim Anda yang menguasai materinya.",
            [
                "Mendelegasikan rapat internal beserta ringkasannya lalu memperluas jejaring di forum nasional",
                "Menghadiri rapat nasional secara penuh dan berjanji kepada rekan tim untuk membantu merapikan notula maupun tindak lanjut rapat internal sepulang kegiatan",
                "Meminta izin memimpin bagian pembuka rapat internal secara singkat di pagi hari sebelum bergabung ke rapat koordinasi nasional hingga selesai",
                "Mengusulkan penyesuaian jadwal rapat internal ke hari berikutnya jika memungkinkan agar seluruh tim tetap lengkap, lalu hadir penuh di forum nasional",
                "Mengikuti rapat nasional sesuai surat tugas lalu membaca notula rapat internal",
            ],
            "Pendelegasian amanah internal yang bertanggung jawab + pemanfaatan forum nasional untuk membangun sinergi strategis lintas wilayah."
        ),
        _tkp(
            "Jejaring Kerja",
            "Komunitas relawan daerah menawarkan dukungan sosialisasi program pemerintah secara sukarela, namun gaya penyampaian mereka sebelumnya pernah dianggap terlalu informal oleh sebagian pejabat struktural.",
            [
                "Merangkul relawan dengan menyusun pesan kunci bersama dan panduan etika publik sederhana",
                "Mengadakan sesi pembekalan materi singkat bagi relawan sebelum turun ke lapangan supaya informasi program tersampaikan akurat sesuai regulasi",
                "Memosisikan komunitas sebagai mitra kanal awal penjangkau warga muda, sementara klarifikasi teknis resmi tetap didampingi petugas instansi",
                "Menjelaskan secara diplomatis masukan pejabat terkait gaya komunikasi serta meminta pemimpin komunitas melakukan penyaringan tim juru bicara mereka",
                "Memanfaatkan relawan sebatas menyebar materi grafis resmi agar pesan seragam",
            ],
            "Sinergi inklusif tidak menolak potensi relawan, melainkan memfasilitasi penyelarasan pesan dan panduan komunikasi agar efektif sekaligus akuntabel."
        ),
        _tkp(
            "Jejaring Kerja",
            "Saat Anda menjadi ketua panitia kegiatan gabungan empat unit kerja, satu unit menarik separuh anggotanya H-4 acara karena ada agenda mendadak dari kantor pusat.",
            [
                "Menata ulang peran esensial bersama unit tersisa sambil menjaga dukungan jarak jauh unit terkait",
                "Mengadakan rapat darurat singkat malam itu juga untuk menyeimbangkan beban panitia sehingga seluruh titik kunci acara tetap memiliki penanggung jawab jelas",
                "Mengajak relawan magang atau staf cadangan lintas unit yang bersedia membantu fungsi teknis dokumentasi maupun logistik ringan pada hari pelaksanaan",
                "Menghubungi pimpinan unit yang menarik anggotanya untuk memohon minimal satu orang penghubung tetap agar alur informasi unit mereka tidak terputus",
                "Menyederhanakan susunan acara non-inti sesuai kapasitas panitia yang tersisa tanpa mengorbankan agenda utama serta kenyamanan peserta tamu",
            ],
            "Kepemimpinan jejaring dalam krisis menata ulang sumber daya bersama secara tangkas sekaligus menjaga hubungan baik dengan unit yang terdampak keadaan kahar."
        ),
        _tkp(
            "Jejaring Kerja",
            "Setelah kerja sama pilot project dengan instansi mitra selesai dengan hasil baik, biasanya komunikasi langsung berhenti sehingga tahun berikutnya harus memulai pendekatan dari awal lagi.",
            [
                "Menyusun refleksi bersama, mengirim apresiasi, dan menyepakati evaluasi triwulanan ringan",
                "Mengarsipkan daftar kontak kunci serta catatan kekuatan masing-masing pihak dalam direktori pengetahuan tim untuk memudahkan kolaborasi berikutnya",
                "Mengundang perwakilan inti mitra dalam acara paparan capaian akhir tahun instansi guna menjaga pengakuan bersama atas kontribusi mereka",
                "Mengirimkan tautan publikasi hasil pilot project kepada pimpinan dan tim pelaksana mitra sebagai wujud transparansi hasil kolaborasi",
                "Tetap menjaga ucapan hangat pada momen hari besar profesi maupun pencapaian mitra",
            ],
            "Merawat jejaring berarti melembagakan refleksi pasca-proyek dan ritme komunikasi berkala, bukan hanya menghubungi saat butuh proyek baru."
        ),
        _tkp(
            "Jejaring Kerja",
            "Seorang rekan satu tim baru berasal dari latar belakang keahlian non-administrasi pemerintahan dan tampak ragu berpendapat dalam rapat jejaring karena merasa istilah birokrasi terlalu asing.",
            [
                "Mengajaknya menyumbang perspektif keahlian asalnya, menerjemahkan istilah, dan mengenalkan mitra",
                "Mengajak diskusi berdua seusai rapat untuk membahas konsep program serta memberikan glosarium singkat istilah kepegawaian dan tata naskah dinas",
                "Memasangkannya dengan rekan senior yang ramah sebagai mentor kerja harian pada bulan pertama agar kepercayaan dirinya di forum mitra cepat tumbuh",
                "Memberi penguatan positif setiap kali ia menyampaikan ide segar dan membantu membingkai gagasannya ke dalam format usulan rapat yang lazim",
                "Menyarankan rekan mencatat istilah asing selama rapat untuk dibahas setelahnya",
            ],
            "Inklusi tim dalam jejaring kerja menumbuhkan kontribusi unik setiap anggota dan mempercepat integrasinya ke ekosistem mitra."
        ),
    ],
    "Sosial Budaya": [
        _tkp(
            "Sosial Budaya",
            "Anda ditempatkan sebagai pejabat layanan di wilayah adat yang masyarakatnya terbiasa menyelesaikan sengketa batas lahan melalui musyawarah tetua adat sebelum mendaftarkannya secara formal ke kantor pertanahan daerah.",
            [
                "Menghormati forum musyawarah adat sebagai kearifan lokal sembari mendampingi tokoh menuangkan kesepakatannya ke berita acara sah sesuai hukum nasional",
                "Menghadiri pertemuan warga sebagai pendengar aktif dan menjelaskan persyaratan administrasi pencatatan negara dengan bahasa yang santun dan mudah diterima",
                "Menjalin komunikasi baik dengan tetua adat setempat agar setiap hasil kesepakatan musyawarah dapat segera difasilitasi pengukurannya sesuai prosedur",
                "Menjelaskan secara objektif bahwa pencatatan hukum negara tetap diperlukan untuk kepastian hak milik jangka panjang tanpa merendahkan nilai adat setempat",
                "Mengikuti prosedur pendaftaran resmi yang berlaku di kantor sambil menanyakan terlebih dahulu apakah pemohon sudah memperoleh persetujuan keluarga besarnya",
            ],
            "Integrasi harmonis kearifan lokal dengan kepastian hukum negara melalui pendampingan inklusif merupakan kompetensi sosial budaya tingkat tertinggi."
        ),
        _tkp(
            "Sosial Budaya",
            "Menjelang perayaan hari besar keagamaan tertentu, sebagian pegawai berinisiatif menghias area kerja umum dengan ornamen tematik yang meriah, namun seorang rekan dari latar belakang lain merasa canggung bekerja di tengah dekorasi terlalu dominan.",
            [
                "Memfasilitasi dialog agar dekorasi tertata proporsional dan merayakan hari besar semua golongan setara",
                "Mengajak tim menyepakati area khusus ekspresi perayaan hari besar secara bergiliran setiap momen keagamaan supaya seluruh pegawai merasa dihargai setara",
                "Mendengarkan perasaan rekan tersebut secara empatik dan berdiskusi dengan penggagas dekorasi untuk menyesuaikan penataan agar lebih netral di area layanan publik",
                "Mengingatkan secara santun bahwa ruang pelayanan umum sebaiknya mengutamakan identitas kebersamaan nasional sementara ucapan perayaan tetap hangat diberikan",
                "Menghargai niat rekan menghias ruang sambil menjaga suasana kerja tetap kondusif",
            ],
            "Sensitivitas sosial budaya mencari titik temu yang menjaga hak kenyamanan seluruh pegawai sekaligus merayakan keberagaman secara setara dan proporsional."
        ),
        _tkp(
            "Sosial Budaya",
            "Saat penugasan penyuluhan di desa pedalaman, warga menyuguhkan jamuan tradisional khas setempat yang tidak biasa Anda konsumsi sebagai bentuk penghormatan tertinggi kepada tamu pemerintah.",
            [
                "Menghargai ketulusan warga dengan mencicipi hidangan yang aman sesuai keyakinan dan kesehatan",
                "Menerima jamuan dengan senyum hormat, menjelaskan sopan apabila ada pantangan medis atau keyakinan pada hidangan tertentu, dan tetap menikmati suguhan lain yang aman",
                "Mengucapkan terima kasih tulus atas sambutan hangat warga dan membuka percakapan akrab mengenai makna budaya tradisi jamuan di desa tersebut",
                "Mengajak tokoh masyarakat mencicipi bersama sembari mendiskusikan agenda penyuluhan agar suasana keakraban tetap terjaga tanpa ketegangan",
                "Mengapresiasi sambutan panitia desa dengan menyantap porsi secukupnya saja",
            ],
            "Menghormati adat tuan rumah sekaligus menjaga integritas keyakinan/kesehatan secara santun memperlihatkan kecerdasan antarbudaya tanpa sikap menghakimi."
        ),
        _tkp(
            "Sosial Budaya",
            "Di ruang makan kantor, dua kelompok pegawai dari daerah asal berbeda sering bercakap dengan bahasa daerah masing-masing dengan suara cukup keras sehingga pegawai dari daerah lain merasa tersisih saat ingin bergabung.",
            [
                "Mencairkan obrolan bersama berbahasa Indonesia saat rekan bergabung sambil menghormati bahasa ibu",
                "Mengingatkan secara akrab dan jenaka bahwa topik santai akan makin seru bila dibahas bersama dalam bahasa Indonesia agar semua meja bisa ikut tertawa",
                "Berinisiatif memulai percakapan lintas meja bertema ringan agar batas kelompok asal daerah perlahan mencair dan terbiasa berbaur",
                "Menghormati hak pegawai berkomunikasi dengan bahasa ibu pada waktu istirahat pribadi sambil tetap memberi contoh penggunaan bahasa Indonesia di ruang bersama",
                "Memastikan suasana istirahat berlangsung tertib tanpa kegaduhan berlebih dan memilih duduk membaur bersama rekan-rekan dari berbagai divisi secara bergantian",
            ],
            "Mencairkan eksklusivitas kelompok secara halus dan ramah menggunakan bahasa pemersatu Indonesia tanpa merendahkan bahasa daerah."
        ),
        _tkp(
            "Sosial Budaya",
            "Warga dari suatu komunitas pendatang merasa dipersulit saat mengurus surat domisili tingkat lingkungan karena pengurus lokal masih menaruh prasangka akibat perbedaan kebiasaan sosial.",
            [
                "Memediasi tokoh lokal dan pendatang serta menjamin layanan objektif bebas diskriminasi",
                "Melayani permohonan administratif warga pendatang secara penuh sesuai ketentuan baku sambil mengecek keabsahan dokumen tanpa terpengaruh stereotip lingkungan",
                "Mengajak perangkat wilayah setempat berdiskusi mengenai standar pelayanan setara bagi seluruh penduduk sah serta pentingnya forum silaturahmi warga",
                "Menjelaskan secara tertulis alur hak kependudukan warga pendatang agar pengurus lingkungan tidak menerapkan syarat tambahan di luar aturan resmi daerah",
                "Menyarankan pendatang aktif ikut gotong royong agar prasangka berkurang perlahan",
            ],
            "ASN wajib menjadi perekat sosial dan pelindung layanan nondiskriminatif melalui mediasi serta kepatuhan standar objektif."
        ),
        _tkp(
            "Sosial Budaya",
            "Kegiatan bakti sosial instansi di suatu kecamatan hampir ditolak warga karena mereka mengira agenda tersebut membawa muatan kampanye terselubung menjelang kontestasi pemilihan kepala daerah.",
            [
                "Bersilaturahmi terbuka memaparkan program netral dan melibatkan tokoh lokal mengawasi kegiatan",
                "Menunjukkan dokumen rencana kerja anggaran tahunan resmi pemerintah daerah yang telah disahkan jauh sebelum masa tahapan pemilihan berlangsung",
                "Mengubah konsep acara agar seratus persen berfokus pada layanan kebutuhan praktis warga tanpa seremoni panggung atau simbol kelompok mana pun",
                "Mengajak pejabat kelurahan dan panitia pengawas pemilu kecamatan menghadiri pembukaan kegiatan sebagai saksi netralitas aparatur sipil negara",
                "Membuka tanya jawab terbuka serta menunda sesi bila situasi belum kondusif",
            ],
            "Transparansi dokumen resmi, dialog tokoh lintas elemen, dan partisipasi pengawasan warga adalah respons paling matang menjaga netralitas dan kepercayaan sosial."
        ),
        _tkp(
            "Sosial Budaya",
            "Anda memimpin tim proyek berisi generasi muda yang menyukai komunikasi cepat lewat chat ringkas dan pegawai senior yang menilai komunikasi formal tatap muka sebagai bentuk kesopanan utama.",
            [
                "Menyepakati norma komunikasi tim gabungan: pembaruan pesan cepat santun harian serta evaluasi substansial melalui rapat tatap muka mingguan secara singkat dan terarah",
                "Menjelaskan secara empatik perbedaan gaya kerja antargenerasi dalam sesi internal tim agar kedua pihak saling menyesuaikan ekspektasi tanpa salah paham",
                "Mendorong anggota muda mendahului pesan kerja penting dengan salam pembuka hormat kepada senior, sementara senior diajak mencoba alur pelaporan ringkas",
                "Menjadi jembatan komunikasi dengan meneruskan poin urgensi pekerjaan antaranggota sambil memberi contoh etika diskusi lintas usia yang saling menghargai",
                "Menyesuaikan pola komunikasi pribadi berdasarkan lawan bicara—formal kepada senior dan ringkas kepada anggota muda—demi kelancaran target proyek",
            ],
            "Membentuk kesepakatan norma bersama lintas generasi memadukan efisiensi modern dan penghormatan budaya kerja tanpa mengorbankan kinerja."
        ),
        _tkp(
            "Sosial Budaya",
            "Seorang pemohon layanan dari luar daerah tampak canggung dan takut salah bicara saat menyampaikan maksudnya karena aksen daerahnya yang kental sempat membuat beberapa pengunjung lain tersenyum kecil.",
            [
                "Menyambut hangat, menyimak sabar tanpa memotong, dan memvalidasi maksudnya hingga merasa aman",
                "Memberikan isyarat wajah ramah, berbicara jelas dengan tempo nyaman, dan menanyakan ulang poin penting untuk memastikan permohonannya tercatat akurat",
                "Memfokuskan perhatian penuh pada isi berkas sambil menjaga sikap profesional agar pengunjung lain di sekitar loket juga menghormati proses layanan",
                "Menawarkan bantuan pengisian poin formulir yang belum jelas maksudnya secara tertulis sehingga pemohon tersebut tidak perlu mengulang penjelasan panjang",
                "Memproses keperluannya sesuai standar pelayanan prima hingga urusan tuntas",
            ],
            "Menciptakan ruang aman psikologis bebas cemoohan bagi warga dari berbagai daerah adalah perwujudan nyata nilai Bhinneka Tunggal Ika dalam pelayanan."
        ),
        _tkp(
            "Sosial Budaya",
            "Dalam penyusunan kampanye publik terkait pola hidup sehat, materi poster buatan tim pusat menggunakan contoh pola makan keluarga perkotaan yang ternyata tidak dikenal atau sulit diakses masyarakat pesisir dan pegunungan.",
            [
                "Mengadaptasi contoh pangan lokal bergizi sesuai budaya setempat tanpa mengubah pesan inti medis",
                "Menambahkan catatan kaki berisi beberapa alternatif bahan makanan lokal pada modul pendampingan petugas lapangan sebelum materi didistribusikan ke kecamatan",
                "Mengumpulkan masukan ahli gizi puskesmas dan kader desa setempat untuk menerjemahkan konsep gizi seimbang sesuai daftar menu harian keluarga lokal",
                "Menggunakan poster pusat sebagai kerangka dasar di kantor sambil menyiapkan sesi demo masak bahan lokal saat turun penyuluhan di tiap kampung",
                "Melaporkan usulan varian visual lokal ke pusat untuk cetakan tahun depan",
            ],
            "Komunikasi publik efektif harus peka konteks sosio-geografis masyarakat sasaran agar pesan kebijakan tidak terasa asing."
        ),
        _tkp(
            "Sosial Budaya",
            "Di unit Anda terdapat seorang pegawai penyandang disabilitas penglihatan parsial yang sering terlewat informasinya karena pengumuman internal selalu dikirim dalam bentuk foto tangkapan layar tanpa teks alternatif.",
            [
                "Membiasakan pengumuman berteks ramah pembaca layar serta mengajak tim menerapkan aksesibilitas serupa",
                "Mengirimkan salinan rangkuman teks secara pribadi melalui chat kerja setiap kali muncul pengumuman penting berbentuk gambar agar ia tidak tertinggal",
                "Menyampaikan usulan resmi kepada bagian umum supaya seluruh surat edaran dan poster internal wajib menyertakan lampiran teks deskriptif yang aksesibel",
                "Membacakan poin perubahan jadwal mendadak secara langsung apabila melihat rekan tersebut belum merespons pesan gambar di grup divisi",
                "Menyarankan rekan tersebut menggunakan fitur ekstraksi teks otomatis pada ponselnya sambil tetap membuka diri membantunya kapan pun diperlukan",
            ],
            "Perubahan sistemik aksesibilitas (teks terbaca + mengajak norma tim) memberdayakan rekan difabel secara setara dan bermartabat."
        ),
        _tkp(
            "Sosial Budaya",
            "Saat terjadi bencana banjir di kelurahan sekitar kantor, sebagian warga terdampak memprioritaskan penyelamatan hewan ternak dan pusaka keluarga terlebih dahulu dibanding mengikuti imbauan evakuasi cepat petugas.",
            [
                "Berkoordinasi mencari titik aman sementara bagi ternak lalu membujuk evakuasi lewat tokoh lokal",
                "Menjelaskan secara empatik bahaya arus puncak banjir terhadap keselamatan jiwa manusia dibandingkan kerugian harta benda yang masih dapat dibangun ulang",
                "Melibatkan ketua RT dan tokoh agama setempat untuk menyakinkan keluarga rentan supaya segera bergerak ke posko aman selagi jalur darat masih bisa dilewati",
                "Mengatur regu bantuan agar sebagian personel memantau kondisi rumah warga dari jauh sehingga kecemasan mereka terhadap keamanan barang peninggalan berkurang",
                "Mendahulukan evakuasi lansia dan anak sembari membujuk keluarga lainnya menyusul",
            ],
            "Pendekatan budaya dan ekonomi warga (lokasi aman ternak + tokoh lokal) membuahkan kepatuhan sukarela tanpa memaksakan pendekatan kaku."
        ),
        _tkp(
            "Sosial Budaya",
            "Rekan kerja baru Anda memiliki kebiasaan beribadah rutin yang mengharuskannya meninggalkan rapat tepat pukul 12.00 selama 20 menit, sementara budaya rapat unit Anda selama ini sering molor hingga pukul 12.45 tanpa jeda.",
            [
                "Menyepakati jeda rapat pukul 12.00–13.00 untuk menghormati hak ibadah sekaligus disiplin waktu",
                "Memastikan rekan tersebut memperoleh izin keluar tepat waktu dengan catatan bagian keputusannya dibahas lebih awal sebelum jeda istirahat tiba",
                "Mencatat ringkasan jalannya diskusi selama ia beribadah agar setelah kembali ke ruangan ia langsung dapat mengikuti alur pengambilan keputusan tim",
                "Menghormati kebiasaannya secara konsisten dan menyampaikan kepada pemimpin rapat bahwa durasi sesi pagi sebaiknya selesai sebelum tengah hari",
                "Mengajak peserta mengakhiri rapat tepat waktu agar semua sempat istirahat",
            ],
            "Melembagakan jeda istirahat/ibadah terjadwal adalah standar inklusivitas kelembagaan yang menghormati hak dasar pegawai sekaligus meningkatkan disiplin rapat."
        ),
        _tkp(
            "Sosial Budaya",
            "Sebuah keluarga kurang mampu menolak bantuan program bedah rumah pemerintah karena khawatir menerima bantuan tersebut akan mewajibkan mereka menjual lahan warisan di masa depan menurut rumor kampung.",
            [
                "Mendatangi keluarga bersama aparat desa tepercaya untuk menunjukkan bukti naskah hibah resmi yang bebas dari pengalihan kepemilikan tanah",
                "Mengajak pemilik rumah mengobrol santai bersama tetangga yang sebelumnya sudah berhasil menerima program serupa agar kekhawatirannya terjawab berdasarkan pengalaman nyata",
                "Menjelaskan pasal jaminan hak kepemilikan program dalam bahasa sederhana dan memberikan salinan surat pernyataan tidak ada agunan kepada kepala keluarga",
                "Memberikan waktu bagi keluarga tersebut untuk bermusyawarah dengan kerabatnya sambil meninggalkan kontak petugas apabila ingin bertanya lebih lanjut",
                "Mendokumentasikan penolakan sementara tersebut secara administratif sambil memastikan kuota anggaran tidak hangus jika mereka belum bersedia hingga tenggat verifikasi",
            ],
            "Melawan disinformasi sosial membutuhkan bukti otentik langsung bersama perangkat desa lokal serta bahasa empatik yang menghilangkan ketakutan warga."
        ),
        _tkp(
            "Sosial Budaya",
            "Dalam tim kerja lintas agama dan suku, candaan yang menyinggung stereotip asal daerah sesekali muncul saat suasana santai dan dianggap biasa oleh sebagian pegawai lama meskipun pegawai baru terlihat tidak nyaman.",
            [
                "Mengalihkan topik lalu mengajak kesadaran batas candaan saling menghormati tanpa mempermalukan rekan",
                "Mendekati pegawai yang terlihat tidak nyaman setelah obrolan selesai untuk menunjukkan dukungan sekaligus menjelaskan bahwa budaya kantor menghargai semua latar belakang",
                "Memberi contoh pribadi untuk tidak ikut menertawakan candaan berbasis stereotip suku atau daerah dan sesekali mengingatkan pentingnya rasa aman bersama",
                "Berbicara secara empat mata dengan rekan yang paling sering melontarkan candaan tersebut mengenai dampaknya terhadap keterlibatan pegawai baru di tim",
                "Menyarankan kegiatan olahraga atau makan bersama yang bebas candaan identitas",
            ],
            "Menegakkan inklusivitas sosial membutuhkan keberanian etik halus menghentikan mikroagresi sambil menjaga kohesi tim tetap konstruktif."
        ),
        _tkp(
            "Sosial Budaya",
            "Instansi Anda akan meluncurkan aplikasi layanan daerah yang rencananya hanya menyediakan antarmuka berbahasa Inggris istilah teknologi demi kesan modern, padahal mayoritas penggunanya masyarakat lanjut usia dan pedagang pasar.",
            [
                "Merekomendasikan bahasa Indonesia sederhana disertai ikon dan panduan audio agar ramah semua warga",
                "Mengusulkan uji keterpakaian aplikasi langsung kepada sepuluh pedagang pasar dan warga lansia sebelum desain tombol dan istilah menu diputuskan final",
                "Menyusun daftar padanan istilah lokal yang mudah dipahami untuk menggantikan seluruh kosakata teknis asing pada layar beranda utama aplikasi",
                "Menyiapkan tombol pilihan bahasa Indonesia jelas serta fitur bantuan cepat bergambar agar pengguna dari latar pendidikan berbeda tetap mandiri",
                "Menyetujui tampilan modern daring sambil meminta mode khusus di gerai layanan",
            ],
            "Inklusivitas digital berakar pada keberpihakan kepada kemampuan literasi mayoritas masyarakat pengguna, menggunakan bahasa pemersatu yang mudah dipahami."
        ),
    ],
    "Teknologi Informasi dan Komunikasi": [
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Unit kerja Anda baru bermigrasi dari arsip kertas ke sistem manajemen dokumen berbasis awan, namun tiga pegawai senior masih diam-diam menyimpan berkas penting di komputer pribadi karena takut file hilang jika salah klik.",
            [
                "Mengadakan praktik unggah dan riwayat versi aman beserta cadangan sementara untuk rasa aman tim",
                "Menyusun panduan bergambar langkah demi langkah berukuran ringkas yang ditempel di meja kerja serta menawarkan bantuan pengecekan berkas pertama bersama mereka",
                "Menjelaskan keunggulan fitur riwayat versi otomatis pada layanan awan yang justru melindungi data apabila perangkat keras komputer meja mengalami kerusakan mendadak",
                "Mengajak kepala seksi menyepakati masa transisi satu bulan agar seluruh file lokal dipindahkan bertahap ke folder bersama terenkripsi milik unit kerja",
                "Mengunggah hasil kerja sendiri secara konsisten ke sistem baru dan langsung berbagi tautan dokumen dalam rapat agar rekan senior terbiasa melihat kepraktisannya",
            ],
            "Transformasi digital efektif memadukan keterampilan teknis dengan empati pendampingan dan manajemen perubahan (edukasi fitur keamanan sistem)."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Saat hendak mengunggah rekap penerima bantuan sosial ke tautan formulir koordinasi eksternal, Anda menyadari tautan itu meminta unggahan Excel berisi NIK lengkap tanpa otentikasi masuk akun resmi pemerintah.",
            [
                "Menghentikan unggahan demi perlindungan data pribadi lalu meminta kanal terenkripsi resmi",
                "Menghubungi pengirim permintaan data untuk menanyakan alasan penggunaan formulir terbuka sekaligus menawarkan pengiriman data terproteksi sandi melalui surel dinas resmi",
                "Mengaburkan sebagian digit NIK sensitif pada kolom rekap sementara apabila tujuan awal mereka sekadar mencocokkan distribusi jumlah penerima per wilayah",
                "Melaporkan temuan potensi kerentanan kebocoran data tersebut kepada tim keamanan siber internal instansi sebelum satu pun dokumen terunggah ke platform bebas",
                "Menunggu persetujuan resmi Walidata sebelum mengirim data kependudukan apa pun",
            ],
            "Kompetensi TIK ASN modern mengutamakan kepatuhan keamanan siber dan Undang-Undang Pelindungan Data Pribadi sebelum mengirim data sensitif warga."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Anda menerima surel resmi yang tampak berasal dari atasan berisi permintaan transfer data pegawai segera melalui tautan pemendek URL asing, bertepatan ketika atasan sedang dinas luar di wilayah susah sinyal.",
            [
                "Tidak mengeklik tautan, mengecek domain pengirim, konfirmasi telepon, lalu melapor phishing ke TI",
                "Memeriksa keabsahan alamat domain pengirim pada detail surel terlebih dahulu lalu meminta bantuan sekretaris pimpinan guna mengecek kebenaran instruksi mendadak itu",
                "Mengabaikan permintaan tautan asing sementara sambil menyiapkan draf berkas data di komputer lokal tanpa mengirimkannya sampai pimpinan menghubungi langsung",
                "Meneruskan tangkapan layar surel mencurigakan ke grup peringatan keamanan siber internal kantor agar pegawai lain di bidang berbeda tidak ikut tertipu",
                "Membalas surel dengan tanya verifikasi umum tanpa melampirkan data apa pun",
            ],
            "Kewaspadaan phishing memadukan verifikasi teknis header, konfirmasi out-of-band (saluran terpisah), tidak mengeklik tautan asing, dan eskalasi ke tim keamanan TI."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Pekerjaan penyusunan laporan triwulanan di tim Anda memakan waktu tiga hari penuh setiap bulan karena pegawai masih menyalin manual ribuan baris data dari tiga aplikasi berbeda ke satu tabel spreadsheet.",
            [
                "Merancang templat otomasi tervalidasi berbasis data historis yang memangkas durasi olah berkala secara signifikan lalu melatih seluruh rekan tim memakainya",
                "Memetakan kolom berulang di ketiga aplikasi ekspor agar proses penyalinan dan pencocokan antarlembar kerja memakai fungsi referensi otomatis alih-alih salin-tempel manual",
                "Mengusulkan kepada tim pengembang TI instansi agar menyediakan satu fitur tombol ekspor gabungan lintas tiga modul tersebut pada pembaruan sistem berikutnya",
                "Membagi pekerjaan pengolahan tabel ke dalam tiga bagian kecil di antara rekan tim menggunakan dokumen kolaboratif daring agar selesai lebih cepat pada hari yang sama",
                "Membuat daftar periksa rumus validasi silang supaya kesalahan ketik saat menyalin angka manual ribuan baris dapat langsung terdeteksi sejak dini",
            ],
            "Inovasi TIK pragmatis mengotomatisasi proses kerja berulang, memverifikasi akurasinya, dan mentransfer pengetahuan ke seluruh tim."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Sebuah aplikasi tanda tangan elektronik (TTE) baru sering dikeluhkan lambat di jam sibuk sore hari sehingga beberapa rekan mulai berencana kembali meminta tanda tangan basah dan memindainya sebagai PDF.",
            [
                "Merekam catatan galat untuk tim TI sekaligus menggeser ajuan surat ke jam pagi di luar puncak",
                "Menghubungi pusat layanan teknis penyelenggara sertifikat elektronik untuk mengecek apakah kelambatan berasal dari jaringan kantor lokal atau server tanda tangan",
                "Tetap bertahan menggunakan TTE resmi demi keabsahan hukum dokumen negara sambil mengusulkan pembagian slot jam unggah berkas antarbidang di internal instansi",
                "Meminta arahan pimpinan mengenai surat darurat berbatas waktu hari itu sambil memastikan arsip salinan digital resminya tetap diselesaikan lewat mekanisme TTE",
                "Menyampaikan keluhan antrean TTE pada forum evaluasi kapasitas server bulanan",
            ],
            "Menjaga kepatuhan tata kelola elektronik (tidak mundur ke tanda tangan basah pindaian yang rentan pemalsuan) sambil mengatasi bottleneck lewat data teknis & penjadwalan."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Dalam rapat koordinasi daring yang dihadiri 40 peserta lintas daerah, berbagi layar oleh salah satu narasumber sempat tersendat dan muncul pesan obrolan spam berisi tautan judi dari akun tak dikenal di ruang rapat.",
            [
                "Mengaktifkan ruang tunggu, memblokir penyusup, dan membatasi berbagi layar agar rapat kembali tertib",
                "Mengambil alih kontrol host sementara untuk membisukan seluruh peserta asing dan mengingatkan pimpinan rapat agar menugaskan satu co-host pengawas ruang virtual",
                "Menghentikan sementara fitur pesan teks obrolan publik bagi seluruh peserta selama paparan berlangsung dan mengganti tautan cadangan bila gangguan berlanjut",
                "Meminta maaf kepada peserta resmi atas gangguan keamanan ruang virtual sekaligus mencatat insiden tersebut agar rapat berikutnya selalu memakai kata sandi unik",
                "Memfokuskan peserta ke materi inti dan menyimpan salinan slide untuk dibagikan",
            ],
            "Pengendalian ruang konferensi video (host control, ruang tunggu, pembatasan izin, evaluasi prosedur) adalah praktik penguasaan TIK kolaboratif yang tangkas."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Pimpinan meminta perbandingan cepat kelayakan penyaluran bantuan ke 120 kelurahan yang tersebar di peta wilayah, namun tim sebelumnya biasa menyajikan ratusan angka itu dalam laporan teks panjang 25 halaman.",
            [
                "Menyajikan peta tematik warna prioritas dengan ringkasan tiga poin agar keputusan cepat tepat",
                "Membuat grafik batang peringkat 10 kelurahan paling membutuhkan dan 10 kelurahan aman dalam satu halaman ringkas sebagai lampiran pembuka dokumen laporan lengkap",
                "Menggunakan fitur tabel pivot dan pemformatan warna bersyarat pada lembar sebar bersama agar pimpinan bisa menyortir wilayah berdasarkan tingkat urgensinya",
                "Menyajikan file presentasi ringkas berisi empat tabel perbandingan antarwilayah kecamatan sambil menyertakan lampiran angka detail di halaman belakang",
                "Mengirimkan tautan tabel daring berurutan dari persentase terendah ke tertinggi serta menawarkan diri memaparkannya dalam 10 menit sebelum rapat dimulai",
            ],
            "Visualisasi data geospasial/dasbor indikator berbasis informasi mengubah data mentah masif menjadi wawasan pengambilan keputusan cepat bagi pimpinan."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Anda melihat kebiasaan di ruang kerja bersama di mana beberapa pegawai sering meninggalkan komputer dalam keadaan layar menyala tidak terkunci ketika istirahat makan siang, padahal komputer itu mengakses portal keuangan.",
            [
                "Mengunci layar rekan yang lupa lalu menyosialisasikan kunci otomatis 2 menit tanpa menghakimi",
                "Mengingatkan rekan pemilik meja melalui pesan singkat pribadi saat melihat layarnya terbuka agar segera kembali mengunci atau menyetel jeda kunci otomatis",
                "Mengusulkan kepada bagian TI agar seluruh perangkat komputer kantor menerapkan kebijakan sistem penguncian layar otomatis apabila tidak aktif lima menit",
                "Menjelaskan secara santai mengenai prosedur keamanan informasi dasar ketika mengobrol di ruang kerja bersama sebagai pengingat sesama rekan pelaksana",
                "Mengamankan perangkat pribadi dengan sandi kuat serta otentikasi dua faktor",
            ],
            "Tindakan pencegahan langsung + edukasi tim membangun budaya keamanan siber kolektif (kebijakan auto-lock sistem) tanpa mempermalukan rekan."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Ketika melakukan riset kebijakan dengan bantuan perangkat kecerdasan buatan generatif, alat tersebut menghasilkan daftar tiga peraturan menteri lengkap dengan nomor pasal yang terdengar sangat meyakinkan untuk mendukung argumen laporan Anda.",
            [
                "Memverifikasi nomor dan isi pasal pada portal JDIH resmi serta memakai AI sebatas alat rangkum",
                "Memeriksa kembali isi pasal tersebut melalui situs resmi peraturan perundang-undangan dan menggantinya dengan naskah hukum sah apabila ditemukan perbedaan redaksi",
                "Mendiskusikan temuan awal draf peraturan dengan rekan ahli hukum di biro regulasi untuk memastikan dasar hukumnya masih berlaku dan belum dicabut",
                "Menggunakan hasil ringkasan alat AI sebatas kerangka alur penulisan umum tanpa mencantumkan satu pun nomor pasal atau angka statistik dari keluarannya",
                "Menulis peringatan pada draf tim bahwa rujukan pasal masih butuh cek manual",
            ],
            "Etika dan kecakapan digital tingkat lanjut memahami risiko halusinasi AI (memverifikasi ke JDIH resmi dan hanya merangkum sumber terotentikasi)."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Sebuah unit pelayanan baru bermaksud mempublikasikan seluruh daftar nama penerima keringanan retribusi warga di papan pengumuman dan situs web terbuka demi alasan transparansi anggaran daerah.",
            [
                "Menyarankan publikasi laporan secara statistik agregat per wilayah serta menerapkan anonimisasi sebagian identitas demi transparansi anggaran sekaligus privasi",
                "Memeriksa terlebih dahulu peraturan keterbukaan informasi publik mengenai kategori data yang dikecualikan agar situs web instansi tidak melanggar hak privasi pemohon",
                "Mengusulkan agar daftar lengkap identitas hanya dapat diakses pada sistem pengawasan berhak akses terbatas bagi auditor dan pihak berwenang terkait",
                "Menghapus kolom alamat rumah rinci dan nomor identitas kependudukan sebelum mengunggah daftar rekap penerima ke kanal informasi publik terbuka",
                "Mendorong bagian informasi mempublikasikan prosedur verifikasi serta total serapan anggaran secara transparan sebagai pengganti penyebutan nama individu warga",
            ],
            "Literasi regulasi informasi publik memadukan transparansi penggunaan anggaran negara dengan pelindungan identitas individu dari penyalahgunaan."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Tim Anda diminta membuat repositori pengetahuan internal karena selama ini setiap kali ada pegawai pensiun atau mutasi, pengalaman dan rumus kerja pentingnya ikut hilang dari ingatan kantor.",
            [
                "Membangun pusat dokumentasi terstruktur lintas format yang mudah dicari serta diperbarui berkala",
                "Mengumpulkan seluruh berkas acuan kerja, catatan solusi masalah umum, dan materi presentasi lama dari tiap senior ke satu drive bersama yang rapi penamaannya",
                "Membuat indeks tautan berkas penting per jabatan dalam satu halaman ringkas agar pegawai baru mudah menemukan alat bantu di minggu pertama bekerja",
                "Mewawancarai pegawai senior yang akan memasuki masa purna bakti untuk mendokumentasikan daftar pekerjaan tahunan kritis dalam bentuk panduan tertulis",
                "Menyusun standar penamaan file dan folder agar kerja tim otomatis terarsip",
            ],
            "Sistem manajemen pengetahuan berkelanjutan menggabungkan struktur pencarian, format ringkas multi-media, dan siklus pemeliharaan bersama."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Ketika jaringan internet kantor pusat mendadak putus selama setengah hari akibat galian proyek jalan, beberapa tugas penginputan data berbasis web lokal berhenti total sementara tenggat sore sudah dekat.",
            [
                "Menyiapkan templat luring tervalidasi agar siap unggah massal begitu koneksi internet pulih",
                "Memanfaatkan tethering resmi kuota darurat untuk mengirim berkas prioritas yang tidak bisa ditunda sambil mendata antrean berkas reguler lainnya secara manual",
                "Menghubungi penyedia layanan internet cadangan dan melaporkan perkiraan waktu pemulihan kepada koordinator tenggat agar ada penyesuaian langkah penginputan",
                "Mengalihkan fokus tim sementara ke tugas penyuntingan naskah luring dan pengecekan kelengkapan fisik berkas sambil memantau indikator jaringan setiap 15 menit",
                "Meminta izin perpanjangan unggah dua jam disertai berita acara gangguan lokal",
            ],
            "Ketangguhan kerja digital menyiapkan strategi kontingensi terstruktur (templat siap unggah massal) agar produktivitas tetap terjaga meski infrastruktur terputus."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Seorang rekan mengirim berkas berisi skrip makro Excel yang ia unduh dari blog forum bebas internet agar tim bisa mempercepat konversi dokumen PDF ke tabel secara instan di jaringan kantor.",
            [
                "Menolak skrip tak terverifikasi lalu berkonsultasi dengan tim TI demi menjaga keamanan sistem",
                "Mengingatkan rekan agar tidak langsung mengaktifkan fitur makro dari sumber luar sebelum file tersebut dipindai oleh perangkat lunak antivirus resmi instansi",
                "Mencarikan alternatif alat bantu resmi berlisensi atau fungsi bawaan aplikasi perkantoran yang sudah teruji aman tanpa risiko menyuntikkan skrip berbahaya",
                "Menanyakan terlebih dahulu kepada bagian TI apakah pengolah PDF berbayar milik kantor sebenarnya sudah memiliki fitur konversi tabel bawaan yang aman dipakai",
                "Melakukan konversi terbatas pada dokumen publik non-rahasia melalui fungsi salin data standar sambil menantikan rekomendasi perangkat lunak resmi dari admin sistem",
            ],
            "Keamanan informasi menuntut zero trust terhadap skrip/makro dari sumber tak terpercaya di jaringan instansi pemerintah dan eskalasi ke kanal TI resmi."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Aplikasi layanan publik kantor Anda baru saja meraih rating rendah pada kolom ulasan toko aplikasi seluler dengan ratusan komentar mengeluhkan tombol simpan sering tidak merespons di ponsel kelas menengah ke bawah.",
            [
                "Merekam reproduksi bug per versi OS di ponsel standar untuk perbaikan prioritas tim pengembang",
                "Menjawab sebagian ulasan warga dengan nada apresiatif yang menginformasikan langkah pemecahan sementara sambil meneruskan keluhan massal tersebut ke tim teknis TI",
                "Mengusulkan dilakukannya pengujian kinerja rutin aplikasi instansi pada ponsel standar masyarakat (bukan hanya perangkat pengembang berspesifikasi tinggi) sebelum merilis pembaruan",
                "Menyediakan formulir pelaporan kendala teknis cepat di situs web kantor sebagai saluran alternatif sementara bagi warga yang gagal menyimpan isian dari ponsel",
                "Mengumpulkan statistik keluhan perangkat untuk rapat evaluasi perbaikan inti",
            ],
            "Mengonversi keluhan pengguna menjadi laporan reproduksi bug berbasis spesifikasi perangkat masyarakat mempercepat perbaikan yang inklusif dan tepat guna."
        ),
        _tkp(
            "Teknologi Informasi dan Komunikasi",
            "Instansi meluncurkan dasbor kinerja harian individu pegawai; beberapa rekan merasa cemas karena khawatir sistem baru tersebut akan menilai kerja hanya dari jumlah klik tanpa memahami kompleksitas tugas analitis.",
            [
                "Memberi masukan pembobotan tugas analitis ke metrik dasbor sambil aktif memakainya untuk transparansi",
                "Mempelajari terlebih dahulu tata cara pencatatan output di dasbor baru agar pemahaman pribadi akurat sebelum mengomentari kelemahan atau kelebihannya",
                "Menyampaikan secara konstruktif kepada tim perancang sistem bahwa tugas kajian mendalam perlu pembobotan durasi penyelesaian yang berbeda dengan tugas administrasi rutin",
                "Membantu rekan satu divisi memahami cara pengisian indikator aktivitas di dasbor baru supaya catatan kinerja aktual tim tetap terepresentasi adil",
                "Mengisi laporan harian di dasbor sambil tetap mengarsipkan naskah kebijakan",
            ],
            "Sikap adaptif kritis: menerima transparansi digital sekaligus berkontribusi memperbaiki desain indikator bobot tugas agar sistem adil bagi semua jenis kerja."
        ),
    ],
    "Profesionalisme": [
        _tkp(
            "Profesionalisme",
            "Dua jam sebelum rapat pimpinan tingkat nasional, Anda menemukan kesalahan formula pada satu kolom lampiran data presentasi yang kemarin disetujui dan telah dicetak masuk ke map materi peserta rapat.",
            [
                "Menghitung koreksi angka akurat lalu melapor langsung kepada atasan disertai lembar ralat ringkas yang siap diedarkan sebelum rapat resmi pimpinan dibuka",
                "Mengecek seberapa jauh kesalahan kolom itu mengubah kesimpulan utama presentasi, lalu menyiapkan salinan slide revisi untuk langsung ditayangkan saat paparan dimulai",
                "Mengajak tim penyusun bersama-sama melacak sumber selisih angka dalam 20 menit pertama dan segera mengganti salinan map cetak milik pimpinan utama terlebih dahulu",
                "Menyampaikan permohonan maaf dan koreksi lisan pada sesi awal rapat sebelum paparan berlangsung serta menyusulkan file koreksi resmi melalui surel seusai pertemuan",
                "Tetap mendampingi jalannya rapat dengan mencatat seluruh pertanyaan sambil bersiap memberikan klarifikasi angka terbaru apabila peserta rapat menanyakan kolom terkait",
            ],
            "Integritas profesional mendahulukan ketepatan data pengambilan keputusan strategis melalui pelaporan jujur dan penyediaan koreksi cepat sebelum rapat berjalan."
        ),
        _tkp(
            "Profesionalisme",
            "Anda ditugaskan menangani dua proyek penting bersamaan dengan tenggat berdekatan: satu laporan rutin tahunan instansi dan satu kajian mendadak atas permintaan inspektorat yang sama-sama menuntut ketelitian tinggi.",
            [
                "Memetakan prioritas per blok harian, menginfokan kapasitas ke atasan, dan menjaga mutu keduanya",
                "Menyelesaikan terlebih dahulu komponen inti permintaan inspektorat yang bersifat audit eksternal sambil mengerjakan laporan tahunan secara bertahap di jam fokus pagi",
                "Meminta arahan pimpinan mengenai urutan prioritas resmi kedua berkas bila ada bagian non-kritis laporan rutin yang dapat digeser tenggat pengumpulan akhirnya",
                "Mengajak rekan tim yang sedang lebih longgar jadwalnya untuk mengambil alih porsi kompilasi tabel mentah sehingga Anda bisa fokus pada analisis inti kedua laporan",
                "Menambah lembur terencana agar kedua lampiran rampung sebelum tenggat serah",
            ],
            "Profesionalisme matang mengatur manajemen waktu terukur, komunikasi kapasitas transparan, pendelegasian tepat, dan zero kompromi terhadap mutu."
        ),
        _tkp(
            "Profesionalisme",
            "Seorang rekan senior menyarankan Anda meloloskan syarat administrasi laporan pertanggungjawaban kegiatan yang kurang satu bukti kuitansi kecil demi mempercepat pencairan anggaran akhir tahun sebelum batas kas tutup.",
            [
                "Menolak meloloskan berkas kurang serta membantu mencari bukti pengganti yang sah sesuai aturan audit",
                "Menjelaskan risiko temuan pemeriksaan inspektorat maupun BPK apabila ada berkas belum lengkap dan memberi waktu batas sore hari itu untuk segera melengkapi kuitansi asli",
                "Meminta arahan kepala bagian keuangan mengenai mekanisme perbaikan pertanggungjawaban paling aman tanpa melanggar standar verifikasi kas negara akhir tahun",
                "Menyampaikan secara hormat bahwa verifikasi elektronik sistem perbendaharaan wajib dilampiri bukti lengkap agar pengajuan tidak tertolak otomatis saat pemeriksaan akhir",
                "Menahan berkas kurang lengkap sembari memproses berkas lain yang siap penuh",
            ],
            "Integritas anti-kompromi prosedural dibarengi sikap suportif mencarikan jalan penyelesaian sah menunjukkan profesionalisme akuntabel."
        ),
        _tkp(
            "Profesionalisme",
            "Setelah menyelesaikan penelitian kerja keras selama dua bulan, usulan kebijakan Anda ditolak mentah-mentah dalam rapat pleno pimpinan karena dinilai belum mempertimbangkan keterbatasan anggaran daerah tahun depan.",
            [
                "Menerima masukan tanpa defensif, meminta rincian pagu, lalu merevisi ke opsi bertahap yang hemat",
                "Mencatat seluruh alasan keberatan pimpinan selama rapat berlangsung dan mengajukan pertemuan lanjutan dengan bagian anggaran untuk menyusun proyeksi biaya lebih realistis",
                "Mengevaluasi kembali asumsi biaya dalam kajian awal untuk memisahkan komponen program wajib berdampak tinggi dari kegiatan tambahan yang bisa ditunda",
                "Menghormati keputusan pimpinan sambil menanyakan apakah draf naskah akademiknya masih dapat diarsipkan sebagai bahan usulan apabila kondisi anggaran membaik",
                "Tetap menjaga semangat kerja tim peneliti dengan mempublikasikan bagian temuan data non-rahasia sebagai bahan masukan bagi perencanaan program bidang lain",
            ],
            "Ketangguhan profesional (resiliensi) menerima kritik substantif dengan pikiran terbuka dan langsung mengonversinya menjadi revisi realistis berdampak tinggi."
        ),
        _tkp(
            "Profesionalisme",
            "Pada hari terakhir sebelum cuti tahunan Anda yang sudah direncanakan jauh-jauh hari untuk acara keluarga penting, muncul perubahan mendadak pada jadwal verifikasi berkas proyek yang menjadi tanggung jawab utama Anda.",
            [
                "Menuntaskan cek kritis sebelum pulang, membuat serah terima rinci, dan berkoordinasi tuntas ke atasan",
                "Menyampaikan kondisi jadwal cuti keluarga kepada atasan sembari menyarankan kolega yang paling memahami berkas proyek agar dipercaya mengambil alih pendampingan verifikasi",
                "Memastikan seluruh file kerja tersimpan rapi di folder bersama dan tetap memberi waktu khusus 30 menit melalui telepon apabila pengawas lapangan memerlukan klarifikasi darurat",
                "Mengupayakan penjadwalan ulang sesi verifikasi agar dimajukan setengah hari sebelum waktu keberangkatan cuti jika pihak pengawas internal bersedia",
                "Menyiapkan daftar tanya antisipasi verifikator sebelum menyerahkan ke unit",
            ],
            "Akuntabilitas menjaga kontinuitas tugas institusi sekaligus batas keseimbangan hidup melalui serah terima menyeluruh dan koordinasi terbuka dengan atasan."
        ),
        _tkp(
            "Profesionalisme",
            "Anda mendapat tugas baru mengelola sistem pengadaan barang elektronik instansi yang belum pernah Anda tangani sebelumnya, padahal siklus lelang triwulan ini harus segera dimulai dalam dua pekan.",
            [
                "Mempelajari regulasi serta risiko audit, berkonsultasi ke ahli bersertifikat, dan membuat daftar periksa",
                "Mengumpulkan seluruh arsip dokumen pengadaan tahun-tahun sebelumnya guna memahami alur kerja, contoh spesifikasi teknis, serta kesalahan umum yang pernah terjadi",
                "Mengikuti modul bimbingan teknis daring resmi pengadaan barang dan jasa pemerintah di luar jam padat kerja guna mempercepat penguasaan materi regulasi",
                "Memohon pendampingan sementara dari pegawai senior pengadaan agar setiap draf kerangka acuan kerja dan harga perkiraan sendiri diperiksa silang pada siklus awal",
                "Mengusulkan pelatihan formal ke atasan dengan jadwal kerja lebih konservatif",
            ],
            "Pembelajar mandiri proaktif yang memahami batas keahlian awal (mengaudit regulasi, mencari mentor bersertifikat, dan menyusun kontrol mutu sebelum eksekusi)."
        ),
        _tkp(
            "Profesionalisme",
            "Anda menyadari kinerja tim akhir-akhir ini menurun karena dua pekerjaan penting selalu dibebankan hanya kepada pegawai paling cekatan sementara pegawai lain bekerja jauh lebih santai.",
            [
                "Mendorong pemetaan beban kerja objektif bersama koordinator tim serta mekanisme transfer keahlian terstruktur agar kapasitas kerja tim meningkat secara adil dan merata",
                "Menawarkan diri membagi modul pekerjaan rutin agar anggota yang selama ini kurang terpapar proyek inti dapat belajar menangani bagian teknis secara bertahap",
                "Menyampaikan usulan standar indikator capaian harian yang lebih transparan saat rapat evaluasi bulanan unit tanpa menyinggung nama individu tertentu",
                "Mengajak sesama rekan pelaksana menyepakati rotasi peran penanggung jawab proyek setiap bulan supaya tidak terjadi kelelahan kerja pada satu orang saja",
                "Tetap menjaga kualitas penyelesaian tugas porsi pribadi secara optimal sambil membuka ruang diskusi apabila rekan lain membutuhkan bantuan memahami format baru",
            ],
            "Kepemimpinan profesional melihat ketimpangan beban sebagai risiko keberlanjutan organisasi, sehingga diselesaikan lewat pemetaan beban + pemberdayaan merata."
        ),
        _tkp(
            "Profesionalisme",
            "Pihak vendor pemasok perangkat keras kantor yang sedang mengikuti proses tender menawarkan undangan makan malam mewah berkedok diskusi teknis produk seusai jam kerja.",
            [
                "Menolak santun sesuai kode etik pengadaan lalu mengarahkan diskusi produk ke forum klarifikasi resmi",
                "Menyampaikan permohonan maaf bahwa selama masa proses tender seluruh komunikasi dengan penyedia barang wajib berlangsung tertulis melalui portal resmi pengadaan",
                "Melaporkan adanya ajakan komunikasi personal di luar jadwal resmi tersebut kepada unit kepatuhan pengadaan guna mencegah konflik kepentingan di masa depan",
                "Menyarankan vendor tersebut mengirimkan katalog spesifikasi teknis tertulis melalui surat resmi ke panitia agar dapat diakses merata oleh seluruh anggota tim penguji",
                "Membatasi sapaan di ruang publik dan menolak pertemuan luar kantor selama lelang",
            ],
            "Menjaga integritas pengadaan publik dengan menolak benturan kepentingan secara tegas dan mengarahkan komunikasi kembali ke saluran resmi yang akuntabel."
        ),
        _tkp(
            "Profesionalisme",
            "Di tengah pekerjaan menulis laporan evaluasi tahunan, Anda menemukan indikasi ketidaksesuaian laporan penggunaan dana perjalanan dinas salah satu bagian yang nilainya tidak besar namun berulang tiga bulan berturut-turut.",
            [
                "Memeriksa kelengkapan bukti secara objektif lalu melaporkan fakta ke pengawasan internal resmi",
                "Mengonfirmasi terlebih dahulu kepada penyusun laporan bagian tersebut apakah terdapat kesalahan ketik tanggal atau lampiran tiket yang tertukar sebelum mengambil kesimpulan",
                "Melaporkan pola ketidaksesuaian berulang tersebut secara langsung dalam nota dinas tertutup kepada atasan berwenang dengan melampirkan salinan bukti verifikasi",
                "Menandai baris angka yang janggal pada dokumen rekap evaluasi agar segera dimintakan klarifikasi tertulis dalam rapat pembahasan laporan keuangan internal",
                "Memastikan laporan unit sendiri rapi sambil berkonsultasi netral ke inspektorat",
            ],
            "Keberanian etik ASN ditunjukkan oleh ketelitian memverifikasi fakta (tanpa fitnah, namun tidak permisif terhadap nilai kecil berulang) dan eskalasi melalui jalur resmi."
        ),
        _tkp(
            "Profesionalisme",
            "Seorang rekan meminta izin meminjam akun akses sistem keuangan Anda selama ia menunggu perbaikan akun miliknya yang terkunci agar pekerjaan pencairan hari itu tidak tertunda.",
            [
                "Menolak peminjaman akun karena jejak audit hukum, lalu mendampingi pemulihan atau memproses lewat surat tugas",
                "Menjelaskan secara sopan bahwa jejak log sistem mencatat setiap aktivitas atas nama pemilik akun sehingga peminjaman sandi melanggar aturan keamanan dan berisiko hukum bagi keduanya",
                "Mengarahkan rekan tersebut ke tim TI atau petugas pengelola akses untuk mempercepat pembukaan akun terkunci lewat jalur darurat resmi dalam beberapa menit",
                "Meminta persetujuan tertulis dari kepala bagian terlebih dahulu apabila ada berkas mendesak yang perlu diinput sementara menggunakan akun petugas pengganti resmi",
                "Membantu melakukan pengecekan awal dokumen fisiknya secara manual sembari menunggu proses pemulihan akses akun rekan tersebut rampung dari pusat layanan",
            ],
            "Akuntabilitas digital berarti tidak pernah membagikan kredensial pribadi, namun tetap solutif memfasilitasi pemulihan akses resmi rekan."
        ),
        _tkp(
            "Profesionalisme",
            "Setelah mengabdi lima tahun di posisi analis, hasil mutasi berkala menempatkan Anda ke bagian tata usaha yang tugas hariannya lebih bersifat administratif dan kerap dianggap kurang bergengsi oleh sebagian rekan.",
            [
                "Menerima penugasan penuh dedikasi serta memetakan digitalisasi tata usaha demi kinerja unggul",
                "Mempelajari seluruh tugas rutin ketatausahaan secara cepat di bulan pertama untuk menunjukkan kesetiaan terhadap keputusan pembinaan karier organisasi",
                "Mengidentifikasi proses surat-menyurat atau pengarsipan manual yang masih lambat untuk dirapikan sistem pencatatannya demi mendukung kelancaran kerja pimpinan dan rekan bidang",
                "Berfokus menjaga ketepatan waktu distribusi naskah dinas serta menanyakan kepada atasan baru target capaian utama yang menjadi prioritas semester berjalan",
                "Menjaga relasi baik ke divisi lama sekaligus membangun keakraban tim baru",
            ],
            "Profesionalisme ASN bebas dari sikap pilih-pilih jabatan: menerima mutasi dengan lapang dada dan membawa inovasi berprestasi di unit baru."
        ),
        _tkp(
            "Profesionalisme",
            "Anda menemukan rekan satu tim melakukan kesalahan konseptual serius pada naskah kebijakan publik yang akan dipaparkan di forum daerah besok pagi, namun rekan itu dikenal sensitif jika dikritik di depan umum.",
            [
                "Mengajak berdiskusi berdua di ruang tertutup sambil menunjukkan data koreksi agar ia revisi bermartabat",
                "Mengirimkan catatan revisi terperinci disertai alternatif paragraf perbaikan yang sudah Anda bantu susun melalui pesan pribadi sebelum sore hari berakhir",
                "Meminta waktu lima menit bersama koordinator penyusun guna mencocokkan ulang angka rujukan utama naskah secara objektif tanpa menyalahkan penulis awalnya",
                "Menunjukkan perbandingan antara isi draf naskah dan data publikasi statistik terbaru secara halus saat sesi pratinjau internal menjelang akhir jam kantor",
                "Menyiapkan catatan pelengkap apabila besok ada peserta menanyakan konsep itu",
            ],
            "Menjaga kualitas produk publik tanpa menjatuhkan harga diri rekan: koreksi berbasis data secara privat dan konstruktif disertai alternatif solusi."
        ),
        _tkp(
            "Profesionalisme",
            "Saat melaksanakan tugas pemantauan proyek di daerah terpencil, Anda menyadari fasilitas akomodasi serta jaringan transportasi jauh di bawah ekspektasi standar kenyamanan yang biasa Anda dapatkan di kantor pusat.",
            [
                "Beradaptasi cepat dengan kondisi lapangan, memprioritaskan ketuntasan mutu verifikasi proyek secara cermat, dan mencatat masukan fasilitas dasar secara objektif",
                "Tetap menjaga sikap ramah dan fokus bekerja maksimal bersama petugas daerah setempat agar suasana pengawasan berlangsung cair dan objektif",
                "Mengatur sendiri kebutuhan logistik sederhana yang aman dan terjangkau sesuai batas standar biaya perjalanan dinas yang berlaku tanpa mengeluh kepada pihak mitra yang diawasi",
                "Mencatat kendala akses serta kesenjangan infrastruktur di daerah tersebut secara faktual ke dalam laporan pemantauan karena hal itu relevan terhadap realisasi fisik proyek",
                "Memanfaatkan waktu efektif di lokasi dengan menyelesaikan seluruh wawancara pemangku kepentingan di siang hari sebelum fasilitas listrik atau jaringan melemah di malam hari",
            ],
            "Ketangguhan dan kesederhanaan profesional memastikan misi pengawasan lapangan berjalan objektif tanpa menghambat kerja karena urusan kenyamanan pribadi."
        ),
        _tkp(
            "Profesionalisme",
            "Ketika target penyerapan anggaran triwulan III baru mencapai 55%, ada dorongan informal dari salah satu unit untuk menggelar rapat konsinyasi di hotel luar kota demi menaikkan persentase serapan anggaran secara cepat.",
            [
                "Menolak pemborosan seremonial dan mengusulkan percepatan program berdampak langsung bagi masyarakat",
                "Mengusulkan penggunaan ruang pertemuan kantor atau forum daring untuk evaluasi kegiatan sehingga sisa anggaran bisa dialihkan resmi bagi belanja operasional layanan inti",
                "Menilai ulang daftar kegiatan yang tertunda penyebab rendahnya serapan guna menyelesaikan hambatan teknis administrasinya alih-alih membuat kegiatan tambahan seremonial",
                "Mengingatkan rekan unit dalam rapat evaluasi bahwa indikator kinerja sejati pemerintah diukur dari dampak manfaat program (outcome), bukan sekadar tingginya angka serapan belanja",
                "Menjalankan tugas substantif unit sendiri tepat waktu agar belanja akuntabel",
            ],
            "Integritas anggaran menempatkan efektivitas manfaat bagi publik di atas formalitas mengejar persentase serapan lewat belanja tidak produktif."
        ),
        _tkp(
            "Profesionalisme",
            "Anda diminta menjadi mentor bagi calon ASN baru yang sangat cerdas secara teknis, namun sering kali datang terlambat 15 menit saat apel pagi dan merasa ketepatan waktu kurang penting selama output pekerjaannya bagus.",
            [
                "Memberi teladan disiplin, menjelaskan keadilan kolektif di balik jam kerja, serta memantau progresnya",
                "Mengapresiasi kualitas kerja teknisnya terlebih dahulu lalu berdiskusi santai mengenai dampak ketidakdisiplinan waktu terhadap persepsi mitra dan keutuhan solidaritas tim",
                "Mengingatkan secara tegas batas ketentuan disiplin pegawai negeri beserta konsekuensi evaluasi kinerja perilaku yang setara bobotnya dengan pencapaian target teknis",
                "Membantu ia mencari tahu penyebab keterlambatan paginya—apakah kendala transportasi atau pola tidur—lalu menyusun jadwal rutinitas persiapan pagi yang realistis",
                "Menugaskan piket gilir persiapan rapat pagi supaya ia terbiasa hadir lebih awal",
            ],
            "Pembinaan profesional menyeluruh menggabungkan teladan nyata, penanaman nilai keadilan kolektif, dan pendampingan konsisten mengubah perilaku."
        ),
    ],
    "Antiradikalisme": [
        _tkp(
            "Antiradikalisme",
            "Di grup percakapan informal lintas kantor, seorang pegawai rutin membagikan artikel yang meragukan efektivitas dasar negara Pancasila dan menyarankan sistem eksklusif tertentu dengan narasi memancing perdebatan tajam.",
            [
                "Menyaring info, meluruskan tenang kewajiban ASN pada Pancasila, dan melapor ke etik resmi jika berulang",
                "Mengajak diskusi bermartabat mengenai jaminan keadilan sosial Pancasila sekaligus mengingatkan secara tegas bahwa pegawai pemerintah wajib menjaga netralitas serta keutuhan negara",
                "Menyimpan tangkapan layar unggahan secara objektif dan menyampaikannya kepada pejabat pengelola kepegawaian atau tim pembinaan ideologi instansi untuk penanganan proporsional",
                "Mengimbau moderator grup agar menetapkan aturan ketat larangan penyebaran konten bermuatan intoleransi atau penolakan terhadap konsensus dasar negara di ruang koordinasi",
                "Tidak ikut membagikan ulang unggahan provokatif tersebut dan mengajak rekan kerja lain tetap berfokus pada penyelesaian tugas pelayanan masyarakat secara profesional",
            ],
            "Respons antiradikalisme memadukan ketegasan konstitusional yang tenang (tanpa main hakim sendiri), kontra-narasi faktual, serta pelaporan prosedural ke kanal etik resmi."
        ),
        _tkp(
            "Antiradikalisme",
            "Seorang rekan sekantor yang baru mengalami tekanan hidup berat mulai menarik diri dari pergaulan tim, enggan menghadiri upacara kebangsaan, dan kerap mengutip ceramah eksklusif yang menganggap negara saat ini keliru.",
            [
                "Mendekati empatik sebagai sahabat, menguatkan moderasi berdialog, dan berkoordinasi rahasia ke konselor",
                "Mengajaknya kembali terlibat dalam kegiatan kebersamaan tim yang santai dan positif tanpa memojokkan agar ia tidak makin terisolasi ke lingkaran eksklusif",
                "Memberikan ruang dialog terbuka untuk memahami alasannya enggan mengikuti kegiatan kebangsaan sembari meluruskan salah kaprah tentang makna kesetiaan ASN",
                "Menyampaikan kondisi perubahan perilaku rekan tersebut secara bijaksana dan rahasia kepada atasan langsung atau psikolog kepegawaian supaya segera memperoleh pendampingan",
                "Mengundang tokoh moderat pada pembinaan rohani rutin membahas harmoni bangsa",
            ],
            "Deteksi dini + pendekatan kemanusiaan empatik + koordinasi pembinaan/konseling mencegah individu rentan makin terjerat radikalisasi."
        ),
        _tkp(
            "Antiradikalisme",
            "Saat menyeleksi calon narasumber kajian pembinaan karakter pegawai, rekan panitia mengusulkan tokoh populer di media sosial yang ternyata rekam jejak digitalnya pernah menyebarkan ujaran intoleran terhadap kelompok minoritas.",
            [
                "Menyampaikan bukti rekam jejak digital objektif ke panitia lalu menggantinya dengan pembicara inklusif",
                "Melakukan penelusuran ulang menyeluruh atas seluruh riwayat materi ceramah calon narasumber lalu mempresentasikan hasil verifikasinya di hadapan pimpinan unit",
                "Mengingatkan panitia agar menjadikan nilai toleransi, moderasi, serta komitmen persatuan nasional sebagai syarat mutlak penyaringan pembicara di instansi pemerintah",
                "Menyiapkan daftar tiga alternatif pakar yang memiliki integritas akademik sekaligus penerimaan luas lintas kelompok masyarakat sebagai pengganti yang sepadan",
                "Mengusulkan pedoman penyaringan latar belakang pembicara resmi ke kepegawaian",
            ],
            "Kewaspadaan preventif menyelamatkan institusi pemerintah dari menjadi panggung legitimasi ujaran intoleran melalui verifikasi bukti dan penyediaan opsi moderat."
        ),
        _tkp(
            "Antiradikalisme",
            "Beredar pesan berantai berlogo kementerian palsu di grup warga sekitar rumah Anda yang menghasut masyarakat memboikot layanan fasilitas publik tertentu karena isu bernuansa SARA dan intoleransi.",
            [
                "Segera memverifikasi kebohongan pesan tersebut ke kanal resmi instansi, menyebarkan klarifikasi menenangkan berbasis fakta di grup, dan melaporkannya ke aduan hoaks",
                "Mengingatkan warga dengan sopan untuk tidak meneruskan pesan tak jelas sumbernya sebelum mengecek kebenaran logo serta tautan domain resmi pemerintah (.go.id)",
                "Menjelaskan fakta lapangan layanan fasilitas publik yang sebenarnya terbuka untuk seluruh warga tanpa pembedaan golongan guna meredam keresahan lingkungan",
                "Menghubungi ketua RT dan tokoh masyarakat setempat agar ikut menyampaikan imbauan ketenangan bersama serta mewaspadai upaya adu domba menjelang agenda daerah",
                "Mengirimkan tangkapan layar pesan hasutan tersebut ke saluran pelaporan siber resmi agar sumber penyebaran disinformasi segera ditelusuri pihak berwenang",
            ],
            "ASN sebagai agen persatuan aktif memutus rantai hoaks pemecah belah dengan klarifikasi faktual resmi yang menenangkan warga sekaligus melaporkan pelaku."
        ),
        _tkp(
            "Antiradikalisme",
            "Seorang warga di loket meminta agar berkasnya tidak dilayani oleh petugas tertentu karena perbedaan keyakinan agama petugas tersebut, sehingga menimbulkan ketegangan kecil di ruang tunggu.",
            [
                "Menjelaskan tenang bahwa seluruh ASN melayani setara sesuai SOP tanpa menuruti permintaan diskriminatif",
                "Menjamin keandalan serta kecepatan proses pemeriksaan berkas yang dilakukan petugas tersebut di depan warga supaya keraguan warga pupus oleh pelayanan bermutu",
                "Mengajak warga berfokus pada tujuan penyelesaian dokumennya dan menegaskan kode etik instansi yang melarang pembedaan berbasis latar belakang agama atau suku",
                "Memberikan dukungan moril kepada rekan petugas agar tidak terpancing emosi dan tetap menunjukkan keteladanan sikap ramah namun berwibawa",
                "Mengambil alih penjelasan tata tertib bila ketegangan berlanjut demi kenyamanan",
            ],
            "Menolak permintaan diskriminatif secara bermartabat membela integritas kesetaraan ASN sekaligus tetap menjaga mutu layanan publik."
        ),
        _tkp(
            "Antiradikalisme",
            "Anda diundang mengisi materi wawasan kebangsaan bagi generasi muda komunitas kelurahan, namun sebagian peserta terlihat apatis karena menganggap topik Pancasila sekadar hafalan slogan usang masa lalu.",
            [
                "Mengemas sesi interaktif lewat kasus keadilan sosial dan literasi siber agar Pancasila terasa hidup",
                "Membuka sesi dengan mendengarkan terlebih dahulu keluh kesah dan aspirasi generasi muda terkait isu pekerjaan serta keseharian lingkungan mereka sebelum masuk materi",
                "Melibatkan tokoh pemuda lokal inspiratif yang berhasil mempraktikkan kolaborasi lintas latar belakang sebagai contoh konkret manfaat persatuan di komunitas",
                "Menghindari ceramah satu arah bergaya hafalan pasal dan menggantinya dengan permainan peran singkat pemecahan masalah konflik sosial di media sosial",
                "Membagikan rangkuman kanal aspirasi resmi bagi penyampaian suara kaum muda",
            ],
            "Kontekstualisasi nilai Pancasila ke isu riil anak muda melalui dialog partisipatif membangun ketahanan ideologis organik jauh melampaui pendekatan indoktrinasi kaku."
        ),
        _tkp(
            "Antiradikalisme",
            "Pada rak arsip umum musala atau perpustakaan kecil kantor, Anda menemukan beberapa buku dan selebaran tanpa penerbit resmi yang mengajarkan penolakan hukum positif negara serta menghalalkan kekerasan terhadap pandangan berbeda.",
            [
                "Mengamankan materi dengan melapor tenang ke pengurus gedung dan tim pembina ideologi tanpa memicu panik",
                "Mencatat waktu serta lokasi temuan selebaran secara objektif agar pengurus gedung dapat menelusuri pihak luar mana yang menitipkan materi tersebut ke ruang publik kantor",
                "Mengusulkan penataan kurasi bahan bacaan resmi di perpustakaan kecil kantor supaya hanya buku bernomor ISBN dan rujukan moderat kredibel yang tersedia",
                "Mengingatkan petugas keamanan atau pengurus ruang bersama untuk rutin memeriksa rak sumbangan bacaan publik agar tidak disusupi materi paham radikal",
                "Tidak menyebarkan foto isi materi ekstrem tersebut ke grup percakapan umum supaya tidak justru ikut menyebarluaskan propaganda kekerasan di kalangan pegawai",
            ],
            "Penanganan profesional bahan radikal di fasilitas kantor menjaga kerahasiaan investigasi, mencegah penyebaran ulang propaganda, dan memperbaiki tata kelola kurasi ruang publik."
        ),
        _tkp(
            "Antiradikalisme",
            "Dalam forum diskusi internal tentang perubahan kebijakan tunjangan, seorang staf melontarkan pernyataan ekstrem bahwa sistem pemerintahan sah tidak layak dipatuhi lagi karena dianggap tidak memihak golongan tertentu.",
            [
                "Memisahkan hak kritik kebijakan yang sah dari kewajiban taat konstitusi lalu mengajak dialog berbasis aturan",
                "Memberikan pemahaman tenang mengenai mekanisme resmi penyampaian aspirasi dan uji peraturan yang sah dalam negara hukum demokratis",
                "Mengajak pegawai tersebut berdiskusi secara privat seusai rapat untuk menggali akar kekecewaannya terhadap kebijakan agar tidak meluas menjadi sentimen anti-negara",
                "Menegaskan dalam forum bahwa perbedaan pendapat soal teknis kepegawaian adalah wajar, namun ajakan pembangkangan terhadap tatanan negara sah melanggar sumpah jabatan",
                "Menyampaikan kecenderungan retorika negatif ke pimpinan untuk pembinaan berkala",
            ],
            "Membedakan kritik kebijakan prosedural yang sah dari retorika pembangkangan konstitusional mendidik pegawai menyalurkan aspirasi secara demokratis."
        ),
        _tkp(
            "Antiradikalisme",
            "Anda melihat teman dekat saat kuliah yang kini berstatus ASN mengunggah swafoto bersama simbol bendera kelompok terlarang di negara ini disertai takarir seolah mendukung perjuangan kelompok tersebut.",
            [
                "Memperingatkannya pribadi soal sumpah ASN dan melaporkan ke pengawas resmi bila menolak melepas afiliasi",
                "Mengirimkan salinan regulasi resmi pelarangan organisasi terkait beserta ketentuan kode etik netralitas ASN agar ia memahami konsekuensi hukum tindakannya",
                "Melakukan tangkapan layar bukti unggahan sebagai arsip faktual sambil mencoba berdialog mendalami alasan dan sejauh mana keterlibatannya di jaringan tersebut",
                "Berkonsultasi secara tertutup dengan pembina kepegawaian atau atasan berintegritas mengenai langkah pencegahan dan penindakan administratif yang paling tepat",
                "Menyarankan penghapusan unggahan, pelepasan afiliasi, serta ikut pembinaan",
            ],
            "Kesetiaan negara lebih tinggi daripada pertemanan: nasihat tegas pribadi + pelaporan berjenjang bila tidak bertobat mencerminkan integritas antiradikalisme sejati."
        ),
        _tkp(
            "Antiradikalisme",
            "Masyarakat di suatu kelurahan terlibat ketegangan setelah pembangunan ruang serbaguna warga dipelintir isu miring oleh oknum tidak dikenal sebagai markas pengajian atau kegiatan kelompok eksklusif tertutup.",
            [
                "Menginisiasi pertemuan terbuka lintas tokoh masyarakat bersama lurah di lokasi guna memaparkan izin resmi peruntukan gedung dan membuka jadwal kegiatan yang inklusif",
                "Mengajak tokoh agama serta perwakilan pemuda sekitar meninjau langsung proses pembangunan fasilitas tersebut agar spekulasi liar mereda dengan bukti nyata",
                "Memasang papan informasi resmi transparansi anggaran dan tata tertib pemakaian fasilitas umum yang bebas digunakan semua golongan warga secara bergiliran",
                "Berkoordinasi dengan tim keamanan lingkungan dan Forum Kerukunan Umat Beragama daerah untuk mengantisipasi provokasi lanjutan dari pihak luar kampung",
                "Mengimbau warga tidak melakukan tindakan main hakim sendiri terhadap bangunan atau pengurus proyek selagi proses klarifikasi terbuka berlangsung di balai kelurahan",
            ],
            "Transparansi terbuka di lokasi bersama tokoh lintas unsur menumpas kecurigaan yang dijadikan bahan provokasi konflik horizontal."
        ),
        _tkp(
            "Antiradikalisme",
            "Saat seleksi masuk organisasi internal kepemudaan di kantor, sebagian pengurus menyarankan penambahan pertanyaan bernada kecurigaan terhadap cara berpakaian keagamaan tertentu demi menyaring paham radikal.",
            [
                "Menolak stereotip penampilan dan mengusulkan penyaringan perilaku kerja sama serta komitmen Pancasila",
                "Mengingatkan rekan pengurus bahwa cara berpakaian merupakan hak ekspresi berkeyakinan yang tidak bisa dijadikan ukuran tunggal kecenderungan paham ekstremisme seseorang",
                "Merancang studi kasus wawancara seputar penyelesaian dilema toleransi kerja serta netralitas pelayanan publik untuk menilai karakter peserta secara adil",
                "Mengacu pada pedoman resmi badan pembinaan ideologi negara agar indikator deteksi dini tidak menyimpang menjadi prasangka diskriminatif baru",
                "Mengajak pengurus berkonsultasi dengan SDM agar rekrutmen selaras prinsip ASN",
            ],
            "Antiradikalisme yang matang membedakan indikator perilaku/ideologi penolak konstitusi dari ekspresi keagamaan sah sehingga tidak memicu diskriminasi baru."
        ),
        _tkp(
            "Antiradikalisme",
            "Seorang peserta pelatihan yang Anda dampingi menyatakan bahwa toleransi antarumat beragama hanya membuat keyakinan menjadi lemah, sehingga ia menolak bekerja dalam satu kelompok diskusi dengan rekan berbeda agama.",
            [
                "Membedakan kerja sama profesional dari akidah privat lalu mendorong kolaborasi bertahap di tim",
                "Menjelaskan prinsip profesionalisme pelayanan negara bahwa ASN mengayomi seluruh warga dan harus mampu berkolaborasi efektif dengan siapa pun di tempat kerja",
                "Meminta peserta tersebut menyimak contoh keberhasilan proyek kolaborasi lintas iman di unit lain tanpa memaksakan keyakinannya, melainkan menuntut standar kinerja profesional",
                "Mengevaluasi sikap penolakan kerja sama tersebut secara objektif dalam rubrik penilaian perilaku pelatihan sambil memberi kesempatan perbaikan melalui tugas tim",
                "Menempatkan fasilitator moderasi beragama untuk mendampingi diskusi kelompok itu",
            ],
            "Dialog konseptual memisahkan akidah privat dari etika kerja publik + ketegasan standar kolaborasi tim meluruskan paham eksklusivitas secara mendidik."
        ),
        _tkp(
            "Antiradikalisme",
            "Di tengah krisis ekonomi daerah, seorang penceramah populer di dekat kompleks perkantoran mulai menyalahkan pihak etnis tertentu sebagai dalang kesulitan warga sehingga memicu kegelisahan sebagian pekerja dan pedagang.",
            [
                "Berkoordinasi dengan aparat kewilayahan serta tokoh agama moderat untuk menggelar dialog persatuan dan edukasi fakta sosial agar warga tidak terprovokasi",
                "Mengingatkan lingkungan sekitar kantor bahwa narasi menyalahkan kelompok etnis tertentu berbahaya bagi stabilitas keamanan dan merusak ikatan sosial warga",
                "Mengajak rekan serta tetangga fokus memperkuat program solidaritas pasar lokal yang melibatkan pedagang berbagai latar belakang guna meredam ketegangan",
                "Melaporkan rekaman atau catatan materi ceramah bermuatan ujaran kebencian tersebut kepada badan kesatuan bangsa dan politik daerah sesuai saluran resmi",
                "Menjaga sikap tenang di lingkungan sekitar dan mengimbau pedagang maupun pekerja tetap menjalankan aktivitas bersama secara saling melindungi",
            ],
            "Meredam radikalisasi berbasis kambing hitam ekonomi membutuhkan koalisi lintas tokoh moderat, edukasi fakta sosial, dan pelaporan prosedural terhadap ujaran kebencian."
        ),
        _tkp(
            "Antiradikalisme",
            "Instansi Anda membuka program relawan pengajar literasi anak di daerah perbatasan, dan ada kekhawatiran orang tua setempat bahwa kurikulum pengajar luar daerah membawa muatan ajaran eksklusif tertentu.",
            [
                "Menyusun modul transparan berbasis Pancasila dan kearifan lokal serta melibatkan guru desa mendampingi",
                "Mengadakan pertemuan terbuka perkenalan seluruh relawan pengajar dengan tokoh adat dan orang tua murid sebelum kegiatan belajar mengajar pertama dimulai",
                "Menetapkan kontrak pakta integritas tertulis bagi setiap relawan bahwa seluruh aktivitas pembelajaran bebas dari materi intoleran, politik praktis, maupun doktrin eksklusif",
                "Mempersilakan orang tua atau perangkat desa hadir kapan saja mengamati jalannya kelas literasi sebagai wujud keterbukaan penuh tim pengajar",
                "Memverifikasi rekam jejak digital dan rekomendasi organisasi setiap calon relawan",
            ],
            "Membangun kepercayaan di wilayah perbatasan menuntut transparansi kurikulum, pakta integritas pengajar, dan kemitraan aktif dengan guru serta orang tua lokal."
        ),
        _tkp(
            "Antiradikalisme",
            "Anda mendapati anak buah langsung Anda diam-diam menyimpan tautan situs propaganda ekstremis pada riwayat peramban komputer kantor saat Anda membantunya memeriksa kendala akses sistem keuangan.",
            [
                "Mengamankan bukti objektif, mengonfirmasi tertutup bersama tim TI/SDM sesuai SOP agar ditangani adil",
                "Berbicara empat mata dengan pegawai tersebut secara serius tetapi tenang mengenai bahaya penggunaan perangkat negara untuk mengakses situs terlarang sekaligus menggali konteks kejadiannya",
                "Segera melaporkan temuan tersebut ke bagian keamanan TI dan inspektorat internal untuk memastikan tidak ada penyusupan malware atau penyebaran tautan di jaringan kantor",
                "Memantau perkembangan sikap dan akses kerjanya secara objektif bersama pembina kepegawaian tanpa langsung menyebarkan kabar tersebut ke rekan sekerja lain",
                "Menegaskan aturan perangkat dinas dan mengarahkan ke konseling pembinaan ideologi",
            ],
            "Keseimbangan antara prosedur audit keamanan siber instansi, perlindungan asas praduga/privasi internal (tidak menggosip), dan eskalasi pembinaan resmi."
        ),
    ],
}
