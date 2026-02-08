# Sistem Laporan Infrastruktur Desa

Sistem berbasis web untuk melaporkan kerusakan infrastruktur desa. Dibangun dengan Django Framework.

## 🎯 Fitur Utama

- **Multi-Role System**: 3 jenis pengguna dengan hak akses berbeda
- **Pelaporan Infrastruktur**: Upload foto dan lokasi kerusakan
- **Verifikasi Laporan**: Proses verifikasi oleh dinas terkait
- **Tracking Status**: Pantau status laporan dari awal hingga selesai
- **Notifikasi**: Sistem notifikasi untuk update status

## 👥 Jenis Pengguna

| Role | Deskripsi | Fitur |
|------|-----------|-------|
| **Masyarakat** | Warga yang melaporkan kerusakan | Buat laporan, upload foto, tracking status |
| **Petugas Lapangan** | Petugas yang menangani laporan | Lihat laporan, update status, proses perbaikan |
| **Dinas Terkait (Admin)** | Admin yang memverifikasi | Verifikasi laporan, kelola semua data |

## 🛠️ Teknologi

- **Backend**: Django 4.x / Python 3.x
- **Database**: SQLite
- **Frontend**: Bootstrap 5, Font Awesome
- **Authentication**: Django Auth System

## 📋 Persyaratan

- Python 3.8+
- pip (Python package manager)

## 🚀 Cara Instalasi

### 1. Clone Repository

```bash
git clone https://github.com/Rissal-10/Web-Infrastruktur-Desa.git
cd Web-Infrastruktur-Desa
```

### 2. Buat Virtual Environment (Opsional tapi Disarankan)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install django pillow
```

### 4. Migrasi Database

```bash
python manage.py migrate
```

### 5. Jalankan Server

```bash
python manage.py runserver
```

### 6. Akses Website

Buka browser dan akses: **http://127.0.0.1:8000/**

## 📖 Cara Penggunaan

### Registrasi Akun

1. Buka http://127.0.0.1:8000/register/
2. Pilih role:
   - **Masyarakat**: Untuk warga yang ingin melaporkan
   - **Petugas Lapangan**: Untuk petugas yang menangani laporan
   - **Admin (Dinas)**: Untuk admin yang memverifikasi
3. Isi data yang diperlukan
4. Klik **Daftar**

### Login

1. Buka http://127.0.0.1:8000/login/
2. Masukkan username dan password
3. Sistem akan otomatis mengarahkan ke dashboard sesuai role

### Membuat Laporan (Masyarakat)

1. Login sebagai **Masyarakat**
2. Klik **Buat Laporan**
3. Isi form:
   - Judul Laporan
   - Deskripsi kerusakan
   - Lokasi
   - Upload foto (opsional)
4. Klik **Kirim Laporan**

### Verifikasi Laporan (Admin/Dinas)

1. Login sebagai **Admin (Dinas)**
2. Buka menu **Verifikasi**
3. Pilih laporan yang ingin diverifikasi
4. Klik **Terima** atau **Tolak**

### Menangani Laporan (Petugas)

1. Login sebagai **Petugas Lapangan**
2. Lihat daftar laporan yang sudah diverifikasi
3. Update status laporan sesuai progress

## 📁 Struktur Folder

```
sistem_laporan/
├── manage.py
├── db.sqlite3
├── README.md
├── laporan/                    # App utama
│   ├── models.py              # Model database
│   ├── views.py               # Logic view
│   ├── auth_views.py          # Login/Register
│   ├── forms.py               # Form handling
│   ├── urls.py                # URL routing
│   ├── decorators.py          # Custom decorators
│   ├── context_processors.py  # Context processors
│   └── templates/             # HTML templates
│       ├── base.html
│       ├── login.html
│       ├── register.html
│       ├── dashboard.html
│       ├── admin_dashboard.html
│       ├── petugas_dashboard.html
│       ├── buat_laporan.html
│       ├── daftar_laporan.html
│       ├── detail_laporan.html
│       └── verifikasi_laporan.html
├── media/                      # Upload files
│   └── laporan_foto/
└── sistem_laporan/            # Project settings
    ├── settings.py
    ├── urls.py
    └── wsgi.py
```

## 📊 Status Laporan

| Status | Keterangan |
|--------|------------|
| `MENUNGGU_VERIFIKASI` | Laporan baru, menunggu verifikasi admin |
| `DIVERIFIKASI` | Laporan sudah diverifikasi, siap ditangani |
| `DITOLAK` | Laporan ditolak oleh admin |
| `DALAM_PROSES` | Sedang dalam proses perbaikan |
| `SELESAI` | Perbaikan selesai |

## 🔧 Konfigurasi Tambahan

### Membuat Superuser (Admin Django)

```bash
python manage.py createsuperuser
```

### Akses Admin Panel Django

Buka: http://127.0.0.1:8000/admin/

## 📝 Catatan

- Pastikan folder `static` dan `media` memiliki permission yang benar
- Untuk production, gunakan web server seperti Nginx/Apache
- Ganti `SECRET_KEY` di settings.py untuk keamanan

## 👨‍💻 Kontributor

- Rissal

## 📄 Lisensi

Project ini dibuat untuk keperluan tugas kuliah.

---

**Sistem Laporan Infrastruktur Desa** © 2024
