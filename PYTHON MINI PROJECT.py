import csv
import os

file_csv = r"d:\KULIAH\PRAK PROKOM\MINI PROJECT\data_pemantauan_lingkungan.csv"

# Daftar kolom wajib di file CSV
kolom_wajib = [
    "id_stasiun",
    "lokasi",
    "sumber_emisi_dominan",
    "indeks_kualitas_udara_aqi",
    "konsentrasi_pm25",
    "estimasi_sampah_harian_kg",
    "status_risiko_lingkungan",
]


def baca_dan_validasi_csv():
    if not os.path.exists(file_csv):
        print(f"\n[ERROR] File CSV tidak ditemukan di: {file_csv}")
        return []

    data_valid = []

    with open(file_csv, mode="r", newline="", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file, delimiter=";")

        if not reader.fieldnames:
            print("\n[ERROR] Dataset tidak memiliki header!")
            return []

        for kolom in kolom_wajib:
            if kolom not in reader.fieldnames:
                print(f"\n[ERROR] Kolom wajib '{kolom}' tidak ditemukan!")
                print(f"Kolom tersedia: {reader.fieldnames}")
                return []

        for nomor_baris, row in enumerate(reader, start=2):
            try:
                id_stasiun = row["id_stasiun"].strip()
                lokasi = row["lokasi"].strip()
                sumber_emisi = row["sumber_emisi_dominan"].strip()
                status_risiko = row["status_risiko_lingkungan"].strip()

                aqi = float(row["indeks_kualitas_udara_aqi"])
                pm25 = float(row["konsentrasi_pm25"])
                sampah = float(row["estimasi_sampah_harian_kg"])

                if id_stasiun == "" or lokasi == "":
                    print(f"Baris {nomor_baris} dilewati: ID stasiun atau lokasi kosong.")
                    continue

                if aqi < 0 or pm25 < 0 or sampah < 0:
                    print(f"Baris {nomor_baris} dilewati: Nilai tidak boleh negatif.")
                    continue

                data_valid.append({
                    "id_stasiun": id_stasiun,
                    "lokasi": lokasi,
                    "sumber_emisi": sumber_emisi,
                    "aqi": aqi,
                    "pm25": pm25,
                    "sampah": sampah,
                    "status_risiko": status_risiko,
                })

            except ValueError:
                print(f"Baris {nomor_baris} dilewati: Format angka tidak valid.")
                continue

    return data_valid


def proses_semua_lokasi(data_valid):
    if len(data_valid) == 0:
        print("\nTidak ada data valid yang dapat dianalisis.")
        return []

    rekap_lokasi = {}
    for row in data_valid:
        lokasi = row["lokasi"]
        if lokasi not in rekap_lokasi:
            rekap_lokasi[lokasi] = {
                "total_aqi": 0.0,
                "total_pm25": 0.0,
                "total_sampah": 0.0,
                "jumlah_data": 0,
                "risiko_rendah": 0,
            }

        rekap_lokasi[lokasi]["total_aqi"] += row["aqi"]
        rekap_lokasi[lokasi]["total_pm25"] += row["pm25"]
        rekap_lokasi[lokasi]["total_sampah"] += row["sampah"]
        rekap_lokasi[lokasi]["jumlah_data"] += 1

        if row["status_risiko"].lower() == "rendah":
            rekap_lokasi[lokasi]["risiko_rendah"] += 1

    daftar_lokasi = []
    for lokasi, info in rekap_lokasi.items():
        n = info["jumlah_data"]
        rata_aqi = info["total_aqi"] / n
        rata_pm25 = info["total_pm25"] / n
        rata_sampah = info["total_sampah"] / n

        if rata_aqi <= 50:
            kategori = "Baik (Sangat Segar)"
        elif rata_aqi <= 100:
            kategori = "Sedang (Cukup Nyaman)"
        else:
            kategori = "Kurang Sehat (Tinggi)"

        daftar_lokasi.append({
            "lokasi": lokasi,
            "rata_aqi": rata_aqi,
            "rata_pm25": rata_pm25,
            "rata_sampah": rata_sampah,
            "risiko_rendah": info["risiko_rendah"],
            "jumlah_data": n,
            "kategori": kategori,
        })

    # Urutkan dari rata-rata AQI terkecil ke terbesar tanpa lambda
    jumlah_lokasi = len(daftar_lokasi)
    for i in range(jumlah_lokasi):
        for j in range(0, jumlah_lokasi - i - 1):
            if daftar_lokasi[j]["rata_aqi"] > daftar_lokasi[j + 1]["rata_aqi"]:
                sementara = daftar_lokasi[j]
                daftar_lokasi[j] = daftar_lokasi[j + 1]
                daftar_lokasi[j + 1] = sementara

    return daftar_lokasi


def tampilkan_hasil_analisis(tujuan_user="", sedang_sakit=False):
    print("\nASISTEN: Baik, sebentar saya proses data lingkungan...")
    data_valid = baca_dan_validasi_csv()
    hasil_lokasi = proses_semua_lokasi(data_valid)

    if len(hasil_lokasi) == 0:
        return

    # JIKA DIPANGGIL DARI MENU 3 (Ada tujuan_user): Tampilkan HANYA info kota tersebut
    if tujuan_user != "":
        ditemukan = False
        for k in hasil_lokasi:
            if tujuan_user.lower() in k["lokasi"].lower():
                ditemukan = True
                print(f"\n--- INFO LOKASI TUJUAN KAMU: {k['lokasi'].upper()} ---")
                print(f"Rata-rata Indeks Kualitas Udara (AQI) : {k['rata_aqi']:.2f} ({k['kategori']})")
                print(f"Rata-rata Konsentrasi PM2.5           : {k['rata_pm25']:.2f}")
                print(f"Titik Stasiun Risiko Rendah           : {k['risiko_rendah']} dari {k['jumlah_data']} stasiun")
                if sedang_sakit and k["rata_aqi"] > 100:
                    print("Peringatan Kesehatan: Kamu sedang sakit dan lokasi ini memiliki AQI tinggi, harap berhati-hati!")
                break
        if not ditemukan:
            print(f"\nASISTEN: Maaf, lokasi '{tujuan_user}' tidak tercatat di file CSV.")

    # JIKA DIPANGGIL DARI MENU 4 OPSI 1 (tujuan_user kosong): Tampilkan TABEL SEMUA LOKASI
    else:
        print(f"\nTABEL RATA-RATA INDEKS KUALITAS UDARA (AQI) SELURUH LOKASI ({len(hasil_lokasi)} LOKASI):")
        print("=" * 78)
        print(f"{'No':<4} {'Lokasi / Kota':<18} {'Rata-rata AQI':<15} {'Rata PM2.5':<12} {'Status Udara'}")
        print("=" * 78)

        for i in range(len(hasil_lokasi)):
            k = hasil_lokasi[i]
            print(
                f"{i + 1:<4} {k['lokasi']:<18} {k['rata_aqi']:<15.2f} "
                f"{k['rata_pm25']:<12.2f} {k['kategori']}"
            )

        print("=" * 78)
        lokasi_tertinggi = hasil_lokasi[-1]
        print(
            f"Catatan: Sebaiknya hindari lokasi {lokasi_tertinggi['lokasi']} karena rata-rata AQI-nya "
            f"paling tinggi yaitu {lokasi_tertinggi['rata_aqi']:.2f} ({lokasi_tertinggi['kategori']})."
        )

    print("-" * 78)
    print("ASISTEN: Selesai! Silakan pilih menu '5' jika ingin keluar dari program.")


def sesi_percakapan():
    print("\n" + "-" * 65)
    print("ASISTEN: Halo! Apakah kamu mau bepergian?")
    jawab_pergi = input("ANDA   : ").strip().lower()

    # JIKA JAWAB TIDAK: Langsung kembali ke menu utama
    if "tidak" in jawab_pergi or "enggak" in jawab_pergi or "nggak" in jawab_pergi:
        print("\nASISTEN: Baiklah kalau begitu, kembali ke pilihan menu...")
        return

    # JIKA JAWAB IYA: Lanjut tanya sakit & lokasi tujuan
    elif "iya" in jawab_pergi or "ya" in jawab_pergi or "mau" in jawab_pergi:
        print("\nASISTEN: Apakah kamu sedang sakit?")
        jawab_sakit = input("ANDA   : ").strip().lower()
        status_sakit = True if ("iya" in jawab_sakit or "ya" in jawab_sakit) else False

        if status_sakit:
            print("ASISTEN: Semoga lekas sembuh ya! Mari kita cek kondisi udara agar perjalananmu tetap aman.")
        else:
            print("ASISTEN: Syukurlah kalau sehat! Mari kita cek kondisi udara untuk perjalananmu.")

        print("\nASISTEN: Mau ke lokasi yang mana? (contoh: Jakarta, Bandung, Makassar, dll.)")
        lokasi_tujuan = input("ANDA   : ").strip()

        tampilkan_hasil_analisis(tujuan_user=lokasi_tujuan, sedang_sakit=status_sakit)

    else:
        print("\nASISTEN: Maaf, silakan jawab dengan 'iya' atau 'tidak' ya.")


def main():
    users = {}
    user_aktif = None

    while True:
        print("\n" + "=" * 52)
        print("   SISTEM ANALISIS LINGKUNGAN & REKOMENDASI LIBURAN")
        if user_aktif:
            print(f"   Status Login : Aktif ({user_aktif})")
        else:
            print("   Status Login : Belum Login")
        print("=" * 52)
        print("1. Registrasi Akun")
        print("2. Login")
        print("3. Rekomendasi Tujuan")
        print("4. Opsi Lainnya")
        print("5. Keluar dari Program")
        print("=" * 52)

        pilihan = input("Pilih menu (1/2/3/4/5): ").strip()

        if pilihan == "1":
            print("\n--- FORM REGISTRASI ---")
            username = input("Masukkan username baru: ").strip()
            if username == "":
                print("Username tidak boleh kosong!")
            elif username in users:
                print("Username sudah terdaftar!")
            else:
                password = input("Masukkan password baru: ").strip()
                users[username] = password
                print(f"Registrasi berhasil! Akun '{username}' telah dibuat.")

        elif pilihan == "2":
            print("\n--- FORM LOGIN ---")
            username = input("Username: ").strip()
            password = input("Password: ").strip()

            if username in users and users[username] == password:
                user_aktif = username
                print(f"\nLogin berhasil! Selamat datang, {username}.")
                print("Silakan pilih menu '3' untuk rekomendasi tujuan.")
            else:
                print("Login gagal! Username atau password salah.")

        elif pilihan == "3":
            if user_aktif is None:
                print("\n[PERINGATAN] Kamu harus Login terlebih dahulu di Menu 2 sebelum mengakses Tanya Jawab!")
            else:
                sesi_percakapan()

        elif pilihan == "4":
            print("\n--- OPSI LAINNYA ---")
            print("1. Lihat semua lokasi dan rata-rata AQI")
            print("2. Cek rata-rata timbunan sampah di lokasi tertentu")

            opsi = input("Pilih opsi (1/2): ").strip()

            if opsi == "1":
                tampilkan_hasil_analisis()

            elif opsi == "2":
                lokasi_tujuan = input("Masukkan nama lokasi untuk cek timbunan sampah: ").strip()
                data_valid = baca_dan_validasi_csv()

                if len(data_valid) == 0:
                    print("\nTidak ada data valid yang dapat dianalisis.")
                    continue

                total_sampah = 0.0
                jumlah_stasiun = 0
                nama_lokasi_resmi = ""

                for row in data_valid:
                    if lokasi_tujuan.lower() in row["lokasi"].lower():
                        total_sampah += row["sampah"]
                        jumlah_stasiun += 1
                        nama_lokasi_resmi = row["lokasi"]

                if jumlah_stasiun > 0:
                    rata_sampah = total_sampah / jumlah_stasiun
                    print(f"\n--- INFO TIMBUNAN SAMPAH: {nama_lokasi_resmi.upper()} ---")
                    print(f"Jumlah Stasiun Pemantauan : {jumlah_stasiun} stasiun")
                    print(f"Rata-rata Sampah Harian   : {rata_sampah:.2f} kg/hari")
                else:
                    print(f"\nMaaf, lokasi '{lokasi_tujuan}' tidak ditemukan di data CSV.")

            else:
                print("Opsi tidak valid! Silakan pilih 1 atau 2.")

        elif pilihan == "5":
            print("\nTerima kasih telah menggunakan program ini. Sampai jumpa!")
            break

        else:
            print("\nPilihan tidak valid! Silakan masukkan 1, 2, 3, 4, atau 5.")


if __name__ == "__main__":
    main()