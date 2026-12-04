# BLUEPRINT ARSITEKTUR SISTEM WARGYM (ARENA FITNESS)
> **Versi Dokumen:** 2.0  
> **Klasifikasi:** Dokumen Arsitektur & Spesifikasi Rekayasa Sistem  
> **Terakhir Diperbarui:** November 2026  
> **Target Audiens:** Pengembang Perangkat Lunak, Product Owner, AI Coding Assistant, System Administrator  

---

## 1. RINGKASAN EKSEKUTIF (EXECUTIVE SUMMARY)

### 1.1 Gambaran Umum Sistem
**WARGYM (Warung Gym / Arena Fitness)** adalah platform manajemen pusat kebugaran terpadu (*Integrated Gym Management System*) yang menggabungkan:
1. **Digital Presence & Public Profile**: Profil interaktif, etalase peralatan, katalog pelatih pribadi (*Personal Trainer*), rincian harga, serta integrasi Google Maps & WhatsApp.
2. **Member Self-Service Portal**: Dasbor anggota, kartu keanggotaan digital berbasis Barcode & QR Code, statistik kehadiran, perpanjangan keanggotaan mandiri via Payment Gateway (Midtrans Snap), serta pengajuan perubahan profil.
3. **Front-Desk Reception & Cashier POS**: Operasional kasir harian, verifikasi presensi instan, registrasi anggota baru, penjualan tiket kunjungan harian (*Daily Pass*), Point of Sale (POS) suplemen/minuman/aksesoris, dan pencetakan struk transaksi.
4. **Admin & Backoffice Management**: Analisis operasional harian, manajemen paket membership, inventaris & mutasi stok produk, pencatatan biaya operasional (*expenses*), broadcast pengumuman, kotak saran (*feedback*), dan laporan keuangan komprehensif.

### 1.2 Konfigurasi Tarif Aktif (Master Pricing)
| Komponen Layanan | Tarif Resmi | Keterangan |
|---|---|---|
| **Tiket Harian Gym (Daily Pass)** | **Rp 10.000 / kunjungan** | Akses bebas seluruh alat gym selama 1 hari (tanpa PT) |
| **Membership Gym Bulanan** | **Rp 80.000 / bulan** | Akses tanpa batas selama 30 hari kalender |
| **Harian Personal Trainer (PT)** | **Rp 30.000 / sesi** | Sesi pendampingan privat harian |
| **Membership Personal Trainer (PT)**| **Rp 250.000 / bulan** | 10x pertemuan privat sebulan (hangus dalam 30 hari) |

> **Catatan Kebijakan Keanggotaan:**  
> Sistem WARGYM **hanya memberlakukan paket keanggotaan 1 bulan** (tidak ada paket serentak 3 bulan, 6 bulan, maupun 1 tahun). Seluruh anggota memperpanjang masa aktif secara bulanan (*same cycle day renewal*).

---

## 2. ARSITEKTUR TEKNOLOGI (TECH STACK ARCHITECTURE)

### 2.1 Arsitektur Tingkat Tinggi
Aplikasi dibangun di atas arsitektur **Monolith Modern Model-View-Controller (MVC)** yang diperkaya dengan komponen reaktif client-side ringan:

```mermaid
flowchart TD
    subgraph ClientLayer["1. Client / Presentation Layer"]
        PublicUser["Pengunjung Publik (Browser)"]
        MemberUser["Member Gym (Mobile / Desktop)"]
        CashierUser["Petugas Kasir (Terminal POS / PC Kasir)"]
        AdminUser["Administrator (Laptop / Desktop Backoffice)"]
    end

    subgraph EdgeLayer["2. Web Server & Network Layer"]
        WebServer["Web Server (Nginx / Apache Laragon / PHP 8.2 Built-in)"]
        RoutingEngine["Laravel HTTP Kernel & Routing Engine"]
    end

    subgraph AppLayer["3. Application Layer (Laravel 11)"]
        subgraph Middlewares["Middleware Pipeline"]
            SessionAuth["Auth & Multi-Role Middleware"]
            CSRF["VerifyCsrfToken Middleware"]
        end
        subgraph Controllers["Controller Domain Modules"]
            PublicCtrl["MemberPortalController (Public & Front Pages)"]
            MemberCtrl["MemberPortalController & PaymentController"]
            CashierCtrl["Cashier Controllers (POS, Checkin, Transaction)"]
            AdminCtrl["Admin Controllers (Member, Inventory, Reports)"]
        end
        subgraph Models["Eloquent ORM Domain Models"]
            M_User["User & Session"]
            M_Member["Member & Subscriptions"]
            M_Checkin["Checkin & DailyGuest"]
            M_POS["Product, Category, StockLog"]
            M_Tx["Transaction & Items"]
            M_Ops["Expense, Announcement, Feedback"]
        end
    end

    subgraph StorageLayer["4. Persistence & Storage Layer"]
        RelationalDB[("Database Engine (SQLite / MySQL)")]
        FileStorage["File Storage (public/uploads, images, videos)"]
    end

    subgraph ExternalServices["5. External Integrations"]
        MidtransAPI["Midtrans Snap Gateway (QRIS, VA, E-Wallet)"]
        WhatsAppAPI["WhatsApp Click-to-Chat Gateway (wa.me)"]
        GoogleMaps["Google Maps Embed & Reviews"]
    end

    ClientLayer --> WebServer
    WebServer --> RoutingEngine
    RoutingEngine --> Middlewares
    Middlewares --> Controllers
    Controllers --> Models
    Models --> StorageLayer
    Controllers --> ExternalServices
```

### 2.2 Spesifikasi Tech Stack
* **Runtime & Backend Framework**: PHP 8.2+ dengan **Laravel 11**
* **Database Driver**: **SQLite** (lokal & testing) dan mendukung **MySQL 8.0+** (produksi)
* **Frontend UI**:
  * Template Engine: **Blade Templating Engine**
  * Client Interactivity: **Alpine.js 3.x** (state management kartu, modal, filter)
  * CSS Engine: **Tailwind CSS JIT** + Desain Kustom *Industrial Brutalist & Dark Luxury Gym Theme*
  * Font & Simbol: Google Fonts (*Oswald*, *JetBrains Mono*, *Hanken Grotesk*) & *Google Material Symbols*
* **Payment Gateway**: **Midtrans Snap PHP SDK** (Snap Token generasi dinamis)
* **Pencetakan**: Thermal Receipt Print Engine (HTML/CSS Print Media Friendly)

---

## 3. MATRIKS PERAN & KONTROL AKSES (RBAC)

Sistem menerapkan Role-Based Access Control terbagi menjadi 5 entitas peran:

```mermaid
graph TD
    User([Pengguna Masuk]) --> CheckRole{Cek Session 'auth.role'}
    CheckRole -->|guest| RoleGuest[Public / Calon Member]
    CheckRole -->|member| RoleMember[Member Terdaftar]
    CheckRole -->|cashier| RoleCashier[Kasir / Resepsionis]
    CheckRole -->|admin| RoleAdmin[Admin Operasional]
    CheckRole -->|master_admin| RoleMaster[Master Admin / Superuser]

    RoleGuest --> RoutePublic["Company Profile, Info Paket, Katalog PT, Fasilitas, Login"]
    RoleMember --> RouteMember["Dashboard Member, Barcode QR, Riwayat Presensi, Bayar Midtrans"]
    RoleCashier --> RouteCashier["POS Kasir, Scan QR Checkin, Jual Daily Pass, Registrasi Member"]
    RoleAdmin --> RouteAdmin["Kelola Member, Inventaris Stok, Expense, Laporan Keuangan"]
    RoleMaster --> RouteAdmin
    RoleMaster --> RouteCashier
```

### 3.1 Rincian Matriks Izin (Permission Matrix)
| Fitur / Modul | Public / Guest | Member | Kasir | Admin | Master Admin |
|---|:---:|:---:|:---:|:---:|:---:|
| Akses Company Profile, Fasilitas, Trainer | ✅ | ✅ | ✅ | ✅ | ✅ |
| Self-Service Check-in QR | ❌ | ✅ | ❌ | ❌ | ❌ |
| Kartu Digital Barcode / QR | ❌ | ✅ | ❌ | ❌ | ❌ |
| Perpanjangan Paket Mandiri (Midtrans) | ❌ | ✅ | ❌ | ❌ | ❌ |
| Request Ganti Foto & Kirim Feedback | ❌ | ✅ | ❌ | ❌ | ❌ |
| Scan & Validasi Check-in Member | ❌ | ❌ | ✅ | ✅ | ✅ |
| Jual Tiket Kunjungan Harian (Daily Pass 10k)| ❌ | ❌ | ✅ | ✅ | ✅ |
| Registrasi Member Baru di Meja Kasir | ❌ | ❌ | ✅ | ✅ | ✅ |
| Penjualan POS Suplemen / Minuman | ❌ | ❌ | ✅ | ✅ | ✅ |
| Cetak Struk Transaksi (Receipt Print) | ❌ | ❌ | ✅ | ✅ | ✅ |
| Manajemen Stok Barang & Stock Logs | ❌ | ❌ | ❌ | ✅ | ✅ |
| Catatan Pengeluaran (Expense Records) | ❌ | ❌ | ❌ | ✅ | ✅ |
| Approval Renewal & Foto Profil | ❌ | ❌ | ❌ | ✅ | ✅ |
| Laporan Keuangan Harian/Bulanan/Tahunan | ❌ | ❌ | ❌ | ✅ | ✅ |
| Manajemen Akun Kasir & User Backoffice | ❌ | ❌ | ❌ | ❌ | ✅ |

---

## 4. DIAGRAM & SPESIFIKASI USE CASE (USE CASE SPECIFICATIONS)

### 4.1 Diagram Use Case Sistem

```mermaid
flowchart LR
    subgraph Actors["Aktor Sistem"]
        Guest((Pengunjung))
        Member((Member))
        Cashier((Kasir))
        Admin((Admin))
    end

    subgraph UC_Public["Sub-Sistem Publik & Profil"]
        UC01["UC-01: Eksplorasi Profil & Fasilitas"]
        UC02["UC-02: Konsultasi PT via WhatsApp"]
    end

    subgraph UC_Member["Sub-Sistem Portal Member"]
        UC03["UC-03: Login & Lupa Password"]
        UC04["UC-04: Tampilkan Kartu Barcode/QR"]
        UC05["UC-05: Self-Service Check-in"]
        UC06["UC-06: Perpanjang Membership (Midtrans)"]
        UC07["UC-07: Pengajuan Ubah Foto & Feedback"]
    end

    subgraph UC_Cashier["Sub-Sistem Kasir & Presensi"]
        UC08["UC-08: Scan / Manual Check-in Member"]
        UC09["UC-09: Tiket Daily Pass Harian (10k)"]
        UC10["UC-10: Pendaftaran & Pembayaran Member (80k)"]
        UC11["UC-11: POS Penjualan Produk & Cetak Struk"]
    end

    subgraph UC_Admin["Sub-Sistem Admin Backoffice"]
        UC12["UC-12: Manajemen Member & Paket Langganan"]
        UC13["UC-13: Manajemen Stok & Log Mutasi Barang"]
        UC14["UC-14: Pencatatan Biaya Operasional (Expense)"]
        UC15["UC-15: Rekapitulasi & Unduh Laporan Keuangan"]
        UC16["UC-16: Persetujuan Request Renewal & Foto"]
    end

    Guest --> UC01
    Guest --> UC02

    Member --> UC03
    Member --> UC04
    Member --> UC05
    Member --> UC06
    Member --> UC07

    Cashier --> UC08
    Cashier --> UC09
    Cashier --> UC10
    Cashier --> UC11

    Admin --> UC08
    Admin --> UC12
    Admin --> UC13
    Admin --> UC14
    Admin --> UC15
    Admin --> UC16
```

### 4.2 Tabel Spesifikasi Use Case Inti
| ID | Nama Use Case | Aktor | Pre-kondisi | Alur Kerja Utama | Post-kondisi |
|---|---|---|---|---|---|
| **UC-04** | Tampilkan Kartu Digital | Member | Sudah login ke portal member | 1. Buka menu `/member/barcode`.<br>2. Sistem merender kode batang & QR Code unik berdasarkan `checkin_code`. | QR/Barcode siap dipindai kamera kasir. |
| **UC-05** | Self-Service Check-in | Member | Membawa perangkat dan terdaftar | 1. Member mengakses `/member-checkin`.<br>2. Input kode member atau scan kamera.<br>3. Sistem memeriksa status keaktifan (`expires_at`). | Data check-in tercatat status `verified` jika aktif atau `pending` jika kedaluwarsa. |
| **UC-06** | Perpanjang Membership Online | Member | Login & masa aktif hampir/sudah habis | 1. Buka menu `/member/membership`.<br>2. Pilih paket langganan (Bulanan Rp 80.000 / 1 Bulan).<br>3. Sistem membuat transaksi `pending` dan request Snap Token ke Midtrans.<br>4. Member menyelesaikan pembayaran QRIS/VA.<br>5. Sistem memverifikasi transaksi dan memperpanjang `expires_at`. | Masa aktif member diperpanjang tanpa mengubah siklus hari kedaluwarsa. |
| **UC-08** | Presensi Kasir (Scan QR) | Kasir | Login kasir, kamera scanner siap | 1. Kasir membuka `/cashier/checkins?section=qr`.<br>2. Kasir memindai QR kartu member.<br>3. Sistem memvalidasi barcode, menampilkan foto profil, nama, dan sisa hari aktif.<br>4. Sistem menyimpan record checkin baru. | Presensi berhasil diverifikasi, suara/indikator visual sukses muncul. |
| **UC-09** | Kunjungan Tamu Harian (Daily Pass) | Kasir | Pengunjung non-member datang | 1. Kasir membuka menu Daily Pass.<br>2. Input nama tamu, nomor telepon (opsional).<br>3. Tarif otomatis terisi **Rp 10.000**.<br>4. Pilih metode pembayaran (Tunai / QRIS).<br>5. Jika tunai, masukkan uang diterima dan hitung kembalian.<br>6. Sistem membuat entitas `daily_guests`, `checkins`, dan `transactions`. | Kunjungan harian tercatat, struk dapat langsung dicetak. |
| **UC-10** | Registrasi Member di Kasir | Kasir | Calon member mendaftar langsung | 1. Kasir membuka `/cashier/transactions/register-member`.<br>2. Isi nama, email, username, password awal, nomor telepon.<br>3. Pilih durasi bulan (otomatis dikali **Rp 80.000**).<br>4. Proses pembayaran tunai/QRIS.<br>5. Sistem membuat `users`, `members`, `membership_subscriptions`, dan `transactions`. | Akun aktif seketika dan struk pendaftaran dicetak. |
| **UC-11** | POS Penjualan Produk | Kasir | Pelanggan membeli produk retail | 1. Kasir memilih produk (suplemen, minuman, dll.).<br>2. Sistem memvalidasi ketersediaan stok.<br>3. Masukkan ke keranjang kasir.<br>4. Hitung total, input pembayaran, cetak struk.<br>5. Sistem otomatis memotong stok dan mencatat `product_stock_logs`. | Stok produk berkurang, arus kas penjualan tercatat. |

---

## 5. ARSITEKTUR DATABASE & ENTITY RELATIONSHIP DIAGRAM (ERD)

### 5.1 Visualisasi ERD Lengkap

```mermaid
erDiagram
    USERS ||--o| MEMBERS : "1 to 0..1 (user_id)"
    USERS ||--o{ TRANSACTIONS : "cashier_user_id"
    USERS ||--o{ CHECKINS : "verified_by"
    USERS ||--o{ PRODUCT_STOCK_LOGS : "user_id"
    USERS ||--o{ MEMBERSHIP_RENEWAL_REQUESTS : "reviewed_by"
    USERS ||--o{ PROFILE_PHOTO_CHANGE_REQUESTS : "reviewed_by"
    USERS ||--o{ MEMBER_FEEDBACKS : "user_id"
    USERS ||--o{ SESSIONS : "user_id"

    MEMBERS ||--o{ MEMBERSHIP_SUBSCRIPTIONS : "member_id"
    MEMBERSHIP_PLANS ||--o{ MEMBERSHIP_SUBSCRIPTIONS : "membership_plan_id"
    MEMBERS ||--o{ MEMBERSHIP_RENEWAL_REQUESTS : "member_id"
    MEMBERSHIP_PLANS ||--o{ MEMBERSHIP_RENEWAL_REQUESTS : "membership_plan_id"
    MEMBERS ||--o{ PROFILE_PHOTO_CHANGE_REQUESTS : "member_id"
    MEMBERS ||--o{ MEMBER_FEEDBACKS : "member_id"

    MEMBERS ||--o{ CHECKINS : "member_id"
    DAILY_GUESTS ||--o{ CHECKINS : "daily_guest_id"

    MEMBERS ||--o{ TRANSACTIONS : "member_id"
    DAILY_GUESTS ||--o{ TRANSACTIONS : "daily_guest_id"
    TRANSACTIONS ||--|{ TRANSACTION_ITEMS : "transaction_id"

    CATEGORIES ||--o{ PRODUCTS : "category_id"
    PRODUCTS ||--o{ TRANSACTION_ITEMS : "product_id"
    PRODUCTS ||--o{ PRODUCT_STOCK_LOGS : "product_id"

    USERS {
        bigint id PK
        string name
        string login UK
        string email UK
        string role "admin, master_admin, cashier, member"
        string password
        timestamp created_at
        timestamp updated_at
    }

    MEMBERS {
        bigint id PK
        bigint user_id FK "nullable, UK"
        string full_name
        string email UK "nullable"
        string phone "nullable"
        string checkin_code UK "nullable"
        string profile_photo_path "nullable"
        tinyint profile_photo_change_count
        date joined_at
        date expires_at
        timestamp last_membership_reminder_at
        text notes
        timestamps created_at_updated_at
    }

    MEMBERSHIP_PLANS {
        bigint id PK
        string name UK
        tinyint duration_months
        integer price "default: 80000 utk bulanan"
        text description
        boolean is_active
        timestamps created_at_updated_at
    }

    MEMBERSHIP_SUBSCRIPTIONS {
        bigint id PK
        bigint member_id FK
        bigint membership_plan_id FK
        date start_date
        date end_date
        integer amount_paid
        string payment_method "cash, qris, transfer"
        string status "active, expired, cancelled"
        timestamps created_at_updated_at
    }

    DAILY_GUESTS {
        bigint id PK
        string full_name
        string phone
        string visit_type "daily_pass, regular"
        timestamp visit_at
        timestamps created_at_updated_at
    }

    CHECKINS {
        bigint id PK
        bigint member_id FK "nullable"
        bigint daily_guest_id FK "nullable"
        timestamp checked_in_at
        string checkin_method "admin, cashier, qr_code, self_service"
        string verification_status "verified, pending, rejected"
        timestamp verified_at
        bigint verified_by FK "nullable"
        text notes
        timestamps created_at_updated_at
    }

    TRANSACTIONS {
        bigint id PK
        string invoice UK
        string snap_token "Midtrans"
        bigint member_id FK "nullable"
        bigint daily_guest_id FK "nullable"
        bigint cashier_user_id FK "nullable"
        string type "membership_payment, daily_pass, product_sale"
        string customer_name
        integer amount "misal 80000 atau 10000"
        integer paid_amount
        integer change_amount
        string payment_method "cash, qris, midtrans"
        string payment_status "pending, verified, cancelled"
        timestamp transaction_at
        timestamps created_at_updated_at
    }

    TRANSACTION_ITEMS {
        bigint id PK
        bigint transaction_id FK
        bigint product_id FK
        string item_name
        integer quantity
        integer unit_price
        integer subtotal
        timestamps created_at_updated_at
    }

    CATEGORIES {
        bigint id PK
        string name UK
        text description
        timestamps created_at_updated_at
    }

    PRODUCTS {
        bigint id PK
        bigint category_id FK
        string name
        string brand
        string sku UK
        integer price
        integer stock
        string unit "pcs, botol, sachet"
        boolean is_active
        timestamps created_at_updated_at
    }

    PRODUCT_STOCK_LOGS {
        bigint id PK
        bigint product_id FK
        enum type "in, out, adjustment"
        integer quantity
        string description
        bigint user_id FK
        timestamps created_at_updated_at
    }

    EXPENSE_RECORDS {
        bigint id PK
        string title
        string category
        integer amount
        string payment_method
        date expense_date
        text notes
        timestamps created_at_updated_at
    }

    ANNOUNCEMENTS {
        bigint id PK
        string title
        text body
        string status "draft, published, archived"
        timestamp publish_at
        timestamps created_at_updated_at
    }

    MEMBER_FEEDBACKS {
        bigint id PK
        bigint user_id FK
        bigint member_id FK
        string name
        string subject
        text message
        timestamp read_at
        timestamps created_at_updated_at
    }

    MEMBERSHIP_RENEWAL_REQUESTS {
        bigint id PK
        bigint member_id FK
        bigint membership_plan_id FK
        integer amount
        string payment_method
        string status "pending, approved, rejected"
        bigint reviewed_by FK
        timestamps created_at_updated_at
    }

    PROFILE_PHOTO_CHANGE_REQUESTS {
        bigint id PK
        bigint member_id FK
        string requested_photo_path
        string status "pending, approved, rejected"
        bigint reviewed_by FK
        timestamps created_at_updated_at
    }
```

### 5.2 Kamus Data & Atribut Kunci (Data Dictionary)

#### 1. Tabel `users`
| Kolom | Tipe Data | Nullable | Keterangan |
|---|---|:---:|---|
| `id` | BIGINT UNSIGNED | Tidak | Primary Key Auto Increment |
| `name` | VARCHAR(255) | Tidak | Nama display pengguna |
| `login` | VARCHAR(255) | Tidak | Unique username untuk login |
| `email` | VARCHAR(255) | Tidak | Unique email address |
| `role` | ENUM | Tidak | Nilai: `'admin'`, `'master_admin'`, `'cashier'`, `'member'` |
| `password` | VARCHAR(255) | Tidak | Hash bcrypt |

#### 2. Tabel `members`
| Kolom | Tipe Data | Nullable | Keterangan |
|---|---|:---:|---|
| `id` | BIGINT UNSIGNED | Tidak | Primary Key |
| `user_id` | BIGINT UNSIGNED | Ya | FK ke `users.id` (1 to 1 relasi akun login) |
| `full_name` | VARCHAR(255) | Tidak | Nama lengkap anggota |
| `checkin_code` | VARCHAR(255) | Ya | Unique string barcode / QR (contoh: `MBR-00129`) |
| `joined_at` | DATE | Ya | Tanggal pendaftaran pertama |
| `expires_at` | DATE | Ya | Tanggal akhir masa aktif membership |
| `profile_photo_path` | VARCHAR(255) | Ya | Path file foto member di storage |
| `profile_photo_change_count`| TINYINT | Tidak | Limit perubahan foto mandiri (default: 0) |

#### 3. Tabel `membership_plans`
| Kolom | Tipe Data | Nullable | Keterangan |
|---|---|:---:|---|
| `id` | BIGINT UNSIGNED | Tidak | Primary Key |
| `name` | VARCHAR(255) | Tidak | Nama paket (standar: 'Bulanan' durasi 1 bulan) |
| `duration_months` | TINYINT UNSIGNED | Tidak | Durasi dalam hitungan bulan (1 bulan) |
| `price` | INTEGER UNSIGNED | Tidak | Harga paket (contoh: 80000 untuk Bulanan) |
| `is_active` | BOOLEAN | Tidak | Status paket dapat dipilih (default: true) |

#### 4. Tabel `transactions`
| Kolom | Tipe Data | Nullable | Keterangan |
|---|---|:---:|---|
| `id` | BIGINT UNSIGNED | Tidak | Primary Key |
| `invoice` | VARCHAR(255) | Tidak | Nomor faktur unik (contoh: `INV-20261103-001`) |
| `snap_token` | VARCHAR(255) | Ya | Snap Token dari Midtrans untuk pembayaran online |
| `member_id` | BIGINT UNSIGNED | Ya | FK ke `members.id` (jika transaksi member) |
| `daily_guest_id` | BIGINT UNSIGNED | Ya | FK ke `daily_guests.id` (jika tiket harian 10k) |
| `cashier_user_id` | BIGINT UNSIGNED | Ya | FK ke `users.id` (kasir yang memproses) |
| `type` | VARCHAR(50) | Tidak | `'membership_payment'`, `'daily_pass'`, `'product_sale'` |
| `amount` | INTEGER UNSIGNED | Tidak | Total tagihan transaksi |
| `paid_amount` | INTEGER UNSIGNED | Ya | Jumlah uang yang diserahkan pelanggan |
| `change_amount` | INTEGER UNSIGNED | Ya | Uang kembalian yang diberikan |
| `payment_method` | VARCHAR(50) | Ya | `'cash'`, `'qris'`, `'midtrans'`, dll. |
| `payment_status` | VARCHAR(50) | Tidak | `'pending'`, `'verified'`, `'cancelled'` |
| `transaction_at` | TIMESTAMP | Tidak | Waktu transaksi terjadi |

---

## 6. ALUR BISNIS INTI (CORE BUSINESS WORKFLOWS)

### 6.1 Alur Presensi Check-in Member (Self-Service & Kasir)

```mermaid
sequenceDiagram
    autonumber
    actor M as Member
    actor K as Kasir / Scanner
    participant S as Sistem (Laravel)
    participant DB as Database SQLite/MySQL

    alt Kasir Scan Barcode Member
        M->>K: Tunjukkan Kartu Member Digital (Barcode/QR)
        K->>S: Scan Barcode via /cashier/checkins
        S->>DB: Query Member by checkin_code
        DB-->>S: Return Data Member & expires_at
        alt Membership Masih Aktif (expires_at >= today)
            S->>DB: INSERT checkins (status: verified, method: cashier)
            S-->>K: Tampilkan Notifikasi Sukses + Foto + Sisa Hari Aktif
        else Membership Habis (expires_at < today)
            S-->>K: Alert: Membership Kadaluwarsa! Tawari Perpanjangan
        end
    else Self-Service Check-in Mandiri
        M->>S: Buka /member-checkin & input/scan kode
        S->>DB: Validasi kode & masa aktif
        alt Aktif
            S->>DB: INSERT checkins (status: verified, method: self_service)
            S-->>M: Tampilan Hijau: Selamat Berlatih!
        else Kedaluwarsa
            S->>DB: INSERT checkins (status: pending, method: self_service)
            S-->>M: Tampilan Peringatan: Mohon Selesaikan Iuran di Kasir
        end
    end
```

### 6.2 Alur Transaksi Kasir Tiket Kunjungan Harian (Daily Pass 10k)

```mermaid
flowchart TD
    StartGuest([Pengunjung Harian Datang]) --> OpenCashier[Kasir Buka Menu Daily Pass]
    OpenCashier --> InputName[Input Nama Pengunjung & No. Telp]
    InputName --> LoadPrice[Sistem Otomatis Mengisi Tarif: Rp 10.000]
    LoadPrice --> SelectMethod{Pilih Metode Bayar}

    SelectMethod -->|Tunai / Cash| InputCash[Input Uang Diterima Pelanggan]
    InputCash --> ValidateCash{Uang >= Rp 10.000?}
    ValidateCash -->|Kurang| ShowError[Peringatan: Uang Tidak Cukup]
    ShowError --> InputCash
    ValidateCash -->|Cukup| CalcChange[Hitung Kembalian = Uang - 10.000]
    CalcChange --> SaveTxCash[Simpan Transaksi status: verified]

    SelectMethod -->|QRIS Kasir| ScanQRIS[Pelanggan Scan QRIS Kasir]
    ScanQRIS --> ConfirmQRIS[Kasir Konfirmasi Dana Masuk]
    ConfirmQRIS --> SaveTxQRIS[Simpan Transaksi status: verified]

    SaveTxCash --> CreateGuest[Simpan daily_guests & checkins verified]
    SaveTxQRIS --> CreateGuest
    CreateGuest --> PrintReceipt[Cetak Struk Kunjungan Thermal]
    PrintReceipt --> DoneGuest([Pengunjung Masuk Gym])
```

### 6.3 Alur Perpanjangan Membership (Tanpa Pergeseran Siklus Hari)
Sistem menerapkan kalkulasi cerdas **Same Cycle Day**:
- Jika tanggal perpanjangan dilakukan **sebelum tanggal jatuh tempo**, masa aktif baru ditambahkan dari `expires_at` lama menggunakan `addMonthsNoOverflow(1)`.
- Contoh: Jika member jatuh tempo tiap tanggal **26**, lalu membayar perpanjangan pada tanggal **20**, maka masa aktif baru tetap jatuh pada tanggal **26 bulan berikutnya**, bukan maju ke tanggal 20.

```mermaid
flowchart TD
    StartRenewal([Permintaan Perpanjangan Membership]) --> CheckCurrentExpiry{Apakah expires_at >= Hari Ini?}
    CheckCurrentExpiry -->|Ya: Perpanjang Lebih Awal| UseOldExpiry[Basis Tanggal = expires_at Lama]
    CheckCurrentExpiry -->|Tidak: Sudah Expired| UseToday[Basis Tanggal = Hari Ini]
    UseOldExpiry --> CalculateNew[new_expires_at = Basis.addMonthsNoOverflow durasi]
    UseToday --> CalculateNew
    CalculateNew --> UpdateSub[Simpan membership_subscriptions]
    UpdateSub --> UpdateMember[Update members.expires_at]
    UpdateMember --> EndRenewal([Membership Aktif Sesuai Siklus])
```

---

## 7. STRUKTUR ENDPOINT & PETA ROUTING (ROUTE ARCHITECTURE)

Struktur file routing Laravel dipisahkan berdasarkan domain:

```
routes/
├── web.php                  <- Main aggregator entry point
├── auth.php                 <- Login multi-role, logout, password reset
├── member.php               <- Halaman publik, landing page, & portal member
├── member-checkin.php       <- Endpoint presensi mandiri (Self-Service QR)
├── member-profile-photos.php<- Endpoint upload foto member
├── admin/                   <- Rute khusus Administrator
│   ├── dashboard.php        <- Analitik & metrik operasional
│   ├── members.php          <- CRUD data anggota & kartu
│   ├── daily-passes.php     <- Riwayat tamu harian
│   ├── products.php         <- Inventaris, produk, & stok barang
│   ├── checkins.php         <- Riwayat & approval presensi
│   ├── announcements.php    <- Broadcast pengumuman
│   ├── profile-photo-requests.php <- Approval foto member
│   ├── feedbacks.php        <- Ulasan & kritik saran
│   └── reports.php          <- Laporan keuangan & unduh PDF
└── cashier/                 <- Rute khusus Kasir
    ├── dashboard.php        <- Ringkasan shift & kasir
    ├── checkins.php         <- Scan barcode & presensi tamu
    ├── member-payments.php  <- Pembayaran paket member (80k)
    ├── daily-payments.php   <- Penjualan tiket harian (10k)
    ├── transactions.php     <- POS produk & registrasi member
    └── receipts.php         <- Cetak struk pembayaran
```

---

## 8. PANDUAN PENGEMBANG & AI ASSISTANT (DEVELOPER & AI OPERATIONAL GUIDE)

Ketika melakukan modifikasi atau perbaikan pada sistem ini, perhatikan aturan-aturan baku berikut:

### 8.1 Aturan Bisnis Wajib (Hard Business Rules)
1. **Durasi & Harga Paket Keanggotaan**:
   - Tiket Harian (`Daily Pass`) = **Rp 10.000**
   - Membership Standar = **Rp 80.000 / bulan**
   - **Tunggal 1 Bulan**: Sistem tidak menyediakan paket serentak 3 bulan, 6 bulan, atau tahunan. Seluruh pendaftaran dan perpanjangan menggunakan durasi 1 bulan (30 hari).
   - *Jangan hardcode harga di sembarang controller jika bisa diambil dari tabel `membership_plans`.*
2. **Kalkulasi Tanggal Kedaluwarsa**:
   - Selalu gunakan `addMonthsNoOverflow()` saat menambah durasi membership agar tidak ada bug lompatan tanggal pada akhir bulan (misal: 31 Januari ke 28/29 Februari).
3. **Pencatatan Stok Produk**:
   - Setiap transaksi produk yang statusnya `verified` **wajib** memotong `products.stock` dan menambahkan baris riwayat di `product_stock_logs` bertipe `'out'`.
4. **Relasi User dan Member**:
   - Satu `User` bertipe role `'member'` berelasi dengan tepat satu data `Member` melalui `user_id`. Kredensial login (`login`, `password`) disimpan di `users`, sementara informasi kebugaran, foto, dan masa aktif disimpan di `members`.

### 8.2 Lokasi Berkas Kritis (Key File Index)
* **Koneksi Database & Environtment**: [.env](file:///c:/laragon/www/arenafitness/.env) & [config/database.php](file:///c:/laragon/www/arenafitness/config/database.php)
* **Model Relasi Eloquent**: [app/Models/](file:///c:/laragon/www/arenafitness/app/Models/)
* **Helper Sentral & Query Rutin**: [app/Helpers/RouteHelpers.php](file:///c:/laragon/www/arenafitness/app/Helpers/RouteHelpers.php)
* **Views Publik & Member**: [resources/views/member/](file:///c:/laragon/www/arenafitness/resources/views/member/)
* **Views Kasir & Struk**: [resources/views/cashier/](file:///c:/laragon/www/arenafitness/resources/views/cashier/)
* **Views Admin & Laporan**: [resources/views/admin/](file:///c:/laragon/www/arenafitness/resources/views/admin/)
* **Master Seeder**: [database/seeders/DatabaseSeeder.php](file:///c:/laragon/www/arenafitness/database/seeders/DatabaseSeeder.php)

---
*Dokumen ini dirancang sebagai acuan tunggal kebenaran (Single Source of Truth) arsitektur sistem WARGYM (Arena Fitness).*

