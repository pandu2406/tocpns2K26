# -*- coding: utf-8 -*-
"""75 HOTS TWK questions (15 per category x 5 categories) with plausible distractors and balanced lengths."""

import hashlib
import random

LETTERS = ["A", "B", "C", "D", "E"]


def _twk(kategori, soal, opts, kunci_idx, pembahasan):
    seed = int(hashlib.md5(soal.encode("utf-8")).hexdigest()[:8], 16)
    order = list(range(5))
    random.Random(seed).shuffle(order)
    shuffled_opts = [opts[i] for i in order]
    new_kunci_idx = order.index(kunci_idx)
    return {
        "subtest": "TWK",
        "kategori": kategori,
        "soal": soal,
        "svg": None,
        "opsi": {LETTERS[i]: shuffled_opts[i] for i in range(5)},
        "kunci": LETTERS[new_kunci_idx],
        "skor": None,
        "pembahasan": pembahasan,
        "sumber": "Soal Orisinal HOTS 2026 (KepmenPANRB No. 674/2026, UUD NRI 1945, UU No. 20/2023, EYD V)",
        "sumberLinks": [
            {"label": "Portal CAT BKN", "url": "https://cat.bkn.go.id"},
            {"label": "EYD V Kemendikbud", "url": "https://ejaan.kemdikbud.go.id"},
        ],
    }


HOTS_TWK_BANK = {
    "Nasionalisme": [
        _twk(
            "Nasionalisme",
            "Pada Kongres Perempuan Indonesia I tanggal 22–25 Desember 1928 di Yogyakarta, puluhan organisasi perempuan dari berbagai latar agama dan daerah menyatukan agenda peningkatan pendidikan dan perlindungan hak perempuan tanpa menyingkirkan identitas masing-masing. Makna historis kongres tersebut yang paling tepat membedakannya dari gerakan filantropi lokal adalah ...",
            [
                "Membangun kesadaran kolektif lintas golongan sebagai pergerakan kebangsaan",
                "Menghapuskan peran organisasi sosial keagamaan agar seluruh perkumpulan melebur dalam satu partai",
                "Menuntut pembentukan parlemen perempuan yang terpisah dari agenda politik kebangsaan pada masa itu",
                "Memusatkan kegiatan literasi hanya di kota besar Jawa agar segera mendapat pengakuan internasional",
                "Menjadikan isu kesetaraan upah buruh pabrik sebagai satu-satunya agenda resmi kongres nasional",
            ],
            0,
            "Kongres Perempuan I (22 Desember 1928) memperluas dimensi Sumpah Pemuda dari gerakan pemuda menjadi konsolidasi lintas organisasi perempuan demi kemajuan pendidikan dan hak warga secara nasional."
        ),
        _twk(
            "Nasionalisme",
            "Salah satu penyebab keruntuhan perlawanan bersenjata sebelum abad ke-20 adalah sifatnya yang terfragmentasi menurut wilayah dan bergantung pada karisma pemimpin tunggal. Di era tata kelola pemerintahan modern, risiko 'fragmentasi perjuangan' tersebut paling mungkin terulang dalam bentuk ...",
            [
                "Pemanfaatan sistem informasi terintegrasi yang memantau capaian indikator kinerja tiap unit secara berkala",
                "Ego sektoral antarinstansi yang menahan pertukaran data strategis demi menonjolkan capaian unit sendiri",
                "Pendelegasian kewenangan administratif kepada pemerintah daerah sesuai prinsip otonomi yang bertanggung jawab",
                "Kolaborasi riset antara perguruan tinggi daerah dan kementerian teknis dalam menyusun kebijakan berbasis data",
                "Penyelenggaraan musyawarah perencanaan pembangunan yang melibatkan tokoh adat beserta kelompok masyarakat sipil",
            ],
            1,
            "Ego sektoral (silo mentality) di birokrasi merupakan wujud modern fragmentasi yang menghambat sinergi nasional, mirip lemahnya persatuan pada era perjuangan kedaerahan."
        ),
        _twk(
            "Nasionalisme",
            "Indische Partij yang didirikan oleh Tiga Serangkai pada 1912 dikenal sebagai organisasi pergerakan pertama yang secara terbuka mencita-citakan kemerdekaan Hindia serta memperkenalkan konsep 'Indische nasionalisme'. Gagasan utama konsep tersebut yang paling relevan dengan prinsip kewarganegaraan Indonesia masa kini adalah ...",
            [
                "Penentuan hak keanggotaan masyarakat berdasarkan garis keturunan langsung penduduk asli pulau Jawa",
                "Pengakuan persatuan warga yang mencintai tanah air tanpa membedakan asal-usul",
                "Penolakan penuh terhadap seluruh kerja sama pendidikan modern dengan lembaga ilmiah di luar negeri",
                "Pemusatan kekuasaan ekonomi pada kelompok terpelajar agar transisi pemerintahan berlangsung lebih cepat",
                "Pemberian hak istimewa politik kepada organisasi profesi yang telah berdiri sebelum tahun kebangkitan",
            ],
            1,
            "Indische nasionalisme (Douwes Dekker, Tjipto Mangoenkoesoemo, Ki Hadjar Dewantara) bersifat inklusif: siapa pun yang memandang Indonesia sebagai tanah airnya berhak bersatu tanpa sekat ras atau keturunan."
        ),
        _twk(
            "Nasionalisme",
            "Dalam penyusunan program bantuan sosial berbasis data tunggal daerah, seorang analis kebijakan mendapati bahwa 40% desa pedalaman belum memiliki cakupan jaringan stabil sehingga warga terancam tidak tercatat saat pendaftaran dibuka secara daring penuh. Kebijakan yang paling mencerminkan nasionalisme berkeadilan adalah ...",
            [
                "Melanjutkan pendaftaran daring murni sesuai jadwal pusat agar target transformasi digital cepat tercapai",
                "Mengkombinasikan kanal daring dengan pendataan jemput bola luring agar hak warga terpencil tetap terlindungi",
                "Menunda seluruh penyaluran bantuan di provinsi tersebut sampai menara pemancar telekomunikasi selesai dibangun",
                "Menyerahkan kuota desa yang belum terhubung internet kepada wilayah perkotaan agar anggaran terserap optimal",
                "Mewajibkan kepala desa pedalaman menanggung biaya sewa perangkat satelit dari dana operasional pribadi",
            ],
            1,
            "Nasionalisme yang adil memastikan kebijakan digital tidak menyingkirkan warga 3T; pendekatan hybrid (daring + jemput bola) menjamin kesetaraan akses warga negara."
        ),
        _twk(
            "Nasionalisme",
            "Meskipun Perhimpunan Indonesia di Belanda memiliki anggota terbatas dan berada jauh dari tanah air, organisasi ini berperan sangat menentukan dalam menggeser orientasi pergerakan nasional pada dekade 1920-an. Kontribusi ideologis terbesar Perhimpunan Indonesia adalah ...",
            [
                "Menyusun taktik gerilya bersenjata serentak di pelabuhan dagang utama Hindia Belanda pada tahun 1925",
                "Merumuskan identitas 'Indonesia', kemandirian, dan sikap nonkooperasi politik",
                "Mengajukan petisi agar Hindia Belanda dijadikan provinsi otonom permanen di bawah konstitusi Kerajaan Belanda",
                "Membubarkan seluruh cabang organisasi pemuda daerah agar bergabung ke dalam serikat pelajar internasional",
                "Menetapkan penggunaan huruf Arab-Melayu sebagai aksara resmi seluruh surat kabar pergerakan nasional",
            ],
            1,
            "Melalui majalah Indonesia Merdeka (1924), Perhimpunan Indonesia (Hatta dkk.) mempopulerkan nama 'Indonesia' dan asas nonkooperasi serta kemandirian bangsa tanpa bergantung belas kasihan kolonial."
        ),
        _twk(
            "Nasionalisme",
            "Di tengah persaingan rantai pasok pangan global, pemerintah daerah menghadapi dilema antara membuka impor bahan pokok berharga lebih murah untuk menekan inflasi sesaat atau mendampingi koperasi tani lokal meningkatkan mutu pascapanen meski penyesuaian harga membutuhkan dua musim tanam. Langkah jangka menengah yang paling mencerminkan nasionalisme ekonomi adalah ...",
            [
                "Menutup total seluruh arus perdagangan lintas negara di wilayah tersebut tanpa menyiapkan cadangan pasokan daerah",
                "Mengandalkan pasokan pangan impor jangka panjang agar harga pasar daerah stabil tanpa investasi hilirisasi lokal",
                "Mengamankan pasokan transisi sekaligus berinvestasi pada hasil petani lokal",
                "Memusatkan subsidi anggaran pada ritel modern perkotaan guna mempercepat distribusi barang konsumsi harian",
                "Menghapus kewajiban pelaporan stok gudang pedagang besar agar mekanisme harga berjalan tanpa campur tangan",
            ],
            2,
            "Nasionalisme ekonomi ala Pasal 33 UUD 1945 menyeimbangkan perlindungan daya beli rakyat saat ini dengan penguatan kemandirian produksi dalam negeri secara berkelanjutan."
        ),
        _twk(
            "Nasionalisme",
            "Sejumlah media luar negeri memberitakan konflik agraria di sebuah provinsi Indonesia dengan menonjolkan narasi seolah terjadi diskriminasi sistematis terhadap masyarakat adat tanpa memuat keterangan hasil verifikasi batas peta resmi pemerintah. Respons seorang pejabat humas instansi terkait yang mencerminkan nasionalisme rasional adalah ...",
            [
                "Menyajikan data spasial, kronologi mediasi, serta peta indikatif terbuka untuk meluruskan informasi secara faktual",
                "Memblokir akses situs berita asing tersebut di jaringan internal kantor agar pegawai tidak terpengaruh opini luar",
                "Mengabaikan pemberitaan media internasional karena proses penyelesaian konflik sepenuhnya urusan internal daerah",
                "Menerbitkan pernyataan pers bernada emosional yang menuduh redaksi media asing sengaja mengganggu stabilitas negara",
                "Meminta komunitas adat membuat surat pernyataan dukungan sepihak guna meredam kritik dari pengamat internasional",
            ],
            0,
            "Nasionalisme konstruktif menghadapi kritik atau disinformasi global dengan transparansi data, bukti hukum, dan komunikasi publik berbasis fakta."
        ),
        _twk(
            "Nasionalisme",
            "Dalam proyek pengembangan perangkat lunak sistem informasi pemerintahan, tim pengembang menerima dua usulan: membeli lisensi platform tertutup luar negeri dengan biaya tahunan sangat tinggi atau mengembangkan sistem berbasis kode terbuka bersama talenta digital dalam negeri yang memerlukan waktu integrasi tiga bulan lebih lama. Pilihan paling selaras dengan kemandirian nasional adalah ...",
            [
                "Mengadopsi penuh platform tertutup berlisensi jangka panjang meski seluruh struktur data bergantung vendor luar",
                "Membangun kapasitas talenta lokal dengan arsitektur terbuka sembari menetapkan standar keamanan audit teruji",
                "Menunda digitalisasi layanan publik tanpa batas waktu hingga teknologi dalam negeri menyamai seluruh vendor global",
                "Mengalihkan seluruh pengelolaan basis data kependudukan ke penyedia cloud asing tanpa perjanjian kedaulatan data",
                "Menghentikan pengembangan sistem baru dan kembali sepenuhnya ke pencatatan arsip berbasis formulir kertas manual",
            ],
            1,
            "Membangun kemandirian teknologi dalam negeri dengan tata kelola keamanan yang teraudit mencerminkan nasionalisme modern dan kedaulatan digital bangsa."
        ),
        _twk(
            "Nasionalisme",
            "Tokoh pers nasional seperti Tirto Adhi Soerjo melalui surat kabar Medan Prijaji (1907) berperan membuka mata masyarakat tentang ketidakadilan hukum kolonial. Apabila semangat pers kebangsaan tersebut diterjemahkan dalam tugas seorang ASN penyusun informasi publik saat ini, prinsip utamanya adalah ...",
            [
                "Menyajikan informasi kinerja instansi dengan memilih hanya capaian positif guna menjaga citra pimpinan unit",
                "Menyampaikan kebijakan publik dengan bahasa jernih, akurat, serta membela hak warga atas informasi yang benar",
                "Mengunggah tanggapan cepat di media sosial pribadi sebelum proses verifikasi data internal kantor dirampungkan",
                "Membatasi akses data statistik strategis hanya bagi akademisi yang memiliki surat pengantar kementerian terkait",
                "Menggunakan istilah teknis birokrasi secara penuh dalam siaran pers agar tampak resmi di hadapan masyarakat umum",
            ],
            1,
            "Semangat Tirto Adhi Soerjo menekankan informasi yang mencerdaskan publik dan membela keadilan; bagi ASN, itu berarti keterbukaan informasi yang akurat, mudah dipahami, dan berpihak pada kebenaran."
        ),
        _twk(
            "Nasionalisme",
            "Perbedaan mendasar antara sikap nasionalisme sejati dan chauvinisme dalam konteks hubungan Indonesia dengan negara-negara di kawasan Asia Tenggara terletak pada ...",
            [
                "Kesediaan menjaga kepentingan nasional sembari menghormati kesetaraan kedaulatan dan kerja sama antarbangsa",
                "Keberanian menutup seluruh perjanjian perdagangan bebas guna melindungi sektor industri kecil dari persaingan luar",
                "Kewajiban memprioritaskan produk budaya lokal dalam setiap acara resmi kedutaan besar Republik Indonesia di luar negeri",
                "Komitmen mempertahankan batas wilayah maritim melalui diplomasi damai dan kehadiran patroli keamanan laut terpadu",
                "Kebijakan mewajibkan penguasaan bahasa Indonesia bagi seluruh tenaga kerja asing yang berinvestasi di wilayah industri",
            ],
            0,
            "Nasionalisme (cinta tanah air yang berkeadilan/internasionalisme sesuai Sila ke-2) berbeda dengan chauvinisme yang memandang bangsa sendiri lebih unggul dan merendahkan bangsa lain."
        ),
        _twk(
            "Nasionalisme",
            "Saat merumuskan kebijakan revitalisasi pasar rakyat di kota multietnis, muncul usulan desain arsitektur seragam berkonsep modern minimalis yang dinilai lebih cepat dibangun, sementara tokoh masyarakat mengusulkan integrasi motif tradisional setempat agar pelaku usaha merasa memiliki. Keputusan kepala dinas yang paling memperkuat kohesi kebangsaan adalah ...",
            [
                "Mengakomodasi elemen kearifan lokal ke dalam standar konstruksi modern agar fungsi ekonomi dan identitas menyatu",
                "Memaksakan desain modern seragam penuh tanpa konsultasi lanjutan agar lelang konstruksi tidak mundur satu pekan",
                "Menyerahkan desain pasar kepada pemenang lelang konstruksi sepenuhnya tanpa mempertimbangkan karakter budaya lokal",
                "Membangun blok kios terpisah berdasarkan asal etnis pedagang untuk memudahkan pengelolaan kebersihan tiap lorong",
                "Mengalihkan seluruh anggaran revitalisasi pasar tradisional untuk pembangunan gerai waralaba modern di pusat kota",
            ],
            0,
            "Mengharmonikan efisiensi modern dengan identitas budaya lokal memperkuat rasa memiliki dan persatuan masyarakat majemuk tanpa mengorbankan standar teknis."
        ),
        _twk(
            "Nasionalisme",
            "Banyak inovasi teknologi tepat guna hasil riset mahasiswa Indonesia berhenti pada tahap prototipe karena kurangnya dukungan sertifikasi dan hilirisasi. Dalam kerangka penguatan nasionalisme berbasis daya saing bangsa, intervensi pemerintah yang paling strategis adalah ...",
            [
                "Menghubungkan riset kampus dengan skema uji standar, perlindungan paten, serta pengadaan katalog inovasi nasional",
                "Menginstruksikan seluruh perguruan tinggi menghentikan riset terapan dan berfokus penuh pada penerbitan buku ajar",
                "Membeli paten teknologi jadi dari luar negeri untuk dibagikan kepada mahasiswa agar menghemat waktu penelitian awal",
                "Mewajibkan seluruh UMKM memakai prototipe riset mahasiswa meskipun belum melewati uji kelayakan keselamatan pasar",
                "Membatasi kerja sama penelitian antara universitas negeri dan sektor industri agar hasil riset tidak bersifat komersial",
            ],
            0,
            "Hilirisasi inovasi melalui standardisasi, perlindungan HKI, dan afirmasi pengadaan e-katalog mendorong kemandirian ilmu pengetahuan dan teknologi nasional."
        ),
        _twk(
            "Nasionalisme",
            "Ketika melaksanakan sensus penduduk di wilayah perbatasan yang sebagian warganya sehari-hari bertransaksi menggunakan mata uang negara tetangga akibat keterbatasan akses transportasi darat, sikap petugas pengumpul data yang paling mencerminkan nasionalisme konstruktif adalah ...",
            [
                "Mendata warga secara akurat sekaligus melaporkan kondisi akses infrastruktur wilayah",
                "Menegur warga secara keras di tempat karena masih menggunakan alat tukar negara tetangga dalam transaksi harian",
                "Mengecualikan rumah tangga perbatasan dari cakupan pendataan resmi hingga infrastruktur jalan selesai dibangun penuh",
                "Meminta aparat desa menukar seluruh uang warga secara mendadak sebelum proses wawancara kuesioner sensus dimulai",
                "Mencatat perkiraan jumlah penduduk berdasarkan data tahun lalu tanpa mengunjungi langsung dusun yang sulit diakses",
            ],
            0,
            "Pendataan presisi di wilayah perbatasan menjadi bukti kehadiran negara; mencatat fakta lapangan untuk perumusan kebijakan pembangunan merupakan bentuk nasionalisme substantif."
        ),
        _twk(
            "Nasionalisme",
            "Gagasan 'Trisakti' yang dicetuskan Bung Karno menegaskan pentingnya kedaulatan politik, kemandirian ekonomi, dan kepribadian dalam kebudayaan. Dalam konteks transformasi birokrasi 2026, perwujudan pilar ketiga ('kepribadian dalam kebudayaan') paling tepat tercermin melalui ...",
            [
                "Penolakan penggunaan perangkat lunak manajemen kerja global agar budaya kerja tradisional tetap terjaga murni",
                "Pengembangan etos pelayanan yang memadukan profesionalisme modern dengan nilai gotong royong serta kearifan lokal",
                "Kewajiban mengenakan pakaian adat setiap hari kerja tanpa memperhatikan kesesuaian tugas teknis di lapangan terbuka",
                "Penggantian seluruh istilah teknologi informasi dalam dokumen resmi dengan kosakata bahasa daerah masing-masing",
                "Penyelenggaraan festival seni tahunan instansi sebagai indikator utama pencapaian reformasi birokrasi di daerah",
            ],
            1,
            "Kepribadian dalam kebudayaan berarti tetap berakar pada nilai luhur bangsa (gotong royong, keramahan, integritas) sambil mengadopsi tata kelola kerja modern yang profesional."
        ),
        _twk(
            "Nasionalisme",
            "Pada masa perjuangan mempertahankan kemerdekaan 1945–1949, diplomasi beras Indonesia ke India (1946) tetap dilakukan pemerintah RI meski kondisi logistik dalam negeri sendiri masih terbatas. Pelajaran strategis dari peristiwa tersebut bagi politik luar negeri Indonesia masa kini adalah ...",
            [
                "Solidaritas kemanusiaan internasional yang terukur justru memperkuat posisi tawar dan pengakuan kedaulatan bangsa",
                "Bantuan kemanusiaan ke luar negeri hanya boleh diberikan apabila seluruh target surplus pangan nasional berlipat ganda",
                "Kebijakan luar negeri sebaiknya berfokus pada perjanjian militer rahasia dibandingkan kerja sama pangan atau budaya",
                "Pengiriman bantuan pangan ke negara lain tidak memiliki dampak politik apa pun terhadap dukungan forum internasional",
                "Negara berkembang seharusnya menunda seluruh hubungan diplomatik multilateral hingga mencapai pendapatan per kapita tinggi",
            ],
            0,
            "Diplomasi beras 1946 membuktikan politik luar negeri bebas aktif dan solidaritas antarbangsa mampu mematahkan blokade diplomatik serta menggalang dukungan internasional atas kedaulatan RI."
        ),
    ],
    "Integritas": [
        _twk(
            "Integritas",
            "Seorang Pejabat Pembuat Komitmen (PPK) menerima bingkisan parsel hari raya senilai Rp1.200.000 yang dikirim ke rumah pribadinya oleh direktur perusahaan penyedia alat tulis kantor, dua pekan setelah proses serah terima barang selesai tanpa penyimpangan kontrak. Berdasarkan ketentuan penanganan gratifikasi (UU Tipikor & Peraturan KPK), tindakan paling tepat adalah ...",
            [
                "Menerima bingkisan karena dikirim ke rumah pribadi di luar jam dinas dan kontrak pengadaan telah selesai sah",
                "Menolak atau melapor ke UPG/KPK paling lambat 30 hari kerja sejak diterima",
                "Membagikan isi parsel kepada petugas keamanan kompleks perumahan agar tidak dinikmati sendiri oleh keluarga",
                "Mengembalikan separuh nilai bingkisan secara tunai agar hubungan baik dengan mitra penyedia tetap terjaga wajar",
                "Mencatat penerimaan barang tersebut di buku tamu pribadi tanpa perlu melapor selama nilainya di bawah lima juta",
            ],
            1,
            "Sesuai Pasal 12B dan 12C UU No. 31/1999 jo. UU No. 20/2001, gratifikasi yang berhubungan dengan jabatan wajib ditolak atau dilaporkan kepada KPK (atau UPG instansi) paling lambat 30 hari kerja sejak tanggal diterima."
        ),
        _twk(
            "Integritas",
            "Dalam evaluasi kinerja triwulanan, atasan langsung meminta Anda menyesuaikan angka capaian indikator layanan agar tampak memenuhi target 100%, dengan alasan kekurangan sebesar 3% disebabkan gangguan jaringan pusat di luar kendali unit Anda. Sikap berintegritas yang paling tepat adalah ...",
            [
                "Menyesuaikan angka menjadi 100% atas perintah atasan asalkan melampirkan catatan singkat kendala teknis dalam arsip pribadi",
                "Menyajikan angka capaian riil 97% disertai analisis objektif penyebab kendala jaringan sebagai dasar perbaikan sistemik",
                "Menghapus sampel hari kerja saat jaringan terganggu dari pembagi perhitungan sehingga rasio otomatis terbaca 100%",
                "Menolak laporan secara terbuka melalui forum grup pegawai lintas instansi agar pimpinan pusat mengetahui tekanan tersebut",
                "Menyerahkan penyusunan angka akhir sepenuhnya kepada staf kontrak baru agar Anda tidak terlibat dalam pengesahan data",
            ],
            1,
            "Integritas data menuntut kejujuran fakta dalam pelaporan kinerja. Menyajikan angka riil 97% beserta catatan kendala teknis menjaga akuntabilitas sekaligus memberi umpan balik sah bagi perbaikan sistem."
        ),
        _twk(
            "Integritas",
            "Anda ditunjuk menjadi anggota tim penguji seleksi penyedia jasa konsultansi. Saat menelaah berkas penawaran, Anda mendapati perusahaan peringkat nilai teknis tertinggi ternyata dimiliki oleh saudara sepupu pasangan Anda, meski ia mendaftar sesuai prosedur tanpa pernah menghubungi Anda. Tindakan paling berintegritas adalah ...",
            [
                "Tetap menilai berkas tersebut secara objektif sesuai rubrik tanpa memberi tahu ketua panitia agar proses tidak tertunda",
                "Melapor tertulis kepada ketua panitia dan menarik diri dari penilaian peserta itu",
                "Secara langsung menurunkan skor proposal perusahaan tersebut sebesar 15% agar panitia lain tidak menduga adanya kolusi",
                "Meminta saudara sepupu pasangan Anda membatalkan penawaran melalui telepon pribadi demi menghindari isu ketidaknetralan",
                "Mengalihkan seluruh hasil penelaahan ke sistem penilaian otomatis tanpa mencatat hubungan kekerabatan dalam berita acara",
            ],
            1,
            "Conflict of interest tetap wajib dideklarasikan meskipun tidak ada intervensi. Mengungkapkan benturan kepentingan dan menarik diri (recusal) dari penilaian peserta terkait menjaga integritas prosedural."
        ),
        _twk(
            "Integritas",
            "Di bawah ini terdapat lima skenario perilaku pegawai di instansi pemerintah. Manakah yang paling akurat menunjukkan perbedaan antara 'kepatuhan administratif' semata dengan 'integritas substantif' seorang ASN?",
            [
                "Mengisi daftar hadir elektronik tepat pukul 07.30 WIB setiap hari lalu menunda penyelesaian berkas warga hingga sore",
                "Melengkapi seluruh dokumen SPJ perjalanan dinas sebelum batas waktu tanpa memeriksa kesesuaian bukti riil penginapan",
                "Melaporkan kelebihan pengembalian dana perjalanan dinas ke kas negara meski seluruh bukti kuitansi sudah dinyatakan lengkap",
                "Menghadiri seluruh rapat koordinasi mingguan tepat waktu meskipun tidak pernah membaca materi rancangan kebijakan yang dibahas",
                "Membuat tembusan surat resmi berurutan sesuai tata naskah dinas meski isi kegiatan tidak dilaksanakan secara penuh",
            ],
            2,
            "Integritas substantif terlihat saat seseorang tetap jujur mengembalikan uang negara meskipun tidak ada celah kesalahan administratif yang akan terdeteksi pemeriksa."
        ),
        _twk(
            "Integritas",
            "Seorang ASN pengelola pengadaan barang/jasa menemukan indikasi kuat bahwa spesifikasi teknis paket pengadaan sengaja dikerucutkan oleh pejabat senior agar hanya satu merek tertentu yang lolos. Sebelum membocorkan dokumen pengadaan ke ruang publik secara sepihak, mekanisme berintegritas yang paling tepat ditempuh adalah ...",
            [
                "Melaporkan temuan beserta bukti dukung awal melalui kanal Sistem Pengaduan Internal (Whistleblowing System) yang aman",
                "Mengunggah tangkapan layar draf spesifikasi teknis ke forum diskusi publik anonim agar mendapat tekanan warganet",
                "Mengikuti arahan spesifikasi teknis tersebut selama seluruh tanda tangan persetujuan berada di atas nama pejabat senior",
                "Mengubah angka spesifikasi merek di malam hari tanpa berita acara rapat panitia sebelum dokumen diunggah ke portal lelang",
                "Mengundurkan diri dari seluruh kepanitiaan tanpa menyampaikan catatan keberatan tertulis dalam risalah pembahasan teknis",
            ],
            0,
            "Whistleblowing System (WBS) internal atau APIP/KPK adalah saluran resmi yang melindungi kerahasiaan pelapor serta menjaga keabsahan pembuktian hukum."
        ),
        _twk(
            "Integritas",
            "Dalam masa kampanye pemilihan kepala daerah, seorang rekan ASN mengunggah ulang materi promosi visi salah satu bakal calon di grup obrolan warga RT menggunakan akun pribadi di luar jam kantor, dengan alasan ia memiliki hak pilih sebagai warga negara. Apabila Anda menjadi mentornya, penjelasan hukum yang paling akurat sesuai UU No. 20 Tahun 2023 adalah ...",
            [
                "ASN tetap berhak memilih di bilik suara, namun dilarang memihak termasuk di media sosial",
                "ASN diperbolehkan mempromosikan calon kepala daerah di grup tertutup selama dilakukan di hari libur dan tanpa atribut dinas",
                "Larangan netralitas ASN hanya berlaku bagi pejabat pimpinan tinggi serta camat yang bersentuhan langsung dengan daftar pemilih",
                "Penayangan ulang materi kampanye tidak melanggar disiplin pegawai apabila tidak disertai ajakan memilih dengan kalimat eksplisit",
                "Netralitas ASN cukup dibuktikan dengan tidak hadir pada rapat terbuka kampanye pasangan calon di lapangan umum daerah",
            ],
            0,
            "UU No. 20/2023 dan ketentuan netralitas ASN menegaskan ASN bebas dari pengaruh dan intervensi semua golongan/parpol; hak pilih hanya digunakan di bilik suara, bukan dipromosikan di media sosial meski di luar jam kerja."
        ),
        _twk(
            "Integritas",
            "Dalam penyusunan Laporan Harta Kekayaan Penyelenggara Negara (LHKPN) dan SPT tahunan, seorang kepala bidang baru menyadari adanya aset tanah warisan yang belum dicantumkan tahun lalu karena dokumen sertifikat masih berada di notaris keluarga. Tindakan yang mencerminkan prinsip integritas dan akuntabilitas adalah ...",
            [
                "Melakukan pembetulan pelaporan secara proaktif pada periode berjalan dengan melampirkan penjelasan status alas hak warisan",
                "Menunda pencantuman aset tersebut hingga proses balik nama selesai sepenuhnya agar tidak menimbulkan pertanyaan pemeriksa",
                "Mencantumkan aset hanya pada catatan internal keluarga karena harta warisan tidak berasal dari penghasilan jabatan dinas",
                "Menunggu hasil pemeriksaan kepatuhan dari inspektorat terlebih dahulu sebelum mengajukan pembaruan daftar kekayaan resmi",
                "Menghibahkan sementara hak pengelolaan tanah di atas kertas kepada kerabat non-ASN supaya kewajiban pelaporan tetap sederhana",
            ],
            0,
            "Integritas pelaporan kekayaan menuntut keterbukaan proaktif; pembetulan/pembaruan disertai keterangan status hukum membuktikan itikad baik dan akuntabilitas pejabat."
        ),
        _twk(
            "Integritas",
            "Panitia acara sosialisasi instansi memiliki sisa anggaran konsumsi sebesar Rp3.500.000 karena jumlah peserta yang hadir lebih sedikit dari daftar undangan. Sebagian panitia mengusulkan membuat kuitansi fiktif sebesar pagu awal agar dana sisa bisa dipakai untuk makan bersama panitia di akhir pekan. Sikap Anda selaku bendahara kegiatan adalah ...",
            [
                "Menolak rekayasa kuitansi dan menyusun pertanggungjawaban sesuai pengeluaran riil sehingga sisa dana kembali ke kas negara",
                "Menyetujui pemakaian sisa dana untuk jamuan panitia sepanjang seluruh kuitansi berasal dari rumah makan berbadan hukum resmi",
                "Membelanjakan sisa dana menjadi barang suvenir tambahan pada hari berikutnya dengan tanggal mundur di nota pembelian",
                "Membagikan sisa dana sebagai honor lembur tambahan panitia tanpa menerbitkan surat keputusan pembagian tugas lembur",
                "Menyimpan uang sisa tersebut sebagai dana taktis darurat divisi di luar rekening resmi bendahara pengeluaran instansi",
            ],
            0,
            "Rekayasa kuitansi (fiktif/mark-up) termasuk tindak pidana korupsi dan pelanggaran integritas berat. Pertanggungjawaban keuangan negara wajib berbasis realita (at cost / riil)."
        ),
        _twk(
            "Integritas",
            "Sembilan nilai dasar antikorupsi KPK mencakup aspek inti (jujur, mandiri, tanggung jawab), etos kerja (kerja keras, sederhana, berani), dan sikap (disiplin, peduli, adil). Seorang pegawai tetap menolak praktik pemotongan dana perjalanan dinas staf lapangan meskipun ia terancam dimutasi ke unit kerja yang kurang populer. Sikap tersebut paling kuat merepresentasikan dimensi ...",
            [
                "Keberanian dan keadilan dalam menjaga hak pihak lain dari penyalahgunaan wewenang",
                "Kesederhanaan dan kemandirian dalam mengatur pengeluaran operasional pribadi sehari-hari",
                "Kepedulian sosial dan kerja keras dalam menyelesaikan target administrasi rutin unit kerja",
                "Disiplin administratif dan ketelitian dalam menyusun urutan lampiran bukti pengeluaran kantor",
                "Kemandirian teknis dalam mengoperasikan aplikasi keuangan tanpa bantuan tenaga pengelola lain",
            ],
            0,
            "Berani mengambil risiko pribadi (ancaman mutasi) demi membela kebenaran dan menjaga hak staf secara adil merupakan inti nilai Keberanian dan Keadilan dalam integritas antikorupsi."
        ),
        _twk(
            "Integritas",
            "Untuk mempermudah warga mengurus izin usaha tanpa harus antre berulang kali, rekan kerja Anda menawarkan jasa 'pendampingan cepat' di luar jam kantor dengan meminta imbalan sukarela Rp100.000 per berkas sebagai pengganti biaya fotokopi dan bensin pribadi. Dari sudut pandang integritas ASN, praktik tersebut keliru karena ...",
            [
                "Membuka celah konflik kepentingan dan pungutan liar dari wewenang akses internal",
                "Membuat beban listrik ruang pelayanan meningkat apabila pengurusan dokumen tambahan dikerjakan pada sore hari",
                "Mengurangi pendapatan pelaku usaha fotokopi swasta yang berada di sekitar halaman kompleks perkantoran dinas",
                "Menyebabkan rekan kerja kelelahan fisik sehingga kurang fokus saat mengikuti upacara apel rutin keesokan paginya",
                "Mengubah sistem arsip manual kantor karena berkas masuk di luar urutan pencatatan loket pendaftaran umum",
            ],
            0,
            "Memungut imbalan atas proses yang berkaitan dengan kewenangan instansi—meski disebut sukarela dan di luar jam kerja—termasuk pungutan liar dan penyalahgunaan akses jabatan."
        ),
        _twk(
            "Integritas",
            "Seorang mahasiswa magang di unit layanan data tidak sengaja menghapus sebagian tabel rekap harian sebelum pencadangan otomatis berjalan. Karena sistem log tidak mencatat identitas pengubah secara spesifik, Anda sebagai pembimbing lapangan sebenarnya bisa membiarkan kejadian itu dianggap gangguan server biasa. Tindakan berintegritas yang paling tepat adalah ...",
            [
                "Mengakui insiden kesalahan prosedur secara jujur kepada kepala seksi, lalu memulihkan data dan memperketat hak akses",
                "Membiarkan insiden tercatat sebagai gangguan server rutin agar reputasi mahasiswa bimbingan tetap bersih di laporan akhir",
                "Meminta mahasiswa magang mengganti angka tabel secara perkiraan cepat tanpa melaporkan insiden penghapusan ke pengelola basis data",
                "Menghentikan seluruh kegiatan praktik kerja mahasiswa tersebut secara sepihak pada hari itu juga tanpa evaluasi sistem akses",
                "Membuat salinan tabel dari arsip bulan lalu lalu menimpanya langsung tanpa pemberitahuan kepada koordinator pengolahan data",
            ],
            0,
            "Tanggung jawab dan kejujuran dalam insiden teknis (post-mortem tanpa saling lempar kesalahan) justru memungkinkan pemulihan data akurat dan perbaikan kontrol akses."
        ),
        _twk(
            "Integritas",
            "Dalam penegakan budaya integritas di organisasi publik, sering muncul ketegangan antara 'loyalitas personal kepada pimpinan' dan 'kesetiaan pada peraturan perundang-undangan'. Ketika pimpinan meminta staf menandatangani berita acara pemeriksaan barang yang fisik barangnya baru tiba separuh di gudang, kedudukan hierarki loyalitas ASN yang benar adalah ...",
            [
                "Kepatuhan terhadap kebenaran fakta dan hukum berada di atas loyalitas perintah atasan yang melanggar aturan",
                "Perintah langsung atasan berwenang wajib dijalankan terlebih dahulu baru diajukan nota keberatan satu bulan kemudian",
                "Keputusan bersama rapat divisi internal dapat mengesampingkan sementara syarat fisik dalam berita acara pemeriksaan barang",
                "Penandatanganan berkas diperbolehkan sepanjang vendor memberikan surat jaminan pengiriman lanjutan bermeterai cukup",
                "Loyalitas terhadap pimpinan lebih diutamakan apabila proyek tersebut mendukung indikator strategis tahunan instansi",
            ],
            0,
            "ASN setia kepada Pancasila, UUD 1945, dan hukum yang sah; perintah atasan yang melawan hukum tidak mengikat secara sah dan wajib ditolak secara santun serta terdokumentasi."
        ),
        _twk(
            "Integritas",
            "Sebuah instansi melarang penggunaan kendaraan dinas operasional untuk keperluan mudik pribadi, tetapi seorang pejabat senior beralasan bahwa memakai mobil dinas saat libur lebaran justru menghemat anggaran pemeliharaan karena mesin tetap dipanaskan sekaligus memudahkan pemantauan wilayah sewaktu-waktu. Penilaian integritas atas argumen tersebut adalah ...",
            [
                "Rasionalisasi keliru karena fasilitas negara semata-mata untuk tugas dinas resmi",
                "Penggunaan mobil dinas untuk perjalanan keluarga dapat dibenarkan apabila seluruh biaya bahan bakar dan tol ditanggung pribadi",
                "Pemanfaatan aset kantor di hari libur sah dilakukan sepanjang kendaraan tetap terparkir di rumah dinas saat tidak bepergian",
                "Larangan tersebut hanya mengikat pegawai pelaksana fungsional sedangkan pejabat struktural memiliki diskresi penuh atas aset",
                "Kebijakan penggunaan kendaraan dinas bergantung sepenuhnya pada kelonggaran jadwal pengemudi kantor saat musim libur nasional",
            ],
            0,
            "Rasionalisasi (mencari pembenaran) merupakan salah satu elemen fraud triangle. Aset negara tidak boleh dipakai untuk kepentingan pribadi di luar tugas resmi."
        ),
        _twk(
            "Integritas",
            "Anda menemukan rekan kerja satu tim mencantumkan nama Anda pada daftar penerima honorarium kegiatan pengawasan lapangan, padahal pada tanggal tersebut Anda sedang bertugas dinas luar kota dan tidak terlibat dalam verifikasi itu. Langkah yang paling tepat menunjukkan integritas adalah ...",
            [
                "Segera meminta panitia mencoret nama Anda dari daftar dan mengembalikan dana jika terlanjur masuk ke rekening pribadi",
                "Menerima honorarium tersebut karena nama Anda tercantum sah di surat tugas awal sebelum jadwal penugasan dinas luar berubah",
                "Mendiamkan pencairan honorarium tersebut lalu menyalurkan seluruh nilainya untuk sumbangan kegiatan sosial di lingkungan kantor",
                "Meminta rekan lain menggantikan tanda tangan daftar hadir agar kelengkapan dokumen pencairan honor tidak dinilai cacat administrasi",
                "Menunggu pemeriksaan rutin dari auditor internal akhir tahun sebelum mengajukan konfirmasi status keterlibatan kegiatan lapangan",
            ],
            0,
            "Menerima honorarium atas pekerjaan yang tidak dilakukan adalah penerimaan tidak sah yang merugikan keuangan negara. Proaktif mengoreksi daftar/mengembalikan dana wajib dilakukan."
        ),
        _twk(
            "Integritas",
            "Perbedaan mendasar antara penerapan nilai 'kesederhanaan' dalam integritas ASN dengan pembatasan hak ekonomi pribadi di era media sosial adalah ...",
            [
                "Menghindari gaya hidup pamer kekayaan (flexing) yang mencederai kepercayaan publik meski kemampuan finansialnya legal",
                "Menolak menerima tunjangan kinerja penuh sesuai kelas jabatan guna menunjukkan keteladanan hidup prihatin kepada warga",
                "Melarang anggota keluarga pegawai memiliki usaha perdagangan resmi agar tidak menimbulkan persepsi kepemilikan aset besar",
                "Menghapus seluruh akun media sosial pribadi sehingga masyarakat tidak mengetahui aktivitas keseharian pejabat layanan publik",
                "Menggunakan pakaian kerja yang sama setiap tahun tanpa mengganti seragam meski anggaran perlengkapan dinas tersedia resmi",
            ],
            0,
            "Nilai kesederhanaan ASN (dan larangan flexing) bertujuan menjaga kepekaan sosial dan kepercayaan masyarakat terhadap aparatur negara, bukan melarang kepemilikan harta yang sah."
        ),
    ],
    "Bela Negara": [
        _twk(
            "Bela Negara",
            "Berdasarkan UU Nomor 23 Tahun 2019 tentang Pengelolaan Sumber Daya Nasional untuk Pertahanan Negara, pengerahan Komponen Cadangan dalam menghadapi ancaman militer memiliki mekanisme konstitusional tertentu. Pernyataan yang paling tepat mengenai kedudukan dan pengerahan Komponen Cadangan adalah ...",
            [
                "Bersifat sukarela setelah pelatihan dasar dan hanya dapat dimobilisasi Presiden dengan persetujuan DPR",
                "Bersifat wajib bagi seluruh ASN fungsional dan langsung dikerahkan oleh menteri pertahanan tanpa persetujuan parlemen",
                "Menggantikan peran Komponen Utama di wilayah perbatasan darat ketika masa damai berlangsung secara permanen",
                "Dapat dimobilisasi secara mandiri oleh kepala daerah tingkat provinsi untuk mengatasi konflik sosial lokal terbatas",
                "Berstatus aktif penuh sepanjang tahun sebagai pasukan reguler dengan anggaran gaji pokok terpisah dari sipil",
            ],
            0,
            "Menurut UU No. 23/2019, Komponen Cadangan bersifat sukarela (tidak wajib seperti wajib militer), dan mobilisasinya ditetapkan Presiden dengan persetujuan DPR (untuk ancaman militer/hibrida)."
        ),
        _twk(
            "Bela Negara",
            "Sebuah pusat data pelayanan publik nasional mengalami upaya serangan siber (ransomware) terkoordinasi yang mencoba mengenkripsi arsip kependudukan tepat menjelang masa pemutakhiran data pemilih. Apabila Anda berperan sebagai pranata komputer instansi, tindakan pertama yang paling mencerminkan bela negara berbasis profesi adalah ...",
            [
                "Mengisolasi segmen jaringan terdampak, mengamankan cadangan luring, dan melapor ke tim tanggap insiden (CSIRT/BSSN)",
                "Membayar tebusan digital secepatnya menggunakan dana kas unit agar akses basis data warga langsung pulih hari itu juga",
                "Mempublikasikan detail celah kerentanan server instansi di forum terbuka agar komunitas daring ikut menguji ketahanan sistem",
                "Menonaktifkan permanen seluruh layanan digital instansi selama satu bulan penuh sambil menunggu pengadaan server baru",
                "Mengabaikan peringatan log anomali selama halaman beranda situs web instansi masih terlihat tampil normal oleh pengunjung",
            ],
            0,
            "Dalam doktrin Sishankamrata modern, menjaga kedaulatan dan integritas data strategis negara melalui respons insiden siber sesuai SOP (isolasi, backup aman, koordinasi BSSN/CSIRT) adalah wujud nyata bela negara."
        ),
        _twk(
            "Bela Negara",
            "Serangan disinformasi terstruktur di platform digital yang sengaja membenturkan sentimen antaretnis untuk merusak legitimasi penyelenggaraan pemilu termasuk kategori 'ancaman nonmiliter berdimensi ideologi dan informasi'. Strategi bela negara paling efektif yang dapat dilakukan warga dan ASN secara berimbang adalah ...",
            [
                "Memperkuat literasi verifikasi fakta, menyebarluaskan narasi pemersatu berbasis bukti, dan melapor lewat kanal resmi",
                "Membentuk kelompok patroli opini anonim untuk menyerang balik akun penyebar isu memakai narasi emosional serupa",
                "Mendorong pemutusan akses internet penuh di seluruh kabupaten selama masa tahapan verifikasi suara berlangsung",
                "Menghindari seluruh pembahasan mengenai kebangsaan dan keragaman budaya di ruang publik maupun forum diskusi warga",
                "Menghapus seluruh kolom komentar masyarakat pada kanal resmi instansi agar tidak ada kritik mengenai layanan negara",
            ],
            0,
            "Ancaman perang informasi/kognitif diatasi lewat ketahanan literasi digital masyarakat, klarifikasi berbasis fakta, serta pelaporan melalui mekanisme hukum tanpa memicu polarisasi balik."
        ),
        _twk(
            "Bela Negara",
            "Di wilayah kepulauan terluar, nelayan lokal menemukan perangkat pemantau bawah laut tak berizin yang diduga melakukan pemetaan ilegal alur laut kepulauan Indonesia (ALKI). Langkah nelayan dan aparat sipil setempat yang paling tepat mencerminkan prinsip Sistem Pertahanan dan Keamanan Rakyat Semesta (Sishankamrata) adalah ...",
            [
                "Mengamankan titik koordinat penemuan, tidak merusak barang bukti, dan segera berkoordinasi dengan otoritas TNI AL/Bakamla",
                "Membongkar komponen elektronik perangkat tersebut untuk dijual kembali guna membantu biaya operasional nelayan setempat",
                "Menenggelamkan kembali perangkat tersebut ke perairan dalam agar tidak memicu ketegangan diplomatik di perbatasan laut",
                "Mengunggah foto jarak dekat bagian dalam perangkat beserta koordinat taktis ke media sosial pribadi untuk menarik perhatian publik",
                "Membiarkan perangkat tetap berada di jalur penangkapan ikan sampai tim ekspedisi penelitian internasional datang memeriksanya",
            ],
            0,
            "Sishankamrata memadukan kewaspadaan sipil (melaporkan temuan & menjaga barang bukti) dengan wewenang Komponen Utama (TNI AL/Bakamla) dalam menjaga kedaulatan maritim."
        ),
        _twk(
            "Bela Negara",
            "Ketergantungan penuh suatu daerah pada satu pemasok tunggal benih dan pupuk impor menyebabkan krisis produksi saat rantai pasok global terganggu. Upaya penyuluh pertanian daerah memetakan varietas benih adaptif lokal bersama petani merupakan implementasi nilai bela negara pada aspek ...",
            [
                "Kemandirian ekonomi serta ketahanan pangan nasional untuk mengurangi kerentanan strategis dari guncangan eksternal",
                "Mobilisasi komponen cadangan bersenjata untuk mengamankan seluruh gudang distribusi sarana produksi pertanian di daerah",
                "Penghentian total riset agronomi internasional agar petani daerah hanya menanam varietas tradisional tanpa pembaruan teknologi",
                "Penyeragaman seluruh jenis komoditas tanaman pangan di tiap provinsi menjadi satu tanaman unggulan ekspor nasional",
                "Pembatasan hak kepemilikan lahan pertanian produktif hanya bagi koperasi yang dibentuk langsung oleh pemerintah provinsi",
            ],
            0,
            "Ketahanan pangan dan kemandirian teknologi lokal merupakan bagian krusial dari pertahanan nonmiliter guna menopang ketahanan nasional."
        ),
        _twk(
            "Bela Negara",
            "Lima nilai dasar Bela Negara meliputi: cinta tanah air, kesadaran berbangsa dan bernegara, setia pada Pancasila sebagai ideologi negara, rela berkorban untuk bangsa dan negara, serta kemampuan awal bela negara. Seorang guru ASN di daerah terpencil yang tetap membuka kelas literasi darurat pascabencana dengan memanfaatkan gedung balai desa meski rumah pribadinya ikut terdampak banjir paling menonjol mencerminkan nilai ...",
            [
                "Rela berkorban untuk bangsa dan negara serta kemampuan awal menjaga keberlangsungan layanan pendidikan",
                "Penguasaan teknologi pertahanan siber mutakhir dalam melindungi sistem informasi kementerian pendidikan pusat",
                "Penolakan seluruh bantuan relawan luar daerah agar masyarakat desa segera terbiasa menyelesaikan krisis secara mandiri",
                "Kepatuhan pada hierarki komando militer daerah dalam mengatur jadwal pembagian logistik pangan di posko pengungsian",
                "Upaya memperjuangkan tunjangan risiko bencana khusus sebelum kegiatan belajar mengajar sementara kembali dimulai",
            ],
            0,
            "Mengutamakan hak belajar anak-anak korban bencana meskipun dirinya juga terdampak menunjukkan pengorbanan pribadi demi kepentingan publik dan keberlangsungan bangsa."
        ),
        _twk(
            "Bela Negara",
            "Pasal 27 ayat (3) dan Pasal 30 ayat (1) UUD NRI 1945 sama-sama mengatur kewajiban warga negara terhadap negara. Perbedaan fokus konseptual paling akurat antara kedua ketentuan tersebut terletak pada ...",
            [
                "Pasal 27 ayat (3) menekankan upaya bela negara secara luas, sedangkan Pasal 30 ayat (1) fokus pada pertahanan dan keamanan",
                "Pasal 27 ayat (3) hanya mengikat warga sipil non-ASN, sedangkan Pasal 30 ayat (1) hanya berlaku bagi TNI dan Polri aktif",
                "Pasal 27 ayat (3) mengatur mobilisasi komponen cadangan bersenjata, sedangkan Pasal 30 ayat (1) mengatur pemungutan pajak negara",
                "Pasal 27 ayat (3) membatasi peran bela negara di masa perang, sedangkan Pasal 30 ayat (1) hanya berlaku pada kondisi damai",
                "Pasal 27 ayat (3) menyerahkan pertahanan kepada swasta, sedangkan Pasal 30 ayat (1) mengatur kerja sama pertahanan di tingkat ASEAN",
            ],
            0,
            "Pasal 27 ayat (3) berada di bab Warga Negara (hak & kewajiban pembelaan negara dalam arti luas, termasuk profesi); Pasal 30 ayat (1) berada di bab Pertahanan dan Keamanan Negara."
        ),
        _twk(
            "Bela Negara",
            "Pada tahun 2026, ancaman pencurian identitas digital dan penipuan rekayasa sosial (phishing) meningkat tajam terhadap pengguna layanan publik daerah. Inisiatif pengelola aplikasi daerah merancang autentikasi berlapis, edukasi keamanan pengguna, dan enkripsi data warga merupakan bentuk bela negara karena ...",
            [
                "Melindungi warga negara dan kedaulatan aset informasi publik dari kejahatan transnasional di ruang siber",
                "Membuktikan seluruh perangkat keras buatan luar negeri tidak aman digunakan dalam infrastruktur jaringan perkantoran",
                "Menghapus kewajiban pengguna mengingat kata sandi pribadinya karena seluruh verifikasi dialihkan ke petugas loket",
                "Menggantikan peran aparat penegak hukum dalam menindak pelaku penipuan digital lintas batas negara secara mandiri",
                "Membatasi akses masyarakat umum terhadap layanan pengaduan daring hanya pada hari dan jam kerja pegawai negeri",
            ],
            0,
            "Melindungi segenap bangsa Indonesia (tujuan negara dalam Pembukaan UUD 1945 alinea IV) di era digital mencakup perlindungan data pribadi warga dan keamanan infrastruktur informasi publik."
        ),
        _twk(
            "Bela Negara",
            "Dalam penyusunan Rencana Kontingensi Bencana Alam di kabupaten rawan gempa dan banjir bandang, pelibatan karang taruna, relawan desa tangguh bencana, PMI, dan tenaga teknis pemda secara terpadu mencerminkan hakikat bela negara berupa ...",
            [
                "Kesiapsiagaan awal bela negara lintas komponen masyarakat dalam meminimalkan korban jiwa dan menjaga ketahanan wilayah",
                "Pengalihan tanggung jawab penuh penyelamatan korban bencana dari pemerintah pusat kepada organisasi pemuda desa",
                "Pembentukan satuan bersenjata tingkat kecamatan untuk menggantikan peran kepolisian selama masa tanggap darurat berlangsung",
                "Penyeragaman seluruh anggaran pembangunan desa hanya untuk pembelian peralatan evakuasi air serta tenda darurat",
                "Penutupan akses relawan kemanusiaan luar daerah agar pengelolaan logistik bencana terpusat di tingkat kelurahan setempat",
            ],
            0,
            "Kemampuan awal bela negara bersifat psikis maupun fisik, termasuk kesiapsiagaan bencana yang memadukan potensi masyarakat sipil dan pemerintah demi keselamatan bangsa."
        ),
        _twk(
            "Bela Negara",
            "Saat terjadi kelangkaan pasokan energi akibat gangguan jalur pelayaran internasional, seorang insinyur ASN di sektor riset energi mengembangkan skema pemanfaatan limbah biomassa daerah sebagai bahan bakar alternatif pembangkit mikro lokal. Kontribusi nyata terhadap pertahanan nonmiliter dari langkah ini adalah ...",
            [
                "Memperkuat ketahanan energi domestik agar layanan dasar masyarakat tetap berjalan tanpa kerentanan pasokan luar",
                "Menghentikan seluruh penggunaan jaringan listrik nasional dan menggantinya seketika dengan generator mandiri per rumah",
                "Menutup ekspor seluruh komoditas perkebunan agar seluruh hasil panen dialihkan menjadi bahan bakar industri daerah",
                "Menghapus standar keselamatan operasional pembangkit lokal guna mempercepat pemasangan unit di desa pedalaman",
                "Menyerahkan hak paten teknologi daerah tersebut kepada perusahaan asing dengan imbalan pasokan bahan bakar sementara",
            ],
            0,
            "Ketahanan energi merupakan elemen vital pertahanan nirmiliter; inovasi sumber energi domestik menjaga stabilitas layanan negara ketika rantai pasok global terganggu."
        ),
        _twk(
            "Bela Negara",
            "Kepatuhan membayar pajak secara jujur dan akurat bagi warga serta pelaku usaha sering disebut sebagai salah satu instrumen bela negara paling nyata di masa damai. Alasan strategis yang paling mendasari pernyataan tersebut adalah ...",
            [
                "Pajak menjadi sumber utama pembiayaan kedaulatan fiskal, pertahanan negara, infrastruktur, dan layanan dasar publik",
                "Pembayaran pajak langsung membebaskan warga negara dari kewajiban mengikuti pendidikan kewarganegaraan di sekolah",
                "Negara dengan rasio pajak tinggi tidak lagi memerlukan kerja sama perdagangan maupun investasi asing jangka panjang",
                "Pelaporan pajak secara daring secara otomatis menggantikan fungsi pengawasan keuangan oleh Badan Pemeriksa Keuangan",
                "Wajib pajak yang patuh otomatis memperoleh hak prioritas khusus saat mengakses seluruh fasilitas pelayanan rumah sakit daerah",
            ],
            0,
            "Kesadaran membayar pajak menopang APBN sehingga negara mampu membiayai pertahanan, pendidikan, kesehatan, dan pembangunan merata tanpa ketergantungan utang berlebih."
        ),
        _twk(
            "Bela Negara",
            "Dalam doktrin Sishankamrata (Pasal 30 UUD NRI 1945), pembagian tugas antara TNI dan Polri serta kedudukan rakyat perlu dipahami secara tepat. Manakah pernyataan yang sesuai dengan kerangka konstitusional tersebut?",
            [
                "TNI sebagai kekuatan utama pertahanan negara, Polri menjaga kamtibmas dan penegakan hukum, serta rakyat sebagai komponen pendukung/cadangan",
                "TNI dan Polri berbagi kewenangan yang sama dalam menyidik tindak pidana korupsi daerah maupun pengamanan perbatasan laut",
                "Rakyat bertindak sebagai kekuatan utama pertahanan fisik di masa damai, sedangkan TNI berfungsi sebagai kekuatan cadangan",
                "Polri bertanggung jawab penuh terhadap pertahanan udara strategis nasional, sedangkan TNI menangani administrasi perizinan warga",
                "Pengaturan tugas antara TNI dan Polri ditetapkan setiap tahun melalui peraturan kepala daerah masing-masing provinsi",
            ],
            0,
            "Pasal 30 ayat (2)–(4) UUD 1945 dan Tap MPR VI & VII/2000 menegaskan pemisahan peran: TNI menjaga kedaulatan pertahanan negara, Polri menjaga keamanan/ketertiban & penegakan hukum, rakyat menjadi kekuatan pendukung."
        ),
        _twk(
            "Bela Negara",
            "Seorang peneliti geospasial menemukan bahwa sejumlah data batas wilayah kerja lapangan yang memuat lokasi infrastruktur objek vital nasional terunggah tanpa autentikasi di sebuah repositori publik daring oleh rekan timnya. Sikap bela negara yang tepat adalah ...",
            [
                "Segera meminta repositori ditutup dari akses publik, mencabut kunci kredensial terkait, dan melaporkan insiden sesuai protokol",
                "Mengunduh salinan datanya terlebih dahulu lalu menuliskan kritik terbuka di media sosial agar rekan tersebut berhati-hati",
                "Membiarkan repositori tetap terbuka sepanjang belum ada berita mengenai penyalahgunaan data infrastruktur oleh pihak lain",
                "Mengubah nama berkas di repositori menjadi kode acak tanpa menghapus riwayat versi atau membatasi visibilitas publiknya",
                "Menyalahkan penyedia layanan hosting gratis karena tidak otomatis mendeteksi sensitivitas peta infrastruktur strategis negara",
            ],
            0,
            "Menutup kebocoran informasi objek vital (termasuk membersihkan riwayat akses/kredensial dan melapor sesuai SOP) menjaga keamanan infrastruktur strategis bangsa."
        ),
        _twk(
            "Bela Negara",
            "Penguatan ekonomi biru (blue economy) melalui pengawasan penangkapan ikan ilegal (IUU Fishing), pemberdayaan nelayan lokal berbasis koperasi, dan konservasi terumbu karang di perairan Nusantara mencerminkan kesadaran bela negara karena ...",
            [
                "Menjaga kedaulatan sumber daya laut, keberlanjutan ekologi maritim, serta kesejahteraan ekonomi masyarakat pesisir",
                "Melarang seluruh kapal niaga asing melintasi alur laut kepulauan Indonesia yang telah diakui hukum laut internasional",
                "Mengalihkan seluruh anggaran pertahanan darat negara untuk membangun pabrik pengolahan ikan kaleng di tingkat kecamatan",
                "Memindahkan seluruh penduduk pulau kecil ke daratan utama agar wilayah perairan terjaga tanpa aktivitas penangkapan lokal",
                "Menyerahkan seluruh patroli pengawasan laut teritorial Indonesia kepada organisasi konservasi lingkungan nonpemerintah asing",
            ],
            0,
            "Keamanan maritim memadukan kedaulatan wilayah laut, pelindungan sumber daya alam dari pencurian ilegal, pelestarian ekosistem, dan penguatan ekonomi warga pesisir."
        ),
        _twk(
            "Bela Negara",
            "Mengapa perilaku menjaga kesehatan fisik, manajemen stres kerja, dan peningkatan kompetensi literasi digital diri termasuk dalam indikator 'kemampuan awal bela negara' bagi ASN?",
            [
                "Kebugaran dan kompetensi adaptif menjadi fondasi ketahanan aparatur agar pelayanan negara tidak lumpuh dalam situasi krisis",
                "Pegawai dengan kebugaran fisik baik berhak dibebaskan dari penilaian indikator kinerja individu pada akhir tahun anggaran",
                "Kemampuan fisik merupakan satu-satunya syarat mutlak untuk diangkat menjadi pejabat pimpinan tinggi di instansi sipil",
                "Kesehatan pegawai menjamin instansi tidak memerlukan anggaran cadangan apabila terjadi bencana nonalam secara nasional",
                "Sertifikat kompetensi olahraga otomatis menggantikan persyaratan uji kompetensi teknis jabatan fungsional tertentu",
            ],
            0,
            "Kemampuan awal bela negara meliputi kesiapan fisik dan psikis/kompetensi agar warga dan ASN tangguh, produktif, serta sigap menjaga jalannya fungsi negara saat kondisi normal maupun darurat."
        ),
    ],
    "Empat Konsensus Kebangsaan": [
        _twk(
            "Empat Konsensus Kebangsaan",
            "Berdasarkan Pasal 20 ayat (5) UUD NRI 1945, apabila sebuah Rancangan Undang-Undang (RUU) telah disetujui bersama oleh DPR dan Presiden tetapi Presiden tidak mengesahkannya dalam jangka waktu 30 hari sejak tanggal persetujuan bersama, akibat hukum yang terjadi adalah ...",
            [
                "RUU tersebut sah menjadi undang-undang dan wajib diundangkan secara resmi",
                "RUU tersebut otomatis gugur sehingga DPR harus mengulang pembahasan dari awal",
                "RUU tersebut dikembalikan ke Mahkamah Konstitusi untuk dilakukan uji materi wajib",
                "Presiden berhak menerbitkan Perppu pengganti untuk membatalkan persetujuan bersama",
                "DPD mengambil alih kewenangan pengesahan RUU melalui sidang paripurna luar biasa",
            ],
            0,
            "Pasal 20 ayat (5) UUD 1945 menegaskan: dalam hal RUU yang telah disetujui bersama tidak disahkan Presiden dalam waktu 30 hari semenjak disetujui, RUU tersebut sah menjadi undang-undang dan wajib diundangkan."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Dalam mekanisme ketatanegaraan Indonesia pasca-Amandemen UUD NRI 1945, pemberian grasi dan rehabilitasi oleh Presiden memiliki persyaratan pertimbangan kelembagaan yang berbeda dari amnesti dan abolisi. Ketentuan Pasal 14 UUD NRI 1945 yang benar adalah ...",
            [
                "Grasi dan rehabilitasi memperhatikan pertimbangan MA, sedangkan amnesti dan abolisi memperhatikan pertimbangan DPR",
                "Grasi dan amnesti memperhatikan pertimbangan MA, sedangkan rehabilitasi dan abolisi memperhatikan pertimbangan DPR",
                "Grasi, rehabilitasi, amnesti, dan abolisi seluruhnya cukup memperhatikan pertimbangan Jaksa Agung beserta Komisi Yudisial",
                "Grasi dan rehabilitasi memerlukan persetujuan mutlak MPR, sedangkan amnesti ditetapkan melalui pertimbangan DPD",
                "Amnesti dan abolisi memperhatikan pertimbangan Mahkamah Konstitusi, sedangkan grasi tidak memerlukan pertimbangan lembaga lain",
            ],
            0,
            "Pasal 14 ayat (1) UUD 1945: Presiden memberi grasi dan rehabilitasi dengan memperhatikan pertimbangan MA; Pasal 14 ayat (2): Presiden memberi amnesti dan abolisi dengan memperhatikan pertimbangan DPR."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Jika Rancangan Anggaran Pendapatan dan Belanja Negara (RAPBN) yang diajukan oleh Presiden kepada DPR tidak memperoleh persetujuan DPR sebagaimana dimaksud dalam Pasal 23 ayat (3) UUD NRI 1945, maka langkah konstitusional yang ditempuh pemerintah adalah ...",
            [
                "Menjalankan Anggaran Pendapatan dan Belanja Negara (APBN) tahun yang lalu",
                "Mengajukan pembubaran DPR kepada Mahkamah Konstitusi untuk menyelenggarakan pemilu ulang",
                "Menetapkan RAPBN usulan awal melalui Peraturan Pemerintah Pengganti Undang-Undang secara sepihak",
                "Menyerahkan penyusunan RAPBN revisi kepada Badan Pemeriksa Keuangan agar segera disahkan",
                "Menghentikan seluruh belanja operasional pemerintahan pusat hingga kesepakatan baru tercapai penuh",
            ],
            0,
            "Pasal 23 ayat (3) UUD 1945: Apabila DPR tidak menyetujui rancangan APBN yang diusulkan Presiden, Pemerintah menjalankan APBN tahun yang lalu."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Dalam proses pemberhentian Presiden dan/atau Wakil Presiden dalam masa jabatannya menurut Pasal 7A dan 7B UUD NRI 1945, peran masing-masing lembaga tinggi negara harus berjalan sesuai urutan konstitusi. Pernyataan yang tepat menggambarkan mekanisme tersebut adalah ...",
            [
                "DPR mengajukan usul dugaan pelanggaran ke MK untuk diputus secara hukum, baru MPR bersidang memutus pemberhentian",
                "Komisi Yudisial memeriksa pelanggaran etika Presiden lalu langsung menyerahkan rekomendasi pemakzulan ke MPR",
                "MPR berhak langsung memberhentikan Presiden melalui hak angket tanpa memerlukan putusan Mahkamah Konstitusi",
                "Mahkamah Agung mengadili dugaan pelanggaran pidana Presiden sebelum DPR membentuk panitia khusus anggaran",
                "DPD dan DPR bersama-sama mencabut mandat Presiden apabila laporan pertanggungjawaban tahunan ditolak mayoritas",
            ],
            0,
            "Pasal 7B UUD 1945 menjamin due process of law: usul DPR (min 2/3 hadir dari min 2/3 anggota) -> wajib diperiksa & diputus MK (max 90 hari) -> jika terbukti, DPR gelar paripurna teruskan ke MPR -> MPR putus (max 30 hari)."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Pasal 28I ayat (1) UUD NRI 1945 memuat hak asasi manusia yang tidak dapat dikurangi dalam keadaan apa pun (non-derogable rights). Manakah kelompok hak berikut yang seluruhnya termasuk hak non-derogable menurut pasal tersebut?",
            [
                "Hak untuk hidup, hak tidak disiksa, hak beragama, serta hak untuk tidak dituntut atas dasar hukum yang berlaku surut",
                "Hak untuk hidup, hak memperoleh pekerjaan layak, hak bertempat tinggal, dan hak membentuk serikat pekerja",
                "Hak kemerdekaan pikiran, hak mendapat bantuan hukum gratis, hak atas jaminan sosial, serta hak memperoleh kredit usaha",
                "Hak untuk tidak diperbudak, hak memperoleh informasi publik, hak berkumpul bebas, serta hak membangun tempat usaha",
                "Hak atas pengakuan pribadi di depan hukum, hak kepemilikan modal usaha, hak paten, dan hak pendidikan tinggi gratis",
            ],
            0,
            "Pasal 28I ayat (1) UUD 1945: hak hidup, hak tidak disiksa, hak kemerdekaan pikiran & hati nurani, hak beragama, hak tidak diperbudak, hak diakui sebagai pribadi di hadapan hukum, dan hak tidak dituntut dasar hukum yang berlaku surut."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Dalam sistem peradilan Indonesia, Mahkamah Konstitusi (MK) dan Komisi Yudisial (KY) sama-sama merupakan lembaga hasil Amandemen UUD 1945, tetapi memiliki lingkup kewenangan yang tegas berbeda. Ketentuan yang akurat berdasarkan Pasal 24B dan 24C adalah ...",
            [
                "KY mengusulkan pengangkatan hakim agung dan menjaga martabat hakim; MK menguji UU terhadap UUD serta memutus sengketa pemilu",
                "KY menguji peraturan pemerintah terhadap undang-undang, sedangkan MK berwenang mengawasi perilaku hakim konstitusi",
                "KY dan MK bersama-sama mengajukan sembilan calon hakim agung kepada Presiden tanpa melalui persetujuan DPR",
                "MK berwenang memutus kasasi tindak pidana korupsi khusus, sedangkan KY mengadili perselisihan hasil pilkada serentak",
                "KY berwenang membubarkan partai politik peserta pemilu, sedangkan MK memeriksa penyimpangan anggaran lembaga peradilan",
            ],
            0,
            "Pasal 24B: KY mengusulkan pengangkatan hakim agung dan menjaga/menegakkan kehormatan serta perilaku hakim. Pasal 24C: MK menguji UU terhadap UUD, sengketa kewenangan lembaga UUD, pembubaran parpol, dan sengketa hasil pemilu."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Sesuai Pasal 37 UUD NRI 1945 mengenai perubahan Undang-Undang Dasar, pernyataan yang paling tepat mengenai syarat pengajuan, kuorum sidang, persetujuan, dan batasan materi perubahan adalah ...",
            [
                "Diusulkan min 1/3 anggota MPR, sidang dihadiri min 2/3 anggota, disetujui min 50%+1 seluruh anggota; bentuk NKRI tak dapat diubah",
                "Diusulkan min 1/2 anggota DPR, sidang dihadiri min 3/4 anggota MPR, disetujui 2/3 hadir; pembukaan dan batang tubuh bebas diubah",
                "Diusulkan oleh Presiden bersama DPD, sidang dihadiri min 2/3 anggota DPR, disetujui suara terbanyak sederhana anggota hadir",
                "Diusulkan min 1/3 anggota MPR, disetujui minimal 2/3 suara hadir di MPR, termasuk perubahan bentuk negara kesatuan menjadi federasi",
                "Perubahan pasal UUD wajib memperoleh persetujuan terlebih dahulu melalui referendum nasional sebelum dibahas di sidang MPR",
            ],
            0,
            "Pasal 37 ayat (1)–(5) UUD 1945: usul min 1/3 anggota MPR -> sidang min 2/3 anggota MPR -> putusan disetujui min 50%+1 dari SELURUH anggota MPR -> khusus bentuk Negara Kesatuan Republik Indonesia tidak dapat dilakukan perubahan."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Perbedaan mendasar antara Pancasila sebagai 'Dasar Negara' dan Pancasila sebagai 'Pandangan Hidup Bangsa' dalam praktik penyelenggaraan pemerintahan Indonesia terletak pada ...",
            [
                "Sebagai dasar negara menjadi sumber legitimasi hukum serta kebijakan, sedangkan pandangan hidup membimbing perilaku sehari-hari warga",
                "Sebagai dasar negara hanya digunakan saat sidang MPR berlangsung, sedangkan pandangan hidup berlaku eksklusif di lembaga pendidikan",
                "Sebagai dasar negara mengatur hubungan dagang antarprovinsi, sedangkan pandangan hidup mengatur tata cara upacara bendera",
                "Sebagai dasar negara dapat diubah melalui undang-undang organik, sedangkan pandangan hidup hanya disahkan lewat peraturan daerah",
                "Sebagai dasar negara mengikat organisasi kemasyarakatan swasta saja, sedangkan pandangan hidup hanya mengikat pejabat eksekutif",
            ],
            0,
            "Pancasila sebagai dasar negara (staatsfundamentalnorm) mendasari konstitusi, hukum, dan tata kelola pemerintahan; sebagai pandangan hidup (way of life) menuntun etika dan sikap hidup bermasyarakat."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Sesuai UU Nomor 12 Tahun 2011 tentang Pembentukan Peraturan Perundang-undangan (dan perubahannya), jika ditemukan ketentuan dalam Peraturan Menteri atau Peraturan Daerah yang bertentangan secara materiil dengan Undang-Undang di atasnya, lembaga yang berwenang melakukan uji materi (judicial review) adalah ...",
            [
                "Mahkamah Agung (MA), sedangkan pengujian Undang-Undang terhadap UUD NRI 1945 merupakan kewenangan Mahkamah Konstitusi",
                "Mahkamah Konstitusi (MK) sebagai satu-satunya pengawal seluruh tingkatan hierarki peraturan perundang-undangan nasional",
                "Dewan Perwakilan Daerah (DPD) melalui penerbitan rekomendasi pembatalan langsung kepada menteri dalam negeri",
                "Komisi Yudisial (KY) bersama badan legislasi DPR dalam sidang gabungan evaluasi peraturan pelaksana pemerintah",
                "Pengadilan Tata Usaha Negara (PTUN) tingkat pertama tanpa dapat diajukan upaya kasasi ke tingkat peradilan yang lebih tinggi",
            ],
            0,
            "Pasal 24A dan 24C UUD 1945 jo. Pasal 9 UU No. 12/2011 membagi kewenangan uji materi: MK menguji UU terhadap UUD 1945; MA menguji peraturan perundang-undangan di bawah UU terhadap UU."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Seorang pejabat daerah menerbitkan peraturan kepala daerah yang melarang pembangunan rumah ibadah minoritas tertentu atas alasan menjaga stabilitas lokal, meskipun syarat administratif dan kerukunan warga telah terpenuhi sah. Bila dianalisis dengan Pancasila Sila ke-2, Sila ke-3, dan Pasal 28E/28J UUD 1945, kebijakan tersebut keliru karena ...",
            [
                "Mengabaikan prinsip keadilan kemanusiaan serta jaminan konstitusional kebebasan beribadah demi alasan yang tak berdasar hukum",
                "Mengutamakan pembangunan fasilitas ekonomi daerah sebelum menuntaskan penetapan tata ruang wilayah kecamatan",
                "Tidak terlebih dahulu meminta pengesahan peraturan kepala daerah dari Mahkamah Konstitusi sebelum diundangkan",
                "Mengurangi porsi pendapatan asli daerah dari sektor retribusi izin mendirikan bangunan di wilayah perkotaan",
                "Mengalihkan kewenangan perizinan tata kota dari tingkat kabupaten kepada forum musyawarah masyarakat di tingkat desa",
            ],
            0,
            "Bhinneka Tunggal Ika, Sila ke-1 & ke-2 Pancasila, serta Pasal 28E & 29 ayat (2) UUD 1945 menjamin kemerdekaan beribadah; pembatasan HAM (Pasal 28J) hanya dapat dilakukan oleh Undang-Undang berdasar alasan sah."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Dalam pelaksanaan otonomi daerah berdasarkan Pasal 18 UUD NRI 1945 dan UU Pemerintahan Daerah, enam urusan pemerintahan absolut tetap dipegang pemerintah pusat karena berkaitan langsung dengan kedaulatan nasional. Keenam urusan absolut tersebut meliputi ...",
            [
                "Politik luar negeri, pertahanan, keamanan, yustisi, moneter dan fiskal nasional, serta agama",
                "Pendidikan dasar, kesehatan masyarakat, pekerjaan umum, perhubungan darat, tenaga kerja, serta koperasi daerah",
                "Politik luar negeri, pertahanan, pertambangan mineral daerah, perizinan pasar rakyat, fiskal, serta pariwisata",
                "Keamanan daerah, peradilan adat, pengelolaan hutan lindung provinsi, moneter lokal, pos, serta penanaman modal",
                "Yustisi, moneter nasional, agraria kabupaten, kehutanan kecamatan, perikanan pesisir, serta perumahan rakyat",
            ],
            0,
            "Pasal 10 UU No. 23/2014 tentang Pemerintahan Daerah menetapkan 6 urusan pemerintahan absolut pusat: politik luar negeri, pertahanan, keamanan, yustisi, moneter & fiskal nasional, dan agama."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Kedudukan Dewan Perwakilan Daerah (DPD) dalam fungsi legislasi nasional menurut Pasal 22D UUD NRI 1945 memiliki batas kewenangan spesifik dibandingkan DPR, yaitu ...",
            [
                "Dapat mengajukan dan ikut membahas RUU terkait otonomi daerah hingga tingkat I, tetapi tidak ikut memberi persetujuan pengesahan",
                "Berhak memveto langsung setiap Rancangan APBN apabila alokasi dana transfer ke provinsi tertinggal dinilai belum proporsional",
                "Memiliki hak menyusun dan mengesahkan peraturan daerah provinsi bersama gubernur tanpa melibatkan DPRD provinsi setempat",
                "Bertindak sebagai majelis tinggi yang wajib memberikan persetujuan akhir terhadap seluruh undang-undang sebelum diteken Presiden",
                "Berwenang mengangkat dan memberhentikan pejabat gubernur daerah melalui rapat paripurna tertutup tiap akhir masa jabatan",
            ],
            0,
            "Sesuai Pasal 22D UUD 1945 dan putusan MK, DPD berhak mengajukan RUU bidang tertentu dan ikut membahas secara tripartit bersama DPR & Presiden pada pembicaraan tingkat I, namun pengesahan tetap oleh DPR & Presiden."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Di antara sila-sila Pancasila, sering terjadi salah kaprah dalam membedakan pengamalan Sila ke-2 ('Kemanusiaan yang adil dan beradab') dan Sila ke-5 ('Keadilan sosial bagi seluruh rakyat Indonesia'). Tindakan ASN berikut yang paling akurat merupakan wujud spesifik Sila ke-5 adalah ...",
            [
                "Menjamin alokasi anggaran pelayanan dasar merata hingga desa 3T agar kesenjangan akses kesejahteraan mengecil",
                "Menggalang bantuan kemanusiaan sukarela bagi korban gempa bumi di negara sahabat tanpa memandang perbedaan agama",
                "Menghormati tata cara peribadatan pemeluk keyakinan lain di lingkungan kerja dengan menjaga ketenangan jam ibadah",
                "Mengutamakan penggunaan produk kriya daerah sendiri dalam acara seremonial untuk menguatkan rasa cinta tanah air",
                "Menyelenggarakan musyawarah mufakat dalam pembagian jadwal piket ruangan agar seluruh anggota tim merasa didengar",
            ],
            0,
            "Sila ke-2 menekankan penghormatan martabat manusia dan solidaritas kemanusiaan universal; Sila ke-5 berfokus pada keadilan distributif, pemerataan akses kesejahteraan, dan pengurangan ketimpangan sosial-ekonomi."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Dalam situasi kegentingan yang memaksa, Presiden berhak menetapkan Peraturan Pemerintah Pengganti Undang-Undang (Perppu) berdasarkan Pasal 22 UUD NRI 1945. Syarat kelangsungan hukum Perppu tersebut yang paling tepat adalah ...",
            [
                "Harus diajukan untuk memperoleh persetujuan DPR pada persidangan berikut, dan wajib dicabut apabila ditolak DPR",
                "Berlaku tetap seterusnya setara UUD tanpa perlu persetujuan parlemen apabila situasi darurat ekonomi belum berakhir",
                "Harus disahkan oleh Mahkamah Agung terlebih dahulu paling lambat 14 hari sebelum mulai diberlakukan kepada masyarakat",
                "Otomatis berubah menjadi Peraturan Presiden apabila DPR menunda pembahasan selama satu masa persidangan berjalan",
                "Hanya boleh mengatur pengangkatan pejabat negara sementara dan dilarang memuat norma sanksi pidana maupun fiskal",
            ],
            0,
            "Pasal 22 ayat (2) & (3) UUD 1945: Perppu harus mendapat persetujuan DPR dalam persidangan yang berikut; jika tidak mendapat persetujuan, Perppu itu harus dicabut."
        ),
        _twk(
            "Empat Konsensus Kebangsaan",
            "Frasa 'Bhinneka Tunggal Ika' dalam kitab Sutasoma karya Mpu Tantular sejatinya mengajarkan bahwa kebenaran nilai kemanusiaan dan persatuan tetap hidup di tengah keragaman jalan keyakinan (Siwa dan Buddha). Implikasi tata kelola publik paling tepat dari filosofi ini di NKRI adalah ...",
            [
                "Negara melindungi hak seluruh identitas budaya dan keyakinan yang beragam dalam bingkai satu hukum nasional yang setara",
                "Pemerintah daerah menyeragamkan kurikulum adat setempat menjadi satu pedoman kebudayaan tunggal demi mempermudah pengawasan",
                "Setiap kelompok masyarakat bebas menetapkan peraturan hukum pidananya sendiri secara terpisah dari ketentuan undang-undang nasional",
                "Kewenangan pelayanan administrasi kependudukan hanya diberikan di wilayah yang memiliki tingkat heterogenitas etnis di bawah 20%",
                "Simbol keragaman daerah cukup ditampilkan pada festival tahunan tanpa perlu diakomodasi dalam kebijakan layanan inklusif",
            ],
            0,
            "Bhinneka Tunggal Ika memadukan pengakuan terhadap pluralitas (berbeda-beda) dengan kesatuan sistem hukum dan kebangsaan yang setara (tetap satu jua)."
        ),
    ],
    "Bahasa Indonesia": [
        _twk(
            "Bahasa Indonesia",
            "Perhatikan kalimat berikut: 'Bagi para peserta ujian SKD yang belum mengunggah kartu identitas resmi diharapkan segera melapor ke meja verifikasi.' Kalimat tersebut TIDAK efektif karena mengandung kesalahan sintaksis berupa ...",
            [
                "Penggunaan preposisi 'bagi' sebelum subjek sehingga kalimat kehilangan unsur subjek yang jelas",
                "Pemakaian kata serapan 'verifikasi' yang seharusnya diganti menjadi kata 'pengecekan ulang'",
                "Penulisan singkatan 'SKD' tanpa diapit tanda kurung setelah penyebutan istilah ujian lapangan",
                "Penggunaan bentuk pasif 'diharapkan' yang tidak sesuai dengan tata bahasa baku ragam naskah dinas",
                "Penempatan keterangan waktu 'segera' sesudah predikat sehingga mengaburkan maksud perintah kalimat",
            ],
            0,
            "Meletakkan preposisi ('bagi', 'untuk', 'dalam', 'kepada') di depan subjek menjadikan frasa tersebut berstatus keterangan, bukan subjek. Perbaikan: 'Para peserta ujian SKD yang belum mengunggah kartu identitas resmi diharapkan segera melapor...'"
        ),
        _twk(
            "Bahasa Indonesia",
            "Manakah di antara kalimat berikut yang memenuhi seluruh kaidah kalimat efektif (bebas pleonasme, sejajar secara kategori kata, dan akurat ejaan EYD V)?",
            [
                "Rapat evaluasi tersebut membahas terkait peningkatan mutu layanan, mempercepat proses verifikasi, dan penyederhanaan formulir.",
                "Agar supaya pelayanan publik semakin prima, seluruh unit kerja wajib menyederhanakan alur, mempercepat proses, dan menjaga akurasi.",
                "Guna meningkatkan transparansi anggaran, pimpinan menginstruksikan pembaruan sistem pelaporan, penyederhanaan alur, dan pengawasan berkala.",
                "Meskipun target penyerapan sudah tercapai, namun tim pengelola tetap melakukan evaluasi secara menyeluruh demi perbaikan mutu.",
                "Banyak sekali para pegawai-pegawai baru yang antusias mengikuti pelatihan literasi data di aula kantor pada pagi hari ini.",
            ],
            2,
            "A salah ('membahas terkait' + tidak sejajar); B salah ('Agar supaya' pleonasme); D salah ('Meskipun ..., namun ...' konjungsi ganda); E salah ('Banyak sekali para pegawai-pegawai' jamak ganda). C paralel ('pembaruan..., penyederhanaan..., pengawasan...') dan baku."
        ),
        _twk(
            "Bahasa Indonesia",
            "Berdasarkan Pedoman Umum Ejaan Bahasa Indonesia EYD V dan KBBI Daring, kelompok kata yang seluruhnya ditulis secara BAKU terdapat pada deretan ...",
            [
                "analisis, metode, risiko, praktik, kuitansi, nasihat",
                "analisa, metoda, resiko, praktek, kwitansi, nasehat",
                "analisis, metode, resiko, praktik, kuitansi, nasihat",
                "analisis, metoda, risiko, praktek, kuitansi, nasehat",
                "analisa, metode, risiko, praktik, kwitansi, nasihat",
            ],
            0,
            "Bentuk baku sesuai KBBI: analisis (bukan analisa), metode (bukan metoda), risiko (bukan resiko), praktik (bukan praktek), kuitansi (bukan kwitansi), nasihat (bukan nasehat)."
        ),
        _twk(
            "Bahasa Indonesia",
            "Sesuai kaidah penulisan unsur terikat dan gabungan kata dalam EYD V, manakah deret penulisan yang SELURUHNYA tepat?",
            [
                "pascapanen, nonaktif, antarkota, kerja sama, tanggung jawab",
                "pasca panen, non aktif, antar kota, kerjasama, tanggungjawab",
                "pascapanen, non aktif, antarkota, kerjasama, tanggung jawab",
                "pasca panen, nonaktif, antar-kota, kerja sama, tanggungjawab",
                "pascapanen, non-aktif, antarkota, kerja sama, tanggungjawab",
            ],
            0,
            "Bentuk terikat (pasca-, non-, antar-) ditulis serangkai dengan kata dasar berikutnya jika tidak diikuti huruf kapital atau singkatan (pascapanen, nonaktif, antarkota), sedangkan gabungan kata bebas ditulis terpisah tanpa awalan/akhiran sekaligus (kerja sama, tanggung jawab)."
        ),
        _twk(
            "Bahasa Indonesia",
            "Perhatikan penulisan judul karangan dan surat resmi berikut berdasarkan EYD V. Penulisan judul makalah yang paling tepat sesuai kaidah pemakaian huruf kapital pada kata tugas adalah ...",
            [
                "Strategi Transformasi Layanan Digital di Daerah Terpencil untuk Keadilan Akses Publik",
                "Strategi Transformasi Layanan Digital Di Daerah Terpencil Untuk Keadilan Akses Publik",
                "Strategi transformasi layanan digital di daerah terpencil untuk keadilan akses publik",
                "Strategi Transformasi Layanan Digital di daerah Terpencil Untuk Keadilan akses Publik",
                "Strategi Transformasi Layanan Digital di Daerah Terpencil Untuk Keadilan Akses Publik",
            ],
            0,
            "Dalam judul, setiap kata diawali huruf kapital KECUALI kata tugas (di, ke, dari, dan, yang, untuk, dalam, atas, sebagai, dsb.) yang tidak terletak di awal judul."
        ),
        _twk(
            "Bahasa Indonesia",
            "Bacalah paragraf berikut:\n'Digitalisasi arsip desa tidak otomatis menyelesaikan persoalan akurasi data kependudukan. Ketika formulir elektronik tetap diisi tanpa verifikasi lapangan, kesalahan ejaan nama dan alamat lama sekadar berpindah dari lemari kertas ke basis data peladen. Oleh karena itu, pembaruan teknologi pencatatan harus diiringi perbaikan disiplin verifikasi petugas sejak titik hulu.'\n\nGagasan utama paragraf tersebut adalah ...",
            [
                "Peralihan arsip ke sistem digital wajib dibarengi disiplin verifikasi lapangan sejak hulu agar akurasi data terjamin",
                "Penggunaan lemari kertas lebih lambat daripada penyimpanan basis data peladen dalam menjaga arsip kependudukan",
                "Kesalahan penulisan nama warga di desa sepenuhnya disebabkan oleh kerusakan perangkat komputer pencatatan elektronik",
                "Desa tertinggal sebaiknya menunda seluruh digitalisasi arsip sebelum seluruh petugas memperoleh sertifikat komputer",
                "Formulir elektronik hanya efektif digunakan pada wilayah perkotaan yang telah memiliki jaringan internet berkecepatan tinggi",
            ],
            0,
            "Kalimat utama paragraf induktif-campuran ini memuncak pada 'Oleh karena itu, pembaruan teknologi pencatatan harus diiringi perbaikan disiplin verifikasi petugas sejak titik hulu.'"
        ),
        _twk(
            "Bahasa Indonesia",
            "Dalam EYD V, terdapat perbedaan penggunaan tanda koma sebelum konjungsi intrakalimat dan sesudah konjungsi antarkalimat. Penulisan tanda baca yang paling TEPAT terdapat pada kalimat ...",
            [
                "Tim lapangan sudah melengkapi berkas audit; oleh karena itu, laporan akhir dapat diserahkan hari ini.",
                "Tim lapangan sudah melengkapi berkas audit, oleh karena itu laporan akhir dapat diserahkan hari ini.",
                "Saya ingin hadir dalam rapat koordinasi daerah itu tetapi, jadwal dinas luar belum selesai.",
                "Meskipun anggaran perjalanan terbatas namun, seluruh desa sasaran tetap berhasil didata tepat waktu.",
                "Kepala seksi menyetujui usulan sistem baru tersebut, sedangkan; beberapa unit lain meminta waktu penyesuaian.",
            ],
            0,
            "Konjungsi antarkalimat ('oleh karena itu', 'namun', 'akan tetapi', 'selain itu') didahului titik atau titik koma dan diikuti tanda koma. Konjungsi intrakalimat ('sedangkan', 'melainkan', 'tetapi') didahului koma, bukan diikuti koma."
        ),
        _twk(
            "Bahasa Indonesia",
            "Manakah penulisan nama disertai gelar akademik yang paling tepat menurut pedoman EYD V?",
            [
                "Dr. H. Ahmad Fauzi, M.Kom., Ph.D.",
                "Dr. H. Ahmad Fauzi M.Kom., Ph.D",
                "DR. H. Ahmad Fauzi, M.Kom, Ph.D.",
                "Drs, Ahmad Fauzi, M. Kom.",
                "dr. Ahmad Fauzi, M.Hum",
            ],
            0,
            "Gelar doktor ditulis 'Dr.' (bukan DR.), singkatan nama diikuti titik, setiap gelar di belakang nama didahului koma dan dipisahkan koma antar-gelar, serta setiap huruf singkatan gelar diakhiri titik (M.Kom., Ph.D.)."
        ),
        _twk(
            "Bahasa Indonesia",
            "Perhatikan kata yang dicetak miring pada kalimat berikut:\n'Untuk memetakan keluhan warga secara objektif, panitia melakukan *klasifikasi* laporan sebelum tahap verifikasi lanjutan.'\n\nKalimat manakah yang menggunakan bentuk serapan dan struktur imbuhan paling tepat sesuai kaidah bahasa Indonesia?",
            [
                "Petugas *mengklasifikasikan* pengaduan warga berdasarkan urgensi sebelum meneruskannya kepada unit teknis terkait.",
                "Petugas *mengklasifikasi* pengaduan warga berdasarkan urgensi sebelum meneruskannya kepada unit teknis terkait.",
                "Petugas *menklasifikasikan* pengaduan warga berdasarkan urgensi sebelum meneruskannya kepada unit teknis terkait.",
                "Petugas *memklasifikasikan* pengaduan warga berdasarkan urgensi sebelum meneruskannya kepada unit teknis terkait.",
                "Petugas *diklasifikasi* oleh pengaduan warga berdasarkan urgensi sebelum meneruskannya kepada unit teknis terkait.",
            ],
            0,
            "Kata dasar 'klasifikasi' berawal kluster konsonan 'kl-', sehingga awalan meN- tetap berbentuk 'meng-' (tidak luluh menjadi 'men-' atau 'mem-'), dan pembentukan verba transitif aktif baku berakhiran '-kan': 'mengklasifikasikan'."
        ),
        _twk(
            "Bahasa Indonesia",
            "Penggunaan kata berimbuhan 'meN-' yang diikuti kata dasar berawalan huruf K, T, S, P sering menimbulkan kesalahan peluluhan. Penulisan seluruh kata berimbuhan yang BAKU terdapat pada pilihan ...",
            [
                "memengaruhi, menerjemahkan, menyukseskan, mengkritik, memproduksi",
                "mempengaruhi, menterjemahkan, mensukseskan, mengkritik, memproduksi",
                "memengaruhi, menterjemahkan, menyukseskan, mengritik, memproduksi",
                "mempengaruhi, menerjemahkan, mensukseskan, mengkritik, memroduksi",
                "memengaruhi, menerjemahkan, mensukseskan, mengritik, memproduksi",
            ],
            0,
            "Huruf K-T-S-P di awal kata dasar berhuruf kedua vokal LULUH (pengaruh -> memengaruhi, terjemah -> menerjemahkan, sukses -> menyukseskan), sedangkan kluster konsonan (kritik, produksi) TIDAK luluh (mengkritik, memproduksi)."
        ),
        _twk(
            "Bahasa Indonesia",
            "Manakah penulisan bilangan dan nilai mata uang dalam teks dokumen resmi yang sesuai dengan EYD V?",
            [
                "Sebanyak 15 desa menerima bantuan dana bergulir sebesar Rp25.500.000,00 pada tahap pertama.",
                "Sebanyak 15 desa menerima bantuan dana bergulir sebesar Rp. 25.500.000,- pada tahap pertama.",
                "15 desa menerima bantuan dana bergulir sebesar Rp25.500.000,- pada tahap pertama.",
                "Sebanyak lima belas desa menerima bantuan dana bergulir sebesar Rp 25.500.000,00 pada tahap pertama.",
                "Lima belas desa menerima bantuan dana sebesar dua puluh lima juta rupiah lebih pada tahap pertama.",
            ],
            0,
            "Dalam EYD V: angka di awal kalimat dihindari (ditulis dengan kata atau ubah struktur); bilangan dalam perincian/jumlah spesifik seperti '15 desa' dalam teks dapat ditulis angka jika diikuti satuan ukuran/bagian perincian; mata uang 'Rp' tanpa titik dan tanpa spasi menuju nominal, serta gunakan ',00' bukan ',-'."
        ),
        _twk(
            "Bahasa Indonesia",
            "Kalimat manakah yang terhindar dari kesalahan ketidaklogisan makna (ambiguitas nalar) dalam penulisan berita acara dan pengumuman resmi?",
            [
                "Panitia mengimbau peserta yang membawa ponsel untuk mematikannya selama ujian berlangsung.",
                "Untuk mempersingkat waktu, marilah kita dengarkan sambutan kepala kantor saat ini juga.",
                "Yang merasa kehilangan kunci kendaraan dinas harap segera mengambilnya di meja piket satpam.",
                "Kepada Bapak Camat kami persilakan untuk naik ke atas panggung guna menyerahkan piagam penghargaan.",
                "Dalam rapat pimpinan kemarin membahas mekanisme pemutakhiran data pegawai secara berkala.",
            ],
            0,
            "B keliru logika ('mempersingkat waktu' -> menghemat waktu); C salah ('Yang merasa kehilangan... mengambilnya' -> ambigu seolah mengambil kunci milik yang kehilangan?); D pleonasme ('naik ke atas') & preposisi; E tanpa subjek ('Dalam rapat...'). A paling logis dan efektif."
        ),
        _twk(
            "Bahasa Indonesia",
            "Bacalah kutipan paragraf berikut:\n'(1) Ketimpangan produktivitas pertanian di beberapa kabupaten sering hanya dikaitkan dengan rendahnya curah hujan tahunan. (2) Padahal, hasil kajian tanah menunjukkan ketersediaan irigasi tersier dan kualitas benih menyumbang peran lebih menentukan. (3) Oleh karena itu, strategi peningkatan panen tidak cukup bergantung pada proyeksi cuaca semata. (4) Selain perbaikan saluran air, pendampingan pemilihan benih adaptif sangat menentukan daya tahan petani.'\n\nMakna tersirat yang paling tepat dari teks tersebut adalah ...",
            [
                "Faktor infrastruktur irigasi dan input benih berkualitas dapat dikelola manusia untuk mengatasi keterbatasan cuaca",
                "Curah hujan sama sekali tidak memiliki hubungan dengan tingkat keberhasilan produksi komoditas pangan",
                "Seluruh proyeksi cuaca yang dikeluarkan lembaga meteorologi tidak relevan bagi perencanaan jadwal tanam petani",
                "Pendampingan benih adaptif hanya diperlukan apabila pembangunan saluran irigasi tersier di desa telah rampung total",
                "Kabupaten dengan curah hujan rendah pasti selalu memiliki kualitas kesuburan tanah yang tidak memadai untuk pertanian",
            ],
            0,
            "Teks menyiratkan bahwa ketergantungan pada faktor alam (hujan) dapat diatasi melalui intervensi teknis yang bisa dikendalikan: irigasi tersier dan benih adaptif."
        ),
        _twk(
            "Bahasa Indonesia",
            "Dalam penyusunan surat dinas resmi, perhatikan penulisan singkatan serta akronim berikut:\n1. a.n. (atas nama)\n2. s.d. (sampai dengan)\n3. u.b. (untuk beliau)\n4. Yth. (Yang terhormat)\n5. dkk. (dan kawan-kawan)\n\nKalimat penutup atau alamat surat yang seluruh singkatannya sesuai EYD V adalah ...",
            [
                "Surat tugas ini berlaku mulai 12 s.d. 16 Oktober 2026, a.n. Kepala Kantor u.b. Kepala Bagian Umum.",
                "Surat tugas ini berlaku mulai 12 s/d 16 Oktober 2026, a/n Kepala Kantor u/b Kepala Bagian Umum.",
                "Surat tugas ini berlaku mulai 12 s.d 16 Oktober 2026, a.n Kepala Kantor u.b Kepala Bagian Umum.",
                "Surat tugas ini berlaku mulai 12 s.d. 16 Oktober 2026, A.n. Kepala Kantor U.b. Kepala Bagian Umum.",
                "Kepada Yth Bapak/Ibu Kepala Bidang, berkas rapat a.n panitia telah dikirim s/d pukul 16.00 WIB.",
            ],
            0,
            "Sesuai EYD V: singkatan gabungan huruf kecil dua huruf masing-masing diikuti titik (a.n., u.b., s.d.) dan tidak menggunakan garis miring (s/d, a/n) dalam ragam baku surat dinas."
        ),
        _twk(
            "Bahasa Indonesia",
            "Perhatikan kata baku dan makna presisi dalam paragraf hukum administrasi berikut:\n'Pejabat yang berwenang dapat memberikan ______ administratif kepada pegawai yang melanggar ketentuan disiplin, sembari menjamin seluruh proses pemeriksaan tetap menjaga asas ______ hingga putusan berkekuatan hukum tetap.'\n\nPasangan kata baku yang tepat untuk melengkapi kalimat tersebut adalah ...",
            [
                "sanksi ; praduga tak bersalah",
                "sangsi ; praduga tak bersalah",
                "sanksi ; praduga tidak bersalah",
                "sangsi ; persangkaan bersalah",
                "syarat ; ketidakterlibatan mutlak",
            ],
            0,
            "'Sanksi' berarti hukuman/tindakan memaksa (berbeda dengan 'sangsi' = ragu-ragu). Istilah hukum baku di Indonesia adalah 'asas praduga tak bersalah'."
        ),
    ],
}
