<div align="center">

# 🔄 Bulk Extension Renamer

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-blue?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows&logoColor=white)
![Repo Size](https://img.shields.io/github/repo-size/useripx/33-Bulk-Extension-Renamer?style=for-the-badge&color=blue)
![Version](https://img.shields.io/badge/Version-1.0-blue?style=for-the-badge)
![License](https://img.shields.io/badge/License-Free-green?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Selesai-brightgreen?style=for-the-badge)
![PyInstaller](https://img.shields.io/badge/Build-PyInstaller-orange?style=for-the-badge)
![Semester](https://img.shields.io/badge/Semester-1-blueviolet?style=for-the-badge)

**Aplikasi Desktop (GUI) sederhana untuk mengubah ekstensi banyak file secara massal (*bulk rename*) di dalam sebuah direktori.**

*Dibuat oleh Yogi Ario Pratama — NPM: 2313020004 — Proyek Semester 1*

---

</div>

## 📖 Deskripsi

**Proyek 33 (Renamer)** adalah utilitas manajemen file berbasis antarmuka grafis (Tkinter) yang memfasilitasi perubahan ekstensi pada sekumpulan file sekaligus. 

Seringkali pengguna perlu mengubah format atau sekadar ekstensi file (misal: dari `.txt` ke `.csv`, atau dari `.jpeg` ke `.jpg`) pada puluhan bahkan ratusan file di dalam sebuah folder. Melakukan ini secara manual tentu sangat tidak efisien. Aplikasi ini menyelesaikan masalah tersebut dengan menggunakan operasi modul `os.rename()` di Python yang dibalut dengan antarmuka yang sangat mudah dipahami.

## ✨ Fitur Utama

- 📁 **Pemilihan Folder Instan** — Dilengkapi tombol *Browse* yang memanggil modul `filedialog` sehingga Anda tidak perlu mengetik path direktori secara manual.
- ♻️ **Format Otomatis** — Program otomatis mendeteksi dan menambahkan karakter titik (`.`) jika pengguna lupa memasukkannya pada kolom ekstensi lama maupun ekstensi baru.
- ⚡ **Eksekusi Sekejap** — Mengubah ekstensi ribuan file hanya dalam hitungan milidetik tanpa memodifikasi isi (biner) dari file tersebut.
- 🛡️ **Validasi Input** — Muncul kotak peringatan (*messagebox warning*) apabila ada kolom isian yang masih kosong.

## 📁 Struktur Proyek

```
33 Renamer/
├── rename.py       # Source code utama (Logika OS & GUI Tkinter)
├── rename.spec     # Konfigurasi build PyInstaller
├── img.ico         # Icon jendela aplikasi
├── build/          # Direktori build sementara
└── dist/           # Direktori hasil kompilasi executables
```

## 🚀 Cara Menjalankan

### Prasyarat

- Python 3.x terinstal di komputer.
- Modul internal (`os` dan `tkinter`) sudah merupakan bawaan bahasa Python.

### Menjalankan Program (Kode Sumber)

Arahkan *Command Prompt* atau *Terminal* ke direktori `33 Renamer`, lalu jalankan:

```bash
python rename.py
```

### Panduan Penggunaan Aplikasi

1. Jendela aplikasi berjudul **"Rename File Extensions"** akan terbuka.
2. Klik tombol **Browse** untuk memilih direktori (folder) yang berisi file-file yang ingin diubah ekstensinya.
3. Pada kolom **Old Extension:**, ketikkan ekstensi asal (misalnya: `txt` atau `.txt`).
4. Pada kolom **New Extension:**, ketikkan ekstensi tujuan (misalnya: `md` atau `.md`).
5. Klik tombol **Rename**.
6. Akan muncul kotak dialog informasi jika seluruh file berhasil diubah dengan sukses.

> **⚠️ Peringatan:** Pastikan Anda yakin saat mengubah ekstensi. Mengubah ekstensi file media/video (seperti `.mp4` ke `.txt`) akan merusak file tersebut sehingga sistem operasi (OS) bingung membaca formatnya sampai Anda mengembalikannya lagi.

## 🛠️ Teknologi

| Komponen | Detail |
|----------|--------|
| Bahasa | Python 3.x |
| GUI Framework | `tkinter` & `tkinter.messagebox` (Native) |
| File & Path System | Modul `os` (`os.listdir`, `os.path.splitext`, `os.rename`) |
| Build Tool | PyInstaller |

---

## 📸 Screenshot (jika ada)

| Antarmuka Utama | Proses Seleksi | Hasil Sukses |
|-----------------|----------------|--------------|
| *(Jendela 3 baris input dengan tombol Browse)* | *(Jendela popup Windows Explorer)* | *(Popup messagebox: "Success")* |

---

## 👤 Author & Kontak

**Yogi Ario Pratama**

Jika Anda memiliki pertanyaan seputar kode ini atau ingin berdiskusi, silakan hubungi saya melalui WhatsApp:
📱 **[Chat via WhatsApp (wa.me/6281358113087)](https://wa.me/6281358113087)**

---

### 💖 Donasi

Dukungan Anda sangat berarti agar saya dapat terus semangat belajar dan mengembangkan proyek-proyek open-source lainnya. Jika berkenan memberikan donasi/apresiasi, Anda dapat menyalurkannya melalui:

💳 **Bank Seabank**

- No Rekening: **901497113744**
- Atas Nama: **Yogi Ario Pratama**

---

<div align="center">

*Proyek Mata Kuliah — Semester 1 — Teknik Informatika UNP*

</div>
