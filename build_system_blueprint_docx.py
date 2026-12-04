import os
import sys
import docx
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml import parse_xml, OxmlElement
from docx.oxml.ns import nsdecls, qn

def generate_blueprint_docx():
    doc = Document()

    # -------------------------------------------------------------
    # Page Setup: A4, 2.5 cm (1.0 inch) margins
    # -------------------------------------------------------------
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1.0)
        section.bottom_margin = Inches(1.0)
        section.left_margin = Inches(1.0)
        section.right_margin = Inches(1.0)

        # Header & Footer setup
        header = section.header
        hp = header.paragraphs[0]
        hp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        hrun = hp.add_run("WARGYM (ARENA FITNESS) — BLUEPRINT ARSITEKTUR SISTEM")
        hrun.font.name = "Segoe UI"
        hrun.font.size = Pt(8.5)
        hrun.font.color.rgb = RGBColor(148, 163, 184) # slate-400

        footer = section.footer
        fp = footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.LEFT
        frun = fp.add_run("Dokumen Spesifikasi Teknis & Arsitektur Database  |  Versi 2.0 (November 2026)")
        frun.font.name = "Segoe UI"
        frun.font.size = Pt(8.5)
        frun.font.color.rgb = RGBColor(148, 163, 184)

    # -------------------------------------------------------------
    # Styling Setup
    # -------------------------------------------------------------
    style_normal = doc.styles['Normal']
    font_normal = style_normal.font
    font_normal.name = 'Segoe UI'
    font_normal.size = Pt(10)
    font_normal.color.rgb = RGBColor(30, 41, 59) # slate-800

    # Colors
    BRAND_RED = RGBColor(225, 29, 72)     # #E11D48 (Rose-600)
    SLATE_900 = RGBColor(15, 23, 42)      # #0F172A
    SLATE_700 = RGBColor(51, 65, 85)      # #334155
    SLATE_500 = RGBColor(100, 116, 139)   # #64748B

    HEX_BRAND_RED = "E11D48"
    HEX_DARK_BG = "0F172A"
    HEX_LIGHT_BG = "F8FAFC"
    HEX_BORDER = "E2E8F0"
    HEX_CALLOUT_BG = "FFF1F2"
    HEX_CALLOUT_BORDER = "FDA4AF"

    # Helper functions
    def set_cell_background(cell, hex_color):
        tcPr = cell._tc.get_or_add_tcPr()
        for child in list(tcPr):
            if child.tag.endswith('shd'):
                tcPr.remove(child)
        shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{hex_color}"/>')
        tcPr.append(shd)

    def set_cell_margins(cell, top=100, bottom=100, left=140, right=140):
        tcPr = cell._tc.get_or_add_tcPr()
        tcMar = parse_xml(f'<w:tcMar {nsdecls("w")}><w:top w:w="{top}" w:type="dxa"/><w:bottom w:w="{bottom}" w:type="dxa"/><w:left w:w="{left}" w:type="dxa"/><w:right w:w="{right}" w:type="dxa"/></w:tcMar>')
        tcPr.append(tcMar)

    def set_table_borders(table, color=HEX_BORDER, sz="4", val="single"):
        tblPr = table._tbl.tblPr
        borders = parse_xml(f'''
            <w:tblBorders {nsdecls("w")}>
                <w:top w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:bottom w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:left w:val="none"/>
                <w:right w:val="none"/>
                <w:insideH w:val="{val}" w:sz="{sz}" w:space="0" w:color="{color}"/>
                <w:insideV w:val="none"/>
            </w:tblBorders>
        ''')
        tblPr.append(borders)

    def add_h1(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(20)
        p.paragraph_format.space_after = Pt(6)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = "Segoe UI"
        run.font.size = Pt(14.5)
        run.font.color.rgb = BRAND_RED
        return p

    def add_h2(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(14)
        p.paragraph_format.space_after = Pt(4)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = "Segoe UI"
        run.font.size = Pt(12)
        run.font.color.rgb = SLATE_900
        return p

    def add_h3(text):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.keep_with_next = True
        run = p.add_run(text)
        run.bold = True
        run.font.name = "Segoe UI"
        run.font.size = Pt(10.5)
        run.font.color.rgb = SLATE_700
        return p

    def add_p(text, bold_prefix=None, italic=False, space_after=5):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(space_after)
        p.paragraph_format.line_spacing = 1.15
        if bold_prefix:
            r_bold = p.add_run(bold_prefix)
            r_bold.bold = True
            r_bold.font.name = "Segoe UI"
            r_bold.font.size = Pt(10)
            r_bold.font.color.rgb = SLATE_900
        r_text = p.add_run(text)
        r_text.italic = italic
        r_text.font.name = "Segoe UI"
        r_text.font.size = Pt(10)
        r_text.font.color.rgb = SLATE_700
        return p

    def add_callout(text, title="CATATAN PENTING"):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.27)
        set_cell_background(cell, HEX_CALLOUT_BG)
        set_cell_margins(cell, top=140, bottom=140, left=180, right=180)
        
        tcPr = cell._tc.get_or_add_tcPr()
        borders = parse_xml(f'''
            <w:tcBorders {nsdecls("w")}>
                <w:top w:val="none"/>
                <w:bottom w:val="none"/>
                <w:left w:val="single" w:sz="24" w:space="0" w:color="{HEX_BRAND_RED}"/>
                <w:right w:val="none"/>
            </w:tcBorders>
        ''')
        tcPr.append(borders)

        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(3)
        r_title = p.add_run(f"📌 {title}: ")
        r_title.bold = True
        r_title.font.name = "Segoe UI"
        r_title.font.size = Pt(9.5)
        r_title.font.color.rgb = BRAND_RED

        r_body = p.add_run(text)
        r_body.font.name = "Segoe UI"
        r_body.font.size = Pt(9.5)
        r_body.font.color.rgb = SLATE_900
        
        # Add spacing after table
        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(6)

    def add_code_block(code_text):
        table = doc.add_table(rows=1, cols=1)
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        cell = table.cell(0, 0)
        cell.width = Inches(6.27)
        set_cell_background(cell, "0F172A") # slate-900
        set_cell_margins(cell, top=120, bottom=120, left=150, right=150)
        
        p = cell.paragraphs[0]
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.05
        run = p.add_run(code_text)
        run.font.name = "Consolas"
        run.font.size = Pt(8.5)
        run.font.color.rgb = RGBColor(226, 232, 240) # slate-200

        p_sp = doc.add_paragraph()
        p_sp.paragraph_format.space_before = Pt(0)
        p_sp.paragraph_format.space_after = Pt(6)

    # -------------------------------------------------------------
    # COVER / HEADER BANNER
    # -------------------------------------------------------------
    banner_table = doc.add_table(rows=1, cols=1)
    banner_table.alignment = WD_TABLE_ALIGNMENT.CENTER
    bcell = banner_table.cell(0, 0)
    bcell.width = Inches(6.27)
    set_cell_background(bcell, HEX_DARK_BG)
    set_cell_margins(bcell, top=260, bottom=260, left=240, right=240)

    bp = bcell.paragraphs[0]
    bp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    brun_tag = bp.add_run("WARGYM (ARENA FITNESS) • TECHNICAL SYSTEM SPECIFICATION\n")
    brun_tag.font.name = "Segoe UI"
    brun_tag.font.size = Pt(10)
    brun_tag.bold = True
    brun_tag.font.color.rgb = BRAND_RED

    brun_main = bp.add_run("BLUEPRINT ARSITEKTUR SISTEM & SPESIFIKASI REKAYASA\n")
    brun_main.font.name = "Segoe UI"
    brun_main.font.size = Pt(18)
    brun_main.bold = True
    brun_main.font.color.rgb = RGBColor(255, 255, 255)

    brun_sub = bp.add_run("Arsitektur Database, Use Case, Alur Bisnis, RBAC, dan Spesifikasi API\nVersi 2.0 • Standar Produksi Laravel 11")
    brun_sub.font.name = "Segoe UI"
    brun_sub.font.size = Pt(10)
    brun_sub.font.color.rgb = RGBColor(203, 213, 225)

    p_post_banner = doc.add_paragraph()
    p_post_banner.paragraph_format.space_after = Pt(10)

    # -------------------------------------------------------------
    # 1. RINGKASAN EKSEKUTIF
    # -------------------------------------------------------------
    add_h1("1. RINGKASAN EKSEKUTIF (EXECUTIVE SUMMARY)")
    
    add_p("WARGYM (Warung Gym / Arena Fitness) adalah sistem informasi manajemen pusat kebugaran terpadu (Integrated Gym Management System). Platform ini menggabungkan profil digital interaktif untuk calon anggota, portal mandiri member (self-service barcode/QR & payment gateway Midtrans), sistem kasir POS resepsionis, serta modul backoffice administrator untuk mengelola operasional harian, inventaris suplemen/minuman, dan laporan keuangan komprehensif.")

    add_h2("1.1 Konfigurasi Tarif Aktif (Master Pricing)")
    
    pricing_data = [
        ["Komponen Layanan", "Tarif Resmi", "Satuan / Durasi", "Keterangan Kebijakan"],
        ["Tiket Harian Gym (Daily Pass)", "Rp 10.000", "Per Kunjungan", "Bebas akses semua alat gym selama 1 hari (mandiri tanpa PT)"],
        ["Membership Gym Bulanan", "Rp 80.000", "1 Bulan (30 Hari)", "Akses tak terbatas selama 30 hari kalender (Durasi tunggal)"],
        ["Harian Personal Trainer (PT)", "Rp 30.000", "Per Sesi", "Sesi pendampingan latihan privat harian"],
        ["Membership Personal Trainer (PT)", "Rp 250.000", "1 Bulan", "10x sesi privat sebulan (wajib habis dalam 30 hari)"],
    ]

    tbl_pricing = doc.add_table(rows=len(pricing_data), cols=4)
    tbl_pricing.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_pricing)
    
    col_widths_p = [Inches(1.8), Inches(1.1), Inches(1.3), Inches(2.07)]
    for r_idx, row in enumerate(tbl_pricing.rows):
        is_header = (r_idx == 0)
        for c_idx, cell in enumerate(row.cells):
            cell.width = col_widths_p[c_idx]
            set_cell_margins(cell, top=90, bottom=90, left=110, right=110)
            if is_header:
                set_cell_background(cell, "1E293B")
            else:
                set_cell_background(cell, HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF")

            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            crun = cp.add_run(pricing_data[r_idx][c_idx])
            crun.font.name = "Segoe UI"
            crun.font.size = Pt(9)
            if is_header:
                crun.bold = True
                crun.font.color.rgb = RGBColor(255, 255, 255)
            elif c_idx == 1:
                crun.bold = True
                crun.font.color.rgb = BRAND_RED

    add_callout(
        "Sistem WARGYM HANYA memberlakukan paket keanggotaan 1 bulan (Rp 80.000). Sistem TIDAK menyediakan paket multi-bulan serentak (3 bulan, 6 bulan, maupun 1 tahun). Seluruh member memperpanjang langganan secara bulanan dengan prinsip Same Cycle Day renewal.",
        title="KEBIJAKAN PAKET TUNGGAL (1 BULAN)"
    )

    # -------------------------------------------------------------
    # 2. ARSITEKTUR TEKNOLOGI
    # -------------------------------------------------------------
    add_h1("2. ARSITEKTUR TEKNOLOGI (TECH STACK ARCHITECTURE)")
    
    add_p("Aplikasi dibangun menggunakan pola arsitektur Monolith Modern Model-View-Controller (MVC) berbasis framework Laravel 11. Arsitektur ini dirancang untuk kemudahan deployment, integritas data tinggi, performa respon cepat, serta perawatan jangka panjang yang efisien.")

    tech_specs = [
        ["Komponen / Layer", "Teknologi", "Versi / Standar", "Tujuan & Fungsi"],
        ["Backend Framework", "Laravel MVC", "11.x (PHP 8.2+)", "Business logic, route aggregation, Eloquent ORM, CSRF security"],
        ["Database Engine", "SQLite / MySQL", "SQLite 3 / MySQL 8.0+", "Penyimpanan relasional ACID-compliant untuk presensi & transaksi"],
        ["Presentation Layer", "Blade + Alpine.js", "Alpine 3.x", "Server-rendered markup dengan reaktivitas modal dan filter di browser"],
        ["Styling System", "Tailwind CSS JIT", "Tailwind 3 / 4", "Desain Dark Luxury Gym & Industrial Brutalist (Black/Red/Glass)"],
        ["Payment Gateway", "Midtrans Snap PHP", "Snap Core API", "Checkout online mandiri member (QRIS, GoPay, Virtual Account)"],
        ["Printing Engine", "Receipt CSS Print", "CSS Media Print", "Pencetakan struk transaksi kasir thermal 58mm/80mm instan"],
        ["Notification / Chat", "WhatsApp API", "wa.me click-to-chat", "Prefilled message langsung ke WhatsApp CS dan Coach Trainer"],
    ]

    tbl_tech = doc.add_table(rows=len(tech_specs), cols=4)
    tbl_tech.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_tech)
    col_widths_t = [Inches(1.5), Inches(1.3), Inches(1.3), Inches(2.17)]
    for r_idx, row in enumerate(tbl_tech.rows):
        is_header = (r_idx == 0)
        for c_idx, cell in enumerate(row.cells):
            cell.width = col_widths_t[c_idx]
            set_cell_margins(cell, top=80, bottom=80, left=110, right=110)
            if is_header:
                set_cell_background(cell, "1E293B")
            else:
                set_cell_background(cell, HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF")
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            crun = cp.add_run(tech_specs[r_idx][c_idx])
            crun.font.name = "Segoe UI"
            crun.font.size = Pt(8.5)
            if is_header:
                crun.bold = True
                crun.font.color.rgb = RGBColor(255, 255, 255)
            elif c_idx == 0:
                crun.bold = True

    # -------------------------------------------------------------
    # 3. MATRIKS PERAN & KONTROL AKSES (RBAC)
    # -------------------------------------------------------------
    add_h1("3. MATRIKS PERAN & KONTROL AKSES (ROLE-BASED ACCESS CONTROL)")
    add_p("Sistem menerapkan Role-Based Access Control (RBAC) ketat berbasis session guard auth.role:")
    
    add_p("1. Guest / Publik: Mengakses Company Profile, katalog fasilitas, etalase Personal Trainer, dan rincian harga paket.\n"
          "2. Member: Mengakses dashboard anggota, kartu barcode/QR presensi, riwayat kehadiran, perpanjangan mandiri via Midtrans Snap, pengajuan foto profil, dan kritik saran.\n"
          "3. Cashier (Kasir): Mengelola presensi member (scan barcode), penjualan tiket harian (Daily Pass Rp 10.000), pendaftaran member baru (Rp 80.000), POS produk suplemen/minuman, dan cetak struk.\n"
          "4. Admin: Mengelola data keanggotaan, approval renewal/foto profil, inventaris stok produk, pencatatan biaya operasional (expense), broadcast pengumuman, dan laporan keuangan komprehensif.\n"
          "5. Master Admin: Memiliki hak penuh admin ditambah wewenang manajemen akun kasir dan konfigurasi sistem tingkat lanjut.")

    rbac_matrix = [
        ["Modul / Fitur", "Guest", "Member", "Kasir", "Admin", "Master Admin"],
        ["Akses Company Profile & Fasilitas", "Ya", "Ya", "Ya", "Ya", "Ya"],
        ["Self-Service Presensi QR Member", "Tidak", "Ya", "Tidak", "Tidak", "Tidak"],
        ["Kartu Digital Barcode / QR Code", "Tidak", "Ya", "Tidak", "Tidak", "Tidak"],
        ["Perpanjangan Paket Online (Midtrans)", "Tidak", "Ya", "Tidak", "Tidak", "Tidak"],
        ["Scan Barcode Presensi Member", "Tidak", "Tidak", "Ya", "Ya", "Ya"],
        ["Penjualan Tiket Harian (Daily Pass 10k)", "Tidak", "Tidak", "Ya", "Ya", "Ya"],
        ["Registrasi Member Baru di Meja Kasir", "Tidak", "Tidak", "Ya", "Ya", "Ya"],
        ["Point of Sale (POS) Suplemen & Minuman", "Tidak", "Tidak", "Ya", "Ya", "Ya"],
        ["Cetak Struk Transaksi (Receipt Print)", "Tidak", "Tidak", "Ya", "Ya", "Ya"],
        ["Manajemen Stok & Log Mutasi Barang", "Tidak", "Tidak", "Tidak", "Ya", "Ya"],
        ["Pencatatan Biaya Operasional (Expense)", "Tidak", "Tidak", "Tidak", "Ya", "Ya"],
        ["Persetujuan Renewal & Foto Profil", "Tidak", "Tidak", "Tidak", "Ya", "Ya"],
        ["Laporan Keuangan & Unduh PDF", "Tidak", "Tidak", "Tidak", "Ya", "Ya"],
        ["Manajemen Akun Kasir & Backoffice", "Tidak", "Tidak", "Tidak", "Tidak", "Ya"],
    ]

    tbl_rbac = doc.add_table(rows=len(rbac_matrix), cols=6)
    tbl_rbac.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_rbac)
    col_widths_r = [Inches(2.4), Inches(0.7), Inches(0.7), Inches(0.7), Inches(0.7), Inches(1.07)]
    for r_idx, row in enumerate(tbl_rbac.rows):
        is_header = (r_idx == 0)
        for c_idx, cell in enumerate(row.cells):
            cell.width = col_widths_r[c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            if is_header:
                set_cell_background(cell, "1E293B")
            else:
                set_cell_background(cell, HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF")
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            val = rbac_matrix[r_idx][c_idx]
            crun = cp.add_run(val)
            crun.font.name = "Segoe UI"
            crun.font.size = Pt(8.5)
            if is_header:
                crun.bold = True
                crun.font.color.rgb = RGBColor(255, 255, 255)
            elif val == "Ya":
                crun.bold = True
                crun.font.color.rgb = RGBColor(16, 185, 129) # green-600
            elif val == "Tidak":
                crun.font.color.rgb = RGBColor(148, 163, 184) # slate-400

    # -------------------------------------------------------------
    # 4. DIAGRAM & SPESIFIKASI USE CASE
    # -------------------------------------------------------------
    add_h1("4. DIAGRAM & SPESIFIKASI USE CASE (USE CASE SPECIFICATION)")
    
    # Embed diagram image if available
    img_path = "wargym_usecase_diagram.png"
    if os.path.exists(img_path):
        p_img = doc.add_paragraph()
        p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_img.paragraph_format.space_before = Pt(6)
        p_img.paragraph_format.space_after = Pt(4)
        run_img = p_img.add_run()
        run_img.add_picture(img_path, width=Inches(6.0))
        p_cap = doc.add_paragraph()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(10)
        rcap = p_cap.add_run("Gambar 4.1 Diagram Use Case Lengkap Sistem WARGYM")
        rcap.font.name = "Segoe UI"
        rcap.font.size = Pt(8.5)
        rcap.italic = True
        rcap.font.color.rgb = SLATE_500

    usecases = [
        ["ID", "Nama Use Case", "Aktor", "Alur Kerja Utama", "Hasil / Output"],
        ["UC-01", "Eksplorasi Profil & Fasilitas", "Guest", "Pengunjung membuka katalog alat gym & profil PT.", "Informasi tarif & fasilitas tersampaikan."],
        ["UC-02", "Konsultasi PT via WhatsApp", "Guest / Member", "Klik tombol konsultasi dengan prefill pesan otomatis.", "Terhubung langsung ke chat WA pelatih."],
        ["UC-03", "Login & Autentikasi Member", "Member", "Input username/email dan password pada portal login.", "Session member dibuat dan masuk ke dasbor."],
        ["UC-04", "Tampilkan Barcode/QR Member", "Member", "Akses menu kartu digital untuk presensi kasir.", "Barcode/QR unik (checkin_code) dirender."],
        ["UC-05", "Self-Service Presensi QR", "Member", "Scan kamera mandiri di gym untuk presensi masuk.", "Checkin tercatat verified / pending."],
        ["UC-06", "Perpanjang Membership (Snap)", "Member", "Pilih paket Bulanan (80k), bayar via Midtrans Snap.", "Expires_at bertambah sesuai siklus tanggal."],
        ["UC-07", "Pengajuan Ubah Foto / Saran", "Member", "Upload foto profil baru atau kirim kritik dan saran.", "Request tercatat status pending untuk admin."],
        ["UC-08", "Scan Barcode Presensi Member", "Kasir / Admin", "Scan barcode member via kamera / barcode scanner.", "Status aktif terverifikasi, riwayat tersimpan."],
        ["UC-09", "Jual Tiket Daily Pass (10k)", "Kasir / Admin", "Input nama tamu, bayar Rp 10.000 (Tunai/QRIS).", "Daily guest, checkin, & transaksi tercatat."],
        ["UC-10", "Registrasi Member Baru (80k)", "Kasir", "Input profil, generate user login, bayar 80.000.", "Akun aktif 1 bulan dan cetak struk nota."],
        ["UC-11", "POS Penjualan Produk Retail", "Kasir", "Pilih produk, masukkan keranjang kasir, bayar.", "Stok berkurang, stock log tercatat, nota cetak."],
        ["UC-12", "Cetak Struk Pembayaran", "Kasir", "Klik cetak struk dari daftar transaksi kasir.", "Halaman struk thermal 58mm/80mm dicetak."],
        ["UC-13", "Manajemen Data Member", "Admin", "Tambah, ubah, perpanjang, atau bekukan data member.", "Basis data anggota terbarui secara akurat."],
        ["UC-14", "Manajemen Stok & Mutasi", "Admin", "Restock barang, penyesuaian stok opname fisik.", "Kuantitas produk sinkron dengan log mutasi."],
        ["UC-15", "Pencatatan Biaya Operasional", "Admin", "Input pengeluaran listrik, gaji, perawatan alat.", "Catatan expense tersimpan untuk pembukuan."],
        ["UC-16", "Rekapitulasi Laporan Keuangan", "Admin", "Filter laporan harian, bulanan, tahunan, cetak PDF.", "Laporan laba rugi dan ringkasan kas siap."],
    ]

    tbl_uc = doc.add_table(rows=len(usecases), cols=5)
    tbl_uc.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_table_borders(tbl_uc)
    col_widths_u = [Inches(0.6), Inches(1.5), Inches(0.9), Inches(1.8), Inches(1.47)]
    for r_idx, row in enumerate(tbl_uc.rows):
        is_header = (r_idx == 0)
        for c_idx, cell in enumerate(row.cells):
            cell.width = col_widths_u[c_idx]
            set_cell_margins(cell, top=70, bottom=70, left=80, right=80)
            if is_header:
                set_cell_background(cell, "1E293B")
            else:
                set_cell_background(cell, HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF")
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            crun = cp.add_run(usecases[r_idx][c_idx])
            crun.font.name = "Segoe UI"
            crun.font.size = Pt(8.5)
            if is_header:
                crun.bold = True
                crun.font.color.rgb = RGBColor(255, 255, 255)
            elif c_idx == 0:
                crun.bold = True
                crun.font.color.rgb = BRAND_RED

    # -------------------------------------------------------------
    # 5. ARSITEKTUR DATABASE & KAMUS DATA
    # -------------------------------------------------------------
    add_h1("5. ARSITEKTUR DATABASE & KAMUS DATA (DATA DICTIONARY)")
    add_p("Database relasional terdiri dari 17 tabel yang dikelompokkan ke dalam 5 domain operasional utama:")
    
    add_p("• Domain 1: Autentikasi & Akun Pengguna (users, sessions, password_reset_tokens)\n"
          "• Domain 2: Keanggotaan & Presensi (members, membership_plans, membership_subscriptions, daily_guests, checkins)\n"
          "• Domain 3: POS Kasir & Inventaris Barang (categories, products, product_stock_logs, transactions, transaction_items)\n"
          "• Domain 4: Beban Biaya & Operasional (expense_records)\n"
          "• Domain 5: Komunikasi & Layanan Member (announcements, member_feedbacks, membership_renewal_requests, profile_photo_change_requests)")

    # Data dictionary tables generator
    def render_data_dict(table_name, desc, columns):
        add_h2(f"Tabel: {table_name}")
        add_p(desc, italic=True, space_after=3)
        
        t = doc.add_table(rows=len(columns) + 1, cols=4)
        t.alignment = WD_TABLE_ALIGNMENT.CENTER
        set_table_borders(t)
        widths = [Inches(1.8), Inches(1.3), Inches(0.9), Inches(2.27)]
        
        headers = ["Nama Kolom", "Tipe Data", "Nullable", "Keterangan & Aturan Bisnis"]
        for c_idx, cell in enumerate(t.rows[0].cells):
            cell.width = widths[c_idx]
            set_cell_background(cell, "1E293B")
            set_cell_margins(cell, top=70, bottom=70, left=90, right=90)
            cp = cell.paragraphs[0]
            cp.paragraph_format.space_before = Pt(0)
            cp.paragraph_format.space_after = Pt(0)
            r = cp.add_run(headers[c_idx])
            r.bold = True
            r.font.name = "Segoe UI"
            r.font.size = Pt(8.5)
            r.font.color.rgb = RGBColor(255, 255, 255)

        for r_idx, col_data in enumerate(columns):
            row = t.rows[r_idx + 1]
            bg = HEX_LIGHT_BG if r_idx % 2 == 1 else "FFFFFF"
            for c_idx, cell in enumerate(row.cells):
                cell.width = widths[c_idx]
                set_cell_background(cell, bg)
                set_cell_margins(cell, top=60, bottom=60, left=90, right=90)
                cp = cell.paragraphs[0]
                cp.paragraph_format.space_before = Pt(0)
                cp.paragraph_format.space_after = Pt(0)
                r = cp.add_run(col_data[c_idx])
                r.font.name = "Segoe UI"
                r.font.size = Pt(8.5)
                if c_idx == 0:
                    r.bold = True
                    r.font.name = "Consolas"
                    r.font.size = Pt(8.0)

        p_end = doc.add_paragraph()
        p_end.paragraph_format.space_after = Pt(4)

    # 1. users
    render_data_dict(
        "users", "Menyimpan kredensial autentikasi pengguna dan hak peran sistem.",
        [
            ["id", "BIGINT UNSIGNED", "Tidak", "Primary Key (Auto Increment)"],
            ["name", "VARCHAR(255)", "Tidak", "Nama display resmi pengguna"],
            ["login", "VARCHAR(255)", "Tidak", "Username login unik (Unique Key)"],
            ["email", "VARCHAR(255)", "Tidak", "Alamat email unik pengguna"],
            ["role", "ENUM", "Tidak", "Peran: 'admin', 'master_admin', 'cashier', 'member'"],
            ["password", "VARCHAR(255)", "Tidak", "Hash sandi menggunakan algoritma bcrypt"],
            ["created_at / updated_at", "TIMESTAMP", "Ya", "Waktu pembuatan dan update data"],
        ]
    )

    # 2. members
    render_data_dict(
        "members", "Menyimpan profil fisik anggota, sisa masa aktif membership, dan barcode unik.",
        [
            ["id", "BIGINT UNSIGNED", "Tidak", "Primary Key"],
            ["user_id", "BIGINT UNSIGNED", "Ya", "Foreign Key ke users.id (1 to 1 relasi akun)"],
            ["full_name", "VARCHAR(255)", "Tidak", "Nama lengkap anggota sesuai identitas"],
            ["email", "VARCHAR(255)", "Ya", "Email kontak anggota"],
            ["phone", "VARCHAR(30)", "Ya", "Nomor WhatsApp aktif"],
            ["checkin_code", "VARCHAR(50)", "Ya", "Kode barcode/QR unik (misal: AGM-XXXXXX)"],
            ["profile_photo_path", "VARCHAR(255)", "Ya", "Path berkas foto profil anggota"],
            ["profile_photo_change_count", "TINYINT", "Tidak", "Jumlah riwayat pergantian foto (default: 0)"],
            ["joined_at", "DATE", "Ya", "Tanggal pertama kali mendaftar sebagai member"],
            ["expires_at", "DATE", "Ya", "Tanggal akhir jatuh tempo keanggotaan aktif"],
            ["last_membership_reminder_at", "TIMESTAMP", "Ya", "Waktu terakhir notifikasi masa aktif dikirim"],
            ["notes", "TEXT", "Ya", "Catatan khusus dari admin / kasir"],
        ]
    )

    # 3. membership_plans
    render_data_dict(
        "membership_plans", "Master paket keanggotaan gym. Hanya berisi paket tunggal 1 Bulan seharga Rp 80.000.",
        [
            ["id", "BIGINT UNSIGNED", "Tidak", "Primary Key"],
            ["name", "VARCHAR(255)", "Tidak", "Nama paket ('Bulanan')"],
            ["duration_months", "TINYINT UNSIGNED", "Tidak", "Durasi keanggotaan (Tetap: 1 bulan)"],
            ["price", "INTEGER UNSIGNED", "Tidak", "Tarif resmi paket: Rp 80.000"],
            ["description", "TEXT", "Ya", "Deskripsi fasilitas dan syarat paket"],
            ["is_active", "BOOLEAN", "Tidak", "Status paket dapat dipilih (default: true)"],
        ]
    )

    # 4. daily_guests
    render_data_dict(
        "daily_guests", "Menyimpan data tamu non-member yang membeli tiket kunjungan harian (Daily Pass).",
        [
            ["id", "BIGINT UNSIGNED", "Tidak", "Primary Key"],
            ["full_name", "VARCHAR(255)", "Tidak", "Nama pengunjung harian"],
            ["phone", "VARCHAR(30)", "Ya", "Nomor kontak tamu harian"],
            ["visit_type", "VARCHAR(50)", "Tidak", "Jenis kunjungan: 'daily_pass', 'regular'"],
            ["visit_at", "TIMESTAMP", "Tidak", "Waktu check-in kunjungan"],
        ]
    )

    # 5. checkins
    render_data_dict(
        "checkins", "Log riwayat kehadiran harian anggota gym dan tamu daily pass.",
        [
            ["id", "BIGINT UNSIGNED", "Tidak", "Primary Key"],
            ["member_id", "BIGINT UNSIGNED", "Ya", "FK ke members.id (jika anggota)"],
            ["daily_guest_id", "BIGINT UNSIGNED", "Ya", "FK ke daily_guests.id (jika tamu harian)"],
            ["checked_in_at", "TIMESTAMP", "Tidak", "Waktu presensi dilakukan"],
            ["checkin_method", "VARCHAR(50)", "Tidak", "'cashier', 'admin', 'qr_code', 'self_service'"],
            ["verification_status", "VARCHAR(50)", "Tidak", "'verified', 'pending', 'rejected'"],
            ["verified_at", "TIMESTAMP", "Ya", "Waktu verifikasi dilakukan"],
            ["verified_by", "BIGINT UNSIGNED", "Ya", "FK ke users.id (petugas kasir penanggung jawab)"],
        ]
    )

    # 6. transactions
    render_data_dict(
        "transactions", "Header transaksi finansial kasir dan payment gateway Midtrans.",
        [
            ["id", "BIGINT UNSIGNED", "Tidak", "Primary Key"],
            ["invoice", "VARCHAR(255)", "Tidak", "Nomor faktur unik (misal: INV-20261103-XXXX)"],
            ["snap_token", "VARCHAR(255)", "Ya", "Token pembayaran Midtrans Snap API"],
            ["member_id", "BIGINT UNSIGNED", "Ya", "FK ke members.id"],
            ["daily_guest_id", "BIGINT UNSIGNED", "Ya", "FK ke daily_guests.id (jika Daily Pass 10k)"],
            ["cashier_user_id", "BIGINT UNSIGNED", "Ya", "FK ke users.id (kasir yang melayani)"],
            ["type", "VARCHAR(50)", "Tidak", "'membership_payment', 'daily_pass', 'product_sale'"],
            ["customer_name", "VARCHAR(255)", "Tidak", "Nama pembeli / anggota"],
            ["amount", "INTEGER UNSIGNED", "Tidak", "Total nominal transaksi (misal: 80.000 atau 10.000)"],
            ["paid_amount", "INTEGER UNSIGNED", "Ya", "Nominal uang yang dibayarkan konsumen"],
            ["change_amount", "INTEGER UNSIGNED", "Ya", "Nominal uang kembalian"],
            ["payment_method", "VARCHAR(50)", "Ya", "'cash', 'qris', 'midtrans'"],
            ["payment_status", "VARCHAR(50)", "Tidak", "'pending', 'verified', 'cancelled'"],
            ["transaction_at", "TIMESTAMP", "Tidak", "Waktu terjadinya transaksi"],
        ]
    )

    # 7. products & product_stock_logs
    render_data_dict(
        "products", "Master data produk retail suplemen, minuman, dan aksesoris gym.",
        [
            ["id", "BIGINT UNSIGNED", "Tidak", "Primary Key"],
            ["category_id", "BIGINT UNSIGNED", "Ya", "FK ke categories.id"],
            ["name", "VARCHAR(255)", "Tidak", "Nama produk (misal: 'Protein Shake RTD')"],
            ["sku", "VARCHAR(100)", "Ya", "Kode stok barang unik"],
            ["price", "INTEGER UNSIGNED", "Tidak", "Harga jual produk kepada member/tamu"],
            ["stock", "INTEGER", "Tidak", "Sisa kuantitas barang fisik di kasir"],
            ["unit", "VARCHAR(50)", "Tidak", "Satuan: 'pcs', 'botol', 'sachet'"],
            ["is_active", "BOOLEAN", "Tidak", "Status produk aktif dijual"],
        ]
    )

    # -------------------------------------------------------------
    # 6. ALUR BISNIS INTI
    # -------------------------------------------------------------
    add_h1("6. ALUR BISNIS INTI (CORE BUSINESS WORKFLOWS)")

    add_h2("6.1 Presensi Check-in Member di Meja Kasir")
    add_p("1. Member tiba di gym dan menunjukkan kartu keanggotaan digital (Barcode / QR Code) melalui layar ponsel di URL /member/barcode.\n"
          "2. Kasir membuka menu /cashier/checkins?section=qr dan memindai barcode menggunakan scanner kamera atau barcode reader USB.\n"
          "3. Sistem memvalidasi kode checkin_code dan memeriksa tanggal kedaluwarsa expires_at pada tabel members.\n"
          "4. Jika masa aktif masih berlaku (expires_at >= hari ini), sistem menyimpan baris baru pada checkins dengan status 'verified', membunyikan indikator suara sukses, dan menampilkan foto member.\n"
          "5. Jika masa aktif telah habis, kasir mendapatkan notifikasi peringatan dan langsung menawarkan perpanjangan paket 1 bulan (Rp 80.000).")

    add_h2("6.2 Penjualan Tiket Tamu Harian (Daily Pass Rp 10.000)")
    add_p("1. Pengunjung non-member datang dan menuju meja resepsionis kasir.\n"
          "2. Kasir mengakses menu Daily Pass (/cashier/daily-payments).\n"
          "3. Kasir menginputkan nama pengunjung (dan nomor telepon jika tersedia). Kolom tarif otomatis terkunci pada nominal Rp 10.000.\n"
          "4. Kasir memilih metode bayar: Tunai atau QRIS Dinamis.\n"
          "   - Jika Tunai: Input uang diterima, sistem otomatis menghitung kembalian.\n"
          "   - Jika QRIS: Konsumen memindai kode QRIS kasir.\n"
          "5. Sistem secara atomik menyimpan entitas daily_guests, checkins (status: verified), dan transactions.\n"
          "6. Kasir mencetak struk nota thermal dan pengunjung dipersilakan masuk.")

    add_h2("6.3 Perpanjangan Membership (Prinsip Same Cycle Day)")
    add_p("Sistem menerapkan algoritma cerdas siklus tanggal jatuh tempo (Same Cycle Day Renewal) menggunakan fungsi Carbon addMonthsNoOverflow(1):")
    add_callout(
        "Jika member jatuh tempo setiap tanggal 26, lalu melakukan perpanjangan lebih awal pada tanggal 20, maka masa aktif baru tetap dihitung dari tanggal 26 bulan tersebut sehingga jatuh tempo berikutnya tetap tanggal 26 bulan depan. Tanggal kedaluwarsa tidak pernah maju atau merugikan sisa hari aktif member.",
        title="ALGORITMA SAME CYCLE DAY"
    )

    # -------------------------------------------------------------
    # 7. PANDUAN PENGEMBANG & AI ASSISTANT
    # -------------------------------------------------------------
    add_h1("7. PANDUAN PENGEMBANG & AI ASSISTANT (OPERATIONAL RULES)")
    
    add_p("Ketika membaca, memelihara, atau menambahkan fitur baru pada sistem ini, seluruh AI Agent dan pengembang wajib mematuhi panduan berikut:")
    
    add_p("1. Aturan Paket Keanggotaan: Jangan pernah menambahkan atau mengembalikan paket 3 bulan, 6 bulan, atau tahunan tanpa instruksi tertulis dari Product Owner. Durasi paket member mutlak 1 bulan (Rp 80.000).\n"
          "2. Aturan Tiket Harian: Tarif daily pass mutlak Rp 10.000 per kunjungan.\n"
          "3. Konsistensi Mutasi Stok: Setiap transaksi penjualan produk kasir wajib membuat catatan di product_stock_logs dan mengurangi products.stock.\n"
          "4. Pemisahan Akun & Profil: Autentikasi (login/password) selalu berada di tabel users, sedangkan atribut kebugaran, foto, barcode, dan expires_at selalu berada di tabel members.")

    add_h2("7.1 Indeks Berkas Kritis (Key Files Directory)")
    add_p("• Konfigurasi Database: .env dan config/database.php\n"
          "• Logika Rute: routes/web.php, routes/member.php, routes/cashier/, routes/admin/\n"
          "• Helper Transaksi & Siklus: app/Helpers/RouteHelpers.php\n"
          "• Controller Pembayaran Kasir: app/Http/Controllers/Cashier/\n"
          "• Template Blade Portal: resources/views/member/ dan resources/views/cashier/")

    # -------------------------------------------------------------
    # SAVE DOCUMENT
    # -------------------------------------------------------------
    out_paths = [
        "docs/BLUEPRINT_ARSITEKTUR_WARGYM.docx",
        "BLUEPRINT_ARSITEKTUR_WARGYM.docx"
    ]
    for p in out_paths:
        parent = os.path.dirname(p)
        if parent and not os.path.exists(parent):
            os.makedirs(parent, exist_ok=True)
        doc.save(p)
        print(f"Document saved successfully to: {p}")

if __name__ == "__main__":
    generate_blueprint_docx()

