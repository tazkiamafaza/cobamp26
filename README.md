# Sistem Analisis Risiko Lingkungan Perkotaan Berdasarkan Kualitas Udara dan Timbunan Sampah di Indonesia

Program berbasis antarmuka teks (*command line*) yang dikembangkan dengan bahasa pemrograman Python untuk menganalisis kondisi kualitas udara (AQI & PM2.5), probabilitas udara bersih, serta rekomendasi tujuan perjalanan berdasarkan dataset pemantauan lingkungan di Indonesia.

---

## Daftar Isi

1. [Latar Belakang](#latar-belakang)
2. [Tujuan](#tujuan)
3. [Fitur Utama](#fitur-utama)
4. [Metodologi](#metodologi)
5. [Struktur Repositori](#struktur-repositori)
6. [Persyaratan Sistem](#persyaratan-sistem)
7. [Cara Menjalankan Program](#cara-menjalankan-program)
8. [Panduan Penggunaan](#panduan-penggunaan)
9. [Format Data](#format-data)
10. [Keterbatasan](#keterbatasan)
11. [Tim Pengembang](#tim-pengembang)


## Latar Belakang

Perkembangan aktivitas perkotaan menimbulkan berbagai permasalahan lingkungan, salah satunya penurunan kualitas udara akibat aktivitas manusia yang tercermin dari nilai *Air Quality Index* (AQI) dan konsentrasi partikel PM2.5. Informasi kondisi udara per wilayah sering kali belum tersaji secara sistematis bagi masyarakat. Oleh karena itu, diperlukan program berbasis Python dengan pendekatan Statistika Deskriptif untuk mengolah data pemantauan lingkungan secara terstruktur sebagai bahan pertimbangan sebelum melakukan perjalanan.

## Tujuan

- Mengolah dan memvalidasi data pemantauan lingkungan dari file CSV menggunakan Python.
- Menerapkan metode Statistika Deskriptif untuk menghitung nilai rata-rata (*mean*), varians, dan standar deviasi AQI serta rata-rata konsentrasi PM2.5 pada setiap lokasi.
- Mengklasifikasikan kategori kualitas udara berdasarkan nilai rata-rata AQI (*Baik*, *Sedang*, dan *Kurang Sehat*) serta memeringkatkannya dari terendah ke tertinggi.
- Menghitung probabilitas kualitas udara baik pada kota tujuan sebagai informasi pendukung pengambilan keputusan perjalanan.

## Fitur Utama

- **Sistem Autentikasi Pengguna:** Fitur registrasi akun dan login menggunakan `username` dan `password` (NIM/NIK) untuk mengakses menu konsultasi dan probabilitas.
- **Validasi Dataset Otomatis:** Pemeriksaan keberadaan file CSV, kelengkapan *header* kolom wajib, deteksi nilai negatif, serta validasi tipe data angka sebelum dianalisis.
- **Asisten Rekomendasi Perjalanan (Sesi Percakapan):** Interaksi tanya jawab mengenai rencana bepergian dan kondisi kesehatan pengguna untuk memberikan peringatan dini apabila AQI kota tujuan tergolong tinggi.
- **Statistik Deskriptif & Pemeringkatan Lokasi:** Menampilkan tabel perbandingan seluruh kota (10 lokasi) terurut dari kualitas udara terbaik hingga terburuk beserta rekomendasi kota yang perlu dihindari.
- **Analisis Probabilitas Kualitas Udara:** Menghitung persentase stasiun pemantauan dengan AQI baik (≤ 50) terhadap total stasiun di kota tertentu.

## Metodologi

Program menggunakan pendekatan **Statistika Deskriptif** dan **Probabilitas Proporsi**:
1. **Pengelompokan & Rata-rata (*Mean*):** Data valid dikelompokkan per kota untuk menghitung rata-rata AQI dan PM2.5 (\(\bar{x} = \frac{\sum x_i}{n}\)).
2. **Penyebaran Data:** Menghitung varians (\(\sigma^2 = \frac{\sum (x_i - \bar{x})^2}{n}\)) dan standar deviasi (\(\sigma = \sqrt{\sigma^2}\)) nilai AQI.
3. **Klasifikasi Kategori Udara:**
   - AQI ≤ 50 : **Baik (Sangat Segar)**
   - 50 < AQI ≤ 100 : **Sedang (Cukup Nyaman)**
   - AQI > 100 : **Kurang Sehat (Tinggi)**
4. **Probabilitas AQI Baik:** Menghitung rasio stasiun berstatus baik terhadap total stasiun di lokasi terpilih (\(\text{Probabilitas} = \frac{\text{Stasiun Baik}}{\text{Total Stasiun}} \times 100\%\)).

## Struktur Repositori

```text
sistem-analisis-risiko-lingkungan/
├── CODINGAN MINI PROJECT (2).py      # Kode sumber utama program Python
├── data_pemantauan_lingkungan.csv    # Dataset utama pemantauan lingkungan (35 data stasiun)
└── README.md                         # Dokumentasi proyek
```

## Persyaratan Sistem

- **Python 3.x** (disarankan versi 3.8 atau lebih baru)
- Library bawaan Python (`csv` dan `os`) — tidak memerlukan instalasi library eksternal tambahan.
- File dataset `data_pemantauan_lingkungan.csv` dengan pemisah (*delimiter*) titik koma (`;`).

## Cara Menjalankan Program

1. **Clone repositori ini atau unduh ZIP:**
   ```bash
   git clone https://github.com
   ```
2. **Masuk ke direktori proyek:**
   ```bash
   cd README-MINI-PROJECT
   ```
3. **Pastikan path file CSV sesuai:**
   Buka file `CODINGAN MINI PROJECT (2).py` dan sesuaikan variabel `file_csv` agar mengarah ke lokasi file `data_pemantauan_lingkungan.csv` di komputer Anda (atau letakkan dalam satu folder yang sama).
4. **Jalankan program melalui terminal:**
   ```bash
   python "CODINGAN MINI PROJECT (2).py"
   ```

## Panduan Penggunaan

1. Saat program dijalankan, layar akan menampilkan halaman sampul identitas proyek diikuti **Menu Utama** (pilihan `1` hingga `6`).
2. Pilih **`1` (Registrasi Akun)** untuk membuat akun baru, lalu pilih **`2` (Login)** untuk mengaktifkan sesi pengguna.
3. Pilih **`3` (Rekomendasi Tujuan)** untuk memulai sesi tanya jawab dengan asisten mengenai rencana perjalanan, kondisi kesehatan, dan kota tujuan.
4. Pilih **`4` (Statistik Deskriptif)** untuk melihat tabel peringkat seluruh lokasi beserta nilai *mean*, varians, standar deviasi AQI, dan rata-rata PM2.5.
5. Pilih **`5` (Analisis Probabilitas Kualitas Udara)** dan masukkan nama kota untuk melihat persentase stasiun dengan udara baik.
6. Pilih **`6` (Keluar dari Program)** untuk mengakhiri sesi.

## Format Data

Dataset `data_pemantauan_lingkungan.csv` menggunakan pemisah titik koma (`;`) dengan struktur 7 kolom wajib sebagai berikut:

| Kolom | Tipe Data | Keterangan |
| :--- | :--- | :--- |
| `id_stasiun` | String | Kode identitas unik setiap stasiun pemantauan (contoh: `ENV-003`) |
| `lokasi` | String | Nama kota atau wilayah pemantauan (contoh: `Surabaya`, `Bandung`, `Semarang`) |
| `sumber_emisi_dominan` | String | Jenis sumber emisi utama di wilayah pemantauan |
| `indeks_kualitas_udara_aqi` | Float | Nilai indeks kualitas udara (AQI) pada stasiun tersebut |
| `konsentrasi_pm25` | Float | Nilai konsentrasi partikel halus PM2.5 |
| `estimasi_sampah_harian_kg` | Float | Perkiraan volume timbunan sampah harian dalam satuan kilogram |
| `status_risiko_lingkungan` | String | Klasifikasi tingkat risiko lingkungan (`Rendah`, `Sedang`, atau `Tinggi`) |

## Keterbatasan

- Program berjalan pada antarmuka baris perintah (CLI) tanpa antarmuka grafis (GUI).
- Data akun pengguna pada fitur registrasi disimpan sementara di memori (*dictionary*) selama program berjalan dan akan terhapus saat program ditutup.
- Analisis berfokus pada dataset statis `data_pemantauan_lingkungan.csv` dan bukan merupakan prediksi cuaca atau kualitas udara *real-time*.
- Lokasi file CSV di dalam kode sumber masih menggunakan *hardcoded path* lokal sehingga perlu disesuaikan saat dijalankan di perangkat berbeda.

## Tim Pengembang

**Kelompok 7C — Laboratorium Sistem Informasi dan Keputusan (LSIK)**  
Departemen Teknik Industri, Fakultas Teknik, Universitas Andalas (2026)

- **Khairunnisak** (`2610931027`)
- **Kayyisah Hulwatul Aini** (`2610932002`)
- **Monika Dwifa** (`2610933016`)
- **Tazkia Mafaza** (`2610933028`)

**Asisten Pembimbing:** Badra Allam Zonta & Faiza Mumtaz  
**Dosen Pengampu:** Dr. Asmuliardi Muluk, S.T., M.T.
