# CLI To-Do App

Aplikasi manajemen daftar tugas (*to-do list*) sederhana berbasis command-line (CLI) menggunakan Python dan penyimpanan lokal JSON.

## Fitur

- **Tambah Tugas**: Menambahkan tugas baru dengan ID otomatis, status selesai (`done`), prioritas (`rendah` / `sedang` / `tinggi`), tenggat waktu (`due_date`), dan tanggal dibuat (`created_at`).
- **Lihat Daftar Tugas**: Menampilkan seluruh daftar tugas beserta ID, status selesai (`[x]` / `[ ]`), prioritas, tenggat waktu, dan judul tugas.
- **Tandai Tugas Selesai**: Mengubah status tugas menjadi selesai berdasarkan ID.
- **Hapus Tugas**: Menghapus tugas berdasarkan ID dengan konfirmasi pengguna.
- **Edit Tugas**: Mengedit tugas berdasarkan ID yang dipilih pengguna.
- **Penyimpanan Lokal**: Data tugas disimpan secara otomatis ke file `tasks.json`.

## Struktur Proyek

```text
cli-todo-app/
├── todo.py        # Kode utama aplikasi CLI
├── tasks.json     # File penyimpanan data tugas (dibuat otomatis)
├── .gitignore     # Daftar file yang diabaikan Git
└── README.md      # Dokumentasi proyek
```

## Cara Menjalankan

1. Pastikan Python 3 sudah terinstal di perangkat Anda.
2. (Opsional) Aktifkan virtual environment jika menggunakan `venv`:
   ```bash
   # Windows (PowerShell)
   .\venv\Scripts\Activate.ps1
   ```
3. Jalankan aplikasi:
   ```bash
   python todo.py
   ```
4. Pilih menu yang tersedia (`1`–`5`) sesuai kebutuhan.
