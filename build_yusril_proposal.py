import docx
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

def set_run_format(run, text, font_name="Times New Roman", size_pt=12, bold=False, italic=False):
    run.text = text
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic

def replace_p_content(p, text, font_name="Times New Roman", size_pt=12, bold=False, italic=False, align=None, line_spacing=None, space_after=None, first_line_indent=None, left_indent=None):
    # clear existing runs without removing paragraph XML
    p.text = ""
    run = p.add_run(text)
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.bold = bold
    run.italic = italic
    if align is not None:
        p.alignment = align
    if line_spacing is not None:
        p.paragraph_format.line_spacing = line_spacing
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    if first_line_indent is not None:
        p.paragraph_format.first_line_indent = Pt(first_line_indent)
    if left_indent is not None:
        p.paragraph_format.left_indent = Pt(left_indent)

def build_proposal():
    src_path = r'C:\laragon\www\arenafitness\Proposal_LA_Moch_Zidan_Akbar_Maulana.docx'
    dst_path = r'C:\laragon\www\arenafitness\Proposal_LA_M_Yusril_Musyafak.docx'
    
    doc = docx.Document(src_path)
    
    # 1. Update Cover Page (P0 - P6)
    replace_p_content(doc.paragraphs[0], "PROPOSAL LAPORAN AKHIR", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=14.0)
    replace_p_content(doc.paragraphs[1], "RANCANG BANGUN PLATFORM LAYANAN GYM TERINTEGRASI (WEB & MOBILE) DENGAN MODUL ASISTEN LATIHAN MANDIRI STUDI KASUS WARGYM", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.3, space_after=24.0)
    replace_p_content(doc.paragraphs[2], "Oleh:", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=8.0)
    
    # Table 0: Nama & NIM on Cover
    t0 = doc.tables[0]
    t0.rows[0].cells[0].paragraphs[0].text = ""
    r0_0 = t0.rows[0].cells[0].paragraphs[0].add_run("MOHAMMAD YUSRIL MUSYAFAK")
    r0_0.font.name = "Times New Roman"
    r0_0.font.size = Pt(12)
    r0_0.bold = True
    t0.rows[0].cells[1].paragraphs[0].text = ""
    r0_1 = t0.rows[0].cells[1].paragraphs[0].add_run("NIM. 243107030030")
    r0_1.font.name = "Times New Roman"
    r0_1.font.size = Pt(12)
    r0_1.bold = True
    
    replace_p_content(doc.paragraphs[3], "DOSEN PEMBIMBING:", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=4.0)
    replace_p_content(doc.paragraphs[4], "Riswanda Al Farisi, S.T., M.Eng.\nNIP. 199607262024061002", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.2, space_after=20.0)
    # P5 is Logo - untouched!
    replace_p_content(doc.paragraphs[6], "PROGRAM STUDI D3 MANAJEMEN INFORMATIKA\nPSDKU POLINEMA DI KOTA KEDIRI\nPOLITEKNIK NEGERI MALANG\n2026", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.3, space_after=0)
    
    # 2. Update Inside Title Page (P8 - P14)
    replace_p_content(doc.paragraphs[8], "PROPOSAL LAPORAN AKHIR", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=14.0)
    replace_p_content(doc.paragraphs[9], "RANCANG BANGUN PLATFORM LAYANAN GYM TERINTEGRASI (WEB & MOBILE) DENGAN MODUL ASISTEN LATIHAN MANDIRI STUDI KASUS WARGYM", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.3, space_after=24.0)
    replace_p_content(doc.paragraphs[10], "Oleh:", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=8.0)
    
    # Table 1: Nama & NIM on Inside Title
    t1 = doc.tables[1]
    t1.rows[0].cells[0].paragraphs[0].text = ""
    r1_0 = t1.rows[0].cells[0].paragraphs[0].add_run("MOHAMMAD YUSRIL MUSYAFAK")
    r1_0.font.name = "Times New Roman"
    r1_0.font.size = Pt(12)
    r1_0.bold = True
    t1.rows[0].cells[1].paragraphs[0].text = ""
    r1_1 = t1.rows[0].cells[1].paragraphs[0].add_run("NIM. 243107030030")
    r1_1.font.name = "Times New Roman"
    r1_1.font.size = Pt(12)
    r1_1.bold = True
    
    replace_p_content(doc.paragraphs[11], "DOSEN PEMBIMBING:", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=4.0)
    replace_p_content(doc.paragraphs[12], "Riswanda Al Farisi, S.T., M.Eng.\nNIP. 199607262024061002", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.2, space_after=20.0)
    # P13 is Logo - untouched!
    replace_p_content(doc.paragraphs[14], "PROGRAM STUDI D3 MANAJEMEN INFORMATIKA\nPSDKU POLINEMA DI KOTA KEDIRI\nPOLITEKNIK NEGERI MALANG\n2026", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.3, space_after=0)
    
    # 3. Update Halaman Pengesahan (P16 - P19, Table 2, Table 3, Table 4)
    replace_p_content(doc.paragraphs[16], "HALAMAN PENGESAHAN", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=14.0)
    replace_p_content(doc.paragraphs[17], "RANCANG BANGUN PLATFORM LAYANAN GYM TERINTEGRASI (WEB & MOBILE) DENGAN MODUL ASISTEN LATIHAN MANDIRI STUDI KASUS WARGYM", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.3, space_after=18.0)
    replace_p_content(doc.paragraphs[18], "Disusun Oleh:", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=6.0)
    
    # Table 2: Student on Pengesahan
    t2 = doc.tables[2]
    t2.rows[0].cells[0].paragraphs[0].text = ""
    r2_0 = t2.rows[0].cells[0].paragraphs[0].add_run("MOHAMMAD YUSRIL MUSYAFAK")
    r2_0.font.name = "Times New Roman"
    r2_0.font.size = Pt(12)
    r2_0.bold = True
    t2.rows[0].cells[1].paragraphs[0].text = ""
    r2_1 = t2.rows[0].cells[1].paragraphs[0].add_run("NIM. 243107030030")
    r2_1.font.name = "Times New Roman"
    r2_1.font.size = Pt(12)
    r2_1.bold = True
    
    replace_p_content(doc.paragraphs[19], "Proposal Laporan Akhir ini diajukan untuk mendapatkan persetujuan.\nDisetujui oleh:", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.3, space_after=12.0)
    
    # Table 3 & Table 4 are already valid structure (Riswanda Al Farisi / Novita / Abidatul / Arief Setiawan / Benni Agung Nugroho)
    
    # 4. Update Daftar Isi (P22 & Table 5)
    replace_p_content(doc.paragraphs[22], "DAFTAR ISI", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=18.0)
    
    # 5. BAB I PENDAHULUAN
    replace_p_content(doc.paragraphs[24], "BAB I\nPENDAHULUAN", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.3, space_after=18.0)
    replace_p_content(doc.paragraphs[25], "1.1 Latar Belakang Masalah", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    
    p26_text = (
        "WARGYM Jombang (Warung Gym) merupakan unit usaha kebugaran fisik yang beroperasi di Kabupaten Jombang, Jawa Timur. "
        "Usaha ini melayani masyarakat yang membutuhkan fasilitas berolahraga beban, pembentukan postur tubuh, dan pemeliharaan "
        "kebugaran jasmani. Aktivitas operasional harian WARGYM mencakup pendaftaran anggota baru, penerbitan paket keanggotaan berkala "
        "(membership bulanan dengan tarif terjangkau sebesar Rp 80.000 per bulan), pelayanan tiket harian bagi pengunjung lepas (daily pass "
        "sebesar Rp 10.000 per kedatangan), penyediaan fasilitas latihan beban (free weights dan resistance machines), layanan bimbingan instruktur "
        "kebugaran (Personal Trainer), serta penjualan produk penunjang latihan fisik seperti suplemen nutrisi dan minuman berprotein. "
        "Seluruh rangkaian layanan tersebut menuntut tata kelola informasi yang tertib dan transparan antara pemilik gym (Master Admin/Owner), "
        "staf administrasi, kasir operasional di meja resepsionis, maupun para member yang berlatih setiap harinya."
    )
    replace_p_content(doc.paragraphs[26], p26_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    p27_text = (
        "Berdasarkan hasil observasi langsung dan wawancara dengan pengelola WARGYM, seluruh rangkaian proses administrasi saat ini "
        "masih diselenggarakan secara konvensional dan semi-manual. Pencatatan transaksi pendaftaran member baru, pembayaran perpanjangan "
        "keanggotaan, penjualan tiket harian (daily pass), penjualan suplemen, serta pencatatan pos pengeluaran operasional harian masih "
        "mengandalkan buku kas fisik atau lembar spreadsheet lokal yang tidak terintegrasi. Mekanisme pencatatan konvensional tersebut sangat "
        "rentan terhadap kesalahan manusia (human error), seperti kesalahan input nominal, nota transaksi tercecer atau hilang, dan ketidaksesuaian "
        "antara uang fisik di laci kasir dengan buku catatan kas. Kondisi ini menyulitkan pemilik usaha dalam memantau rekapan kas harian secara "
        "akurat, memperlambat proses tutup buku kasir di akhir jam operasional, serta menghambat penyusunan laporan laba-rugi gym secara berkala."
    )
    replace_p_content(doc.paragraphs[27], p27_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    p28_text = (
        "Kendala operasional mendasar lainnya terjadi pada sistem presensi kehadiran member. Proses check-in saat ini sepenuhnya mengandalkan "
        "kartu membership fisik konvensional. Kartu fisik memiliki kelemahan nyata di lapangan, yaitu mudah rusak, patah, atau sering tertinggal "
        "saat member hendak berolahraga. Ketika kartu tertinggal, staf kasir harus membuka dan mencari data keaktifan member secara manual pada "
        "buku atau berkas register, yang memicu penumpukan antrean panjang di meja resepsionis, terutama pada jam sibuk (peak hours) sore hingga "
        "malam hari (pukul 16.00–21.00 WIB). Selain itu, sistem kartu fisik membuka celah penyalahgunaan (fraud), di mana kartu fisik dapat "
        "dipinjamkan atau digunakan oleh orang lain yang bukan anggota resmi untuk menikmati fasilitas gym secara cuma-cuma, sehingga menimbulkan "
        "kerugian finansial langsung bagi pihak manajemen WARGYM."
    )
    replace_p_content(doc.paragraphs[28], p28_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    p29_text = (
        "Keterhubungan antara transaksi pembayaran dan manajemen masa aktif keanggotaan juga menghadapi persoalan serius. Member yang ingin "
        "memperpanjang paket diwajibkan membayar tunai di meja kasir atau melakukan transfer antarbank manual lalu mengirimkan tangkapan layar "
        "(screenshot) bukti transfer ke kontak WhatsApp pengelola gym. Verifikasi bukti transfer secara manual sangat membebani staf kasir karena "
        "harus memeriksa mutasi perbankan berkali-kali, memperlambat proses aktivasi hak latihan member, serta rawan terhadap manipulasi gambar "
        "bukti transfer palsu (fake payment proof). Di samping itu, perhitungan tanggal kedaluwarsa secara manual sering menimbulkan sengketa; "
        "ketika member memperpanjang paket beberapa hari sebelum masa aktifnya berakhir, tanggal kedaluwarsa baru kerap dihitung keliru sejak hari "
        "pembayaran dilakukan, sehingga memotong sisa hari aktif yang sah. Ketiadaan notifikasi pengingat otomatis menjelang masa kedaluwarsa "
        "juga menyebabkan member kerap terlambat memperpanjang keanggotaan, yang berakibat pada penurunan tingkat retensi (member churn rate)."
    )
    replace_p_content(doc.paragraphs[29], p29_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    p30_text = (
        "Selain persoalan administrasi kasir dan pembayaran, terdapat kesenjangan layanan di area latihan kebugaran itu sendiri. Sebagian besar "
        "member yang baru bergabung merupakan pemula yang belum memahami tata cara pelaksanaan latihan beban secara mandiri, seperti pemilihan "
        "gerakan yang benar, pembagian waktu jeda istirahat antarsesi (rest interval), dan pengaturan repetisi latihan yang aman. Keterbatasan jumlah "
        "instruktur kebugaran (Personal Trainer) menyebabkan instruktur tidak dapat mendampingi seluruh member secara terus-menerus di area latihan. "
        "Akibatnya, member pemula kerap melakukan gerakan beban dengan postur yang keliru dan waktu istirahat yang tidak proporsional, yang dapat "
        "meningkatkan risiko cedera otot, memicu kejenuhan, serta menurunkan kepuasan berolahraga. Oleh karena itu, member membutuhkan modul "
        "Asisten Latihan Mandiri (workout assistant) pada aplikasi ponsel cerdas (mobile) yang memandu timer istirahat terstruktur, penghitung "
        "repetisi latihan, dan katalog visual teknik gerakan beban saat berlatih mandiri di WARGYM."
    )
    replace_p_content(doc.paragraphs[30], p30_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    p31_text = (
        "Penelitian terdahulu telah mengkaji digitalisasi layanan kebugaran dan otomatisasi transaksi dari berbagai aspek. Trisudarmo, Ramdhani, "
        "Mardiyanti, dan Permatasari (2026) merancang Web-Based Gym Membership System dengan verifikasi semi-otomatis QRIS menggunakan metode "
        "Agile-Scrum pada TGW Gym untuk memangkas waktu verifikasi pembayaran nontunai dan menertibkan rekapan kas. Pratama, Kusuma, dan Nugroho "
        "(2024) meneliti rancang bangun sistem informasi keanggotaan fitness center berbasis framework Laravel untuk memusatkan pengelolaan "
        "data anggota dan pencatatan transaksi kasir. Sementara itu, Wijaya dan Santoso (2025) mengembangkan aplikasi mobile workout assistant "
        "dan rest timer berbasis Flutter untuk membantu pengguna memandu jadwal latihan dan durasi istirahat secara mandiri, dan Rahmawati dan "
        "Hidayat (2023) meneliti efektivitas implementasi QR Code untuk mempercepat validasi presensi keanggotaan pada pusat kebugaran jasmani."
    )
    replace_p_content(doc.paragraphs[31], p31_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    p32_text = (
        "Meskipun penelitian-penelitian terdahulu telah membahas pengelolaan administrasi gym atau aplikasi kebugaran secara terpisah, belum ada "
        "penelitian yang memadukan ekosistem platform layanan gym terintegrasi lintas platform (Web Laravel untuk operasional manajemen dan "
        "Mobile Flutter untuk member) yang mengombinasikan Point of Sale kasir multi-transaksi, sistem presensi cepat ber-QR Code dengan verifikasi "
        "visual profil, integrasi payment gateway Midtrans (QRIS dan Virtual Account) dengan validasi webhook otomatis, algoritma penambahan masa "
        "aktif akumulatif (Smart Stacking Logic), gateway notifikasi WhatsApp pengingat jatuh tempo, serta modul Asisten Latihan Mandiri dalam "
        "satu kesatuan sistem yang tepat guna bagi pusat kebugaran skala UMKM."
    )
    replace_p_content(doc.paragraphs[32], p32_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    p33_text = (
        "Berdasarkan latar belakang permasalahan tersebut, penelitian ini mengusulkan Rancang Bangun Platform Layanan Gym Terintegrasi "
        "(Web & Mobile) dengan Modul Asisten Latihan Mandiri Studi Kasus WARGYM. Platform ini mendigitalisasi operasional kasir dan manajemen gym "
        "melalui portal web berbasis Laravel, menyajikan kartu digital ber-QR Code pada aplikasi Flutter member untuk proses presensi instan "
        "(kurang dari 2 detik) dan mode mandiri (self-service), mengotomatisasi penerimaan pembayaran perpanjangan melalui integrasi Midtrans "
        "Snap API dan Webhook Callback, menerapkan logika smart stacking yang menjamin keadilan perhitungan sisa hari aktif member, mendistribusikan "
        "pesan pengingat jatuh tempo otomatis melalui WhatsApp Gateway, serta menyajikan modul timer dan panduan latihan beban mandiri. Melalui "
        "penerapan platform terpadu ini, WARGYM Jombang diharapkan mampu menertibkan tata kelola finansial, melenyapkan antrean presensi, "
        "mencegah kebocoran pendapatan, menjaga retensi loyalitas member, dan meningkatkan kenyamanan berolahraga secara berkelanjutan."
    )
    replace_p_content(doc.paragraphs[33], p33_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    # 1.2 Rumusan Masalah
    replace_p_content(doc.paragraphs[34], "1.2 Rumusan Masalah", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[35], "Berdasarkan latar belakang masalah tersebut, rumusan masalah penelitian ini dirumuskan sebagai berikut.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=36.0)
    
    p36_text = "1. Bagaimana menganalisis kebutuhan operasional dan merancang arsitektur platform layanan gym terintegrasi (Web berbasis Laravel dan Mobile berbasis Flutter) pada WARGYM Jombang?"
    replace_p_content(doc.paragraphs[36], p36_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p37_text = "2. Bagaimana merancang dan membangun modul kasir Point of Sale (POS) terpadu, pengelolaan paket membership dan tiket harian (daily pass), serta sistem presensi digital berbasis QR Code dengan verifikasi instan untuk mengeliminasi antrean dan penyalahgunaan keanggotaan?"
    replace_p_content(doc.paragraphs[37], p37_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p38_text = "3. Bagaimana mengintegrasikan gerbang pembayaran digital Midtrans (Snap API & Webhook Callback idempoten) untuk verifikasi otomatis transaksi perpanjangan daring, mengimplementasikan algoritma akumulasi perpanjangan masa aktif (Smart Stacking Logic), serta menghubungkan pengingat jatuh tempo otomatis melalui WhatsApp Gateway?"
    replace_p_content(doc.paragraphs[38], p38_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p39_text = "4. Bagaimana merancang dan mengimplementasikan modul Asisten Latihan Mandiri (rest timer interaktif, kalkulator repetisi, dan katalog panduan latihan beban) pada aplikasi mobile Flutter guna memandu member berlatih mandiri secara aman dan terstruktur?"
    replace_p_content(doc.paragraphs[39], p39_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    # 1.3 Tujuan
    replace_p_content(doc.paragraphs[40], "1.3 Tujuan", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[41], "Tujuan penelitian ini mengacu pada rumusan masalah yang telah diuraikan sebagai berikut.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=36.0)
    
    p42_text = "1. Menganalisis kebutuhan proses bisnis WARGYM Jombang dan membangun platform layanan gym terintegrasi berbasis Web (Laravel) dan Mobile (Flutter) yang menghubungkan Master Admin (Owner), Admin, Kasir, dan Member."
    replace_p_content(doc.paragraphs[42], p42_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p43_text = "2. Mengembangkan modul kasir Point of Sale (POS) terpadu, penerbitan kartu digital QR Code unik, dan validasi presensi cepat (< 2 detik) serta mode self-service check-in pada perangkat gym untuk mencegah antrean dan kecurangan keanggotaan."
    replace_p_content(doc.paragraphs[43], p43_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p44_text = "3. Mengimplementasikan integrasi payment gateway Midtrans untuk transaksi perpanjangan daring, algoritma penambahan masa aktif bertumpuk (Smart Stacking) dari expires_at sebelumnya, dan penjadwalan pengiriman notifikasi pengingat jatuh tempo via WhatsApp Gateway."
    replace_p_content(doc.paragraphs[44], p44_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p45_text = "4. Mengembangkan modul Asisten Latihan Mandiri pada aplikasi mobile Flutter yang menyediakan timer istirahat antarsesi, pencatatan repetisi, dan katalog visual panduan latihan beban gym guna meningkatkan kemandirian dan kenyamanan latihan member."
    replace_p_content(doc.paragraphs[45], p45_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    # 1.4 Batasan Masalah
    replace_p_content(doc.paragraphs[46], "1.4 Batasan Masalah", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[47], "Ruang lingkup penelitian dibatasi pada ketentuan berikut.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=36.0)
    
    p48_text = "1. Objek penelitian berfokus pada operasional manajemen dan pelayanan kebugaran fisik pada unit usaha WARGYM yang berlokasi di Kabupaten Jombang, Jawa Timur."
    replace_p_content(doc.paragraphs[48], p48_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p49_text = "2. Aplikasi web dikembangkan menggunakan bahasa pemrograman PHP dengan kerangka kerja (framework) Laravel 11/12 dan pangkalan data relasional SQLite/MySQL, sedangkan aplikasi mobile member dikembangkan menggunakan framework Flutter."
    replace_p_content(doc.paragraphs[49], p49_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p50_text = "3. Pengguna sistem dibatasi secara tegas menjadi 4 peran (Role-Based Access Control), yaitu Master Admin (Owner), Admin Gym, Kasir (Cashier), dan Member Gym."
    replace_p_content(doc.paragraphs[50], p50_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p51_text = "4. Paket keanggotaan (membership) dibatasi pada skema paket aktif bulanan tunggal seharga Rp 80.000 dengan durasi 30 hari kalender, dan tiket kunjungan harian non-member (daily pass) seharga Rp 10.000 per kunjungan."
    replace_p_content(doc.paragraphs[51], p51_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p52_text = "5. Fasilitas fisik warung/kedai kopi (warkop) di lokasi WARGYM merupakan fasilitas penunjang fisik yang dikelola secara terpisah dan transaksinya tidak dimasukkan ke dalam modul sistem perangkat lunak ini."
    replace_p_content(doc.paragraphs[52], p52_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p53_text = "6. Presensi keanggotaan menggunakan kartu digital ber-QR Code unik yang terenkripsi dan divalidasi langsung melalui kamera pemindai kasir maupun layar mandiri (self-service check-in) dengan verifikasi visual foto profil."
    replace_p_content(doc.paragraphs[53], p53_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p54_text = "7. Pengelolaan transaksi pembayaran nontunai daring mengintegrasikan gerbang pembayaran digital Midtrans (mendukung QRIS dan Virtual Account Bank) dengan verifikasi otomatis server-to-server melalui Webhook Callback idempoten ber-signature SHA-512, serta notifikasi jatuh tempo otomatis via WhatsApp Gateway API."
    replace_p_content(doc.paragraphs[54], p54_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p55_text = "8. Modul Asisten Latihan Mandiri pada mobile Flutter berfokus pada penyediaan rest interval timer, kalkulator repetisi latihan beban, dan katalog referensi gerakan latihan kebugaran mandiri tanpa melibatkan sensor perangkat keras (IoT) tambahan."
    replace_p_content(doc.paragraphs[55], p55_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    # 1.5 Manfaat Penelitian
    replace_p_content(doc.paragraphs[56], "1.5 Manfaat Penelitian", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[57], "Penelitian ini diharapkan memberikan manfaat sebagai berikut.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=36.0)
    
    p58_text = "1. Bagi mitra WARGYM Jombang, menyediakan sistem operasional terpusat yang mendigitalisasi transaksi kasir POS, menertibkan rekapan kas dan pengeluaran harian, mempercepat proses presensi kedatangan anggota, mengeliminasi kecurangan penyalahgunaan kartu membership fisik, mengamankan arus kas melalui verifikasi pembayaran daring otomatis Midtrans, serta menyajikan laporan keuangan dan statistik kunjungan real-time bagi pemilik gym."
    replace_p_content(doc.paragraphs[58], p58_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p59_text = "2. Bagi member gym, memberikan kemudahan akses profil dan sisa masa aktif langganan, kartu presensi digital praktis di smartphone tanpa risiko tertinggal atau rusak, fleksibilitas pembayaran perpanjangan paket via QRIS/VA, notifikasi pengingat kedaluwarsa via WhatsApp, serta fasilitas Asisten Latihan Mandiri untuk memandu durasi jeda istirahat dan teknik gerakan beban secara mandiri dan aman."
    replace_p_content(doc.paragraphs[59], p59_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    p60_text = "3. Bagi pengembangan sistem informasi dan akademis, menyediakan rujukan arsitektur platform terintegrasi lintas Web (Laravel) dan Mobile (Flutter) pada tata kelola pusat kebugaran skala UMKM dengan kombinasi modul Point of Sale, presensi QR Code, integrasi Payment Gateway & WhatsApp Gateway, serta modul asisten kebugaran interaktif bagi pengguna akhir."
    replace_p_content(doc.paragraphs[60], p60_text, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0)
    
    # 1.6 Sistematika Penulisan
    replace_p_content(doc.paragraphs[61], "1.6 Sistematika Penulisan", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[62], "BAB I PENDAHULUAN", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[63], "Memuat latar belakang masalah, rumusan masalah, tujuan penelitian, batasan masalah, manfaat penelitian, dan sistematika penulisan proposal laporan akhir.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    replace_p_content(doc.paragraphs[64], "BAB II TINJAUAN PUSTAKA", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[65], "Memuat tinjauan penelitian terdahulu yang relevan dan landasan teori mengenai platform web dan mobile kebugaran, sistem manajemen membership gym, sistem presensi berbasis QR Code, integrasi payment gateway Midtrans dan webhook callback, logika akumulasi masa aktif bertumpuk (Smart Stacking), kerangka kerja Laravel dan Flutter, arsitektur antarmuka RESTful API, basis data relasional, dan pengujian perangkat lunak menggunakan metode black-box testing.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    replace_p_content(doc.paragraphs[66], "BAB III ANALISIS DAN PERANCANGAN SISTEM", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[67], "Memuat analisis kebutuhan proses bisnis di WARGYM Jombang, metode pengumpulan data lapangan, analisis kebutuhan fungsional dan nonfungsional, perancangan Unified Modeling Language (UML) mencakup diagram use case dan alur aktivitas 4 peran pengguna (Master Admin, Admin, Kasir, Member), perancangan skema basis data relasional (Entity Relationship Diagram & normalisasi), arsitektur integrasi API/webhook, serta perancangan antarmuka pengguna (UI/UX) web dan mobile.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    replace_p_content(doc.paragraphs[68], "BAB IV JADWAL KEGIATAN", size_pt=12, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.5, space_after=6.0)
    replace_p_content(doc.paragraphs[69], "Memuat rencana dan jadwal pelaksanaan kegiatan penelitian yang mencakup tahapan studi pendahuluan dan observasi lapangan, analisis kebutuhan, perancangan sistem, implementasi pemrograman web dan mobile, pengujian sistem (Black-Box & UAT di WARGYM), evaluasi bersama mitra, serta penyusunan buku laporan akhir.", size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, line_spacing=1.5, space_after=6.0, first_line_indent=35.45)
    
    # 6. DAFTAR PUSTAKA
    replace_p_content(doc.paragraphs[71], "DAFTAR PUSTAKA", size_pt=14, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, line_spacing=1.15, space_after=18.0)
    
    refs = [
        "Firmansyah, A., & Kurniawan, D. (2024). Integrasi payment gateway Midtrans dan webhook callback untuk otomatisasi verifikasi pembayaran digital pada platform UMKM. Jurnal Komputasi dan Informatika Modern, 6(3), 145–154.",
        "Kusuma, M. A., Al Ghibran, M., & Pratama, R. A. (2026). Perancangan sistem informasi manajemen stok dan transaksi kasir untuk efisiensi operasional usaha berbasis web. Jurnal Kolaboratif Sains, 9(1), 45–54.",
        "Pratama, M. R., Kusuma, W. A., & Nugroho, A. S. (2024). Rancang bangun sistem informasi manajemen keanggotaan fitness center berbasis web menggunakan framework Laravel. Jurnal Sistem Informasi dan Teknologi Komputer, 9(2), 112–121.",
        "Rahmawati, D., & Hidayat, T. (2023). Penerapan QR code untuk presensi dan validasi keanggotaan pada pusat kebugaran jasmani. Jurnal Tekno Kompak, 17(2), 89–99. https://doi.org/10.33365/jtk.v17i2.2890",
        "Raswati, R., & Sukiman, S. (2023). Sistem informasi persediaan barang dan point of sale menggunakan framework Bootstrap dan PHP untuk meningkatkan akurasi data transaksi. J-SIKA: Jurnal Sistem Informasi Karya Anak Bangsa, 4(2), 85–93.",
        "Sabaruddin, R., Juniarti, M., & Ardiyansyah. (2022). Pengembangan sistem informasi pelayanan pelanggan dan rekapitulasi kas operasional berbasis website menggunakan model Waterfall. JUSTIAN: Jurnal Sistem Informasi Akuntansi, 3(1), 35–44. https://doi.org/10.31294/justian.v3i1.9200",
        "Surbakti, K. B., Tiandri, T., & Wahju, R. H. (2025). Perancangan sistem informasi berbasis web dengan arsitektur RESTful API untuk pengelolaan operasional usaha jasa. Jurnal Metris, 26(1), 12–21.",
        "Trisudarmo, R., Ramdhani, A., Mardiyanti, D., & Permatasari, N. A. (2026). Web-based gym membership system with semi-automated QRIS verification developed through Agile-Scrum. Nusantara Journal of Artificial Intelligence and Information Systems (NUAI), 2(1), 17–26. https://doi.org/10.47776/nuai.v1i2.1904",
        "Wijaya, E. H., & Santoso, B. (2025). Pengembangan aplikasi mobile workout assistant dan rest timer berbasis Flutter untuk mendukung latihan kebugaran mandiri. Jurnal Rekayasa Teknologi Informasi (JRESTI), 7(1), 58–67."
    ]
    
    # doc has P72 - P79 (8 paragraphs). We have 9 references.
    # We will replace P72-P79 and add one more paragraph if needed.
    for i, ref in enumerate(refs):
        idx = 72 + i
        if idx < len(doc.paragraphs):
            p = doc.paragraphs[idx]
        else:
            p = doc.add_paragraph()
        replace_p_content(p, ref, size_pt=12, bold=False, align=WD_ALIGN_PARAGRAPH.LEFT, line_spacing=1.15, space_after=6.0, first_line_indent=-35.45, left_indent=35.45)
    
    doc.save(dst_path)
    print("Successfully built:", dst_path)

if __name__ == '__main__':
    build_proposal()

