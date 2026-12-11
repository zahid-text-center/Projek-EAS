#Membuat aplikasi mengolah data nilai mahasiswa menggunakan Python
#list
data_mahasiswa = []

#Input data mahasiswa
def tambah_mahasiswa():
    print("\n=== INPUT DATA MAHASISWA ===")

    while True:
        while True:
            nim = input("Masukkan NIM mahasiswa: ").strip()
            if (
                not nim
                or not all("0" <= digit <= "9" for digit in nim)
                or len(nim) > 11
            ):
                print("NIM hanya boleh berisi angka, maksimal 11 digit.")
            elif any(mahasiswa["nim"] == nim for mahasiswa in data_mahasiswa):
                print("Mahasiswa dengan NIM tersebut sudah terdaftar")
            else:
                break

        while True:
            nama = input("Masukkan nama mahasiswa: ").strip()
            if nama:
                break
            print("Nama mahasiswa tidak boleh kosong")

        mahasiswa = {"nim": nim, "nama": nama}
        data_mahasiswa.append(mahasiswa)

        print("\nData mahasiswa berhasil ditambahkan:")
        print(f"NIM: {mahasiswa['nim']}")
        print(f"Nama Mahasiswa: {mahasiswa['nama']}")

        while True:
            pilihan = input(
                "\nIngin menambah data mahasiswa lagi? (y/n): "
            ).strip().lower()
            if pilihan in ("y", "n"):
                break
            print("Masukkan y untuk menambah data atau n untuk kembali ke menu.")

        if pilihan == "n":
            break


def tambah_nilai_mahasiswa():
    if not data_mahasiswa:
        print("\nBelum ada mahasiswa terdaftar. Tambahkan mahasiswa terlebih dahulu.")
        return

    print("\n=== TAMBAH NILAI MAHASISWA ===")
    print("Daftar mahasiswa:")
    for mahasiswa in data_mahasiswa:
        print(f"NIM: {mahasiswa['nim']} | Nama: {mahasiswa['nama']}")

    while True:
        nim = input("\nMasukkan NIM mahasiswa: ").strip()
        mahasiswa = next(
            (item for item in data_mahasiswa if item["nim"] == nim),
            None
        )
        if mahasiswa is not None:
            break
        print("NIM tidak ditemukan. Pilih NIM yang sudah terdaftar.")

    if "nilai_akhir" in mahasiswa:
        print("Nilai mahasiswa tersebut sudah pernah ditambahkan.")
        return

    while True:
        try:
            jumlah_tugas = int(input("Masukkan jumlah tugas (1-10): "))
            if 1 <= jumlah_tugas <= 10:
                break
            print("Jumlah tugas harus berada di antara 1-10")
        except ValueError:
            print("Jumlah tugas harus berupa bilangan bulat")

    nilai_tugas = []
    for nomor in range(1, jumlah_tugas + 1):
        while True:
            try:
                angka = float(input(f"Masukkan nilai tugas {nomor}: "))
                if not 0 <= angka <= 100:
                    print("Nilai harus berada di antara 0-100")
                    continue
                nilai_tugas.append(angka)
                break
            except ValueError:
                print("Input harus berupa angka")

    rata_rata_tugas = round(sum(nilai_tugas) / jumlah_tugas, 2)
    print(f"Rata-rata nilai tugas: {rata_rata_tugas:.2f}")

    nilai = [rata_rata_tugas]
    for jenis in ["UTS", "UAS"]:
        while True:
            try:
                angka = float(input(f"Masukkan nilai {jenis}: "))
                if not 0 <= angka <= 100:
                    print("Nilai harus berada di antara 0-100")
                    continue
                nilai.append(angka)
                break
            except ValueError:
                print("Input harus berupa angka")

    nilai_akhir, grade, status = hitung_nilai(
        nilai[0], nilai[1], nilai[2]
    )
    mahasiswa.update({
        "nilai_tugas": nilai[0],
        "daftar_nilai_tugas": nilai_tugas.copy(),
        "nilai_uts": nilai[1],
        "nilai_uas": nilai[2],
        "nilai_akhir": nilai_akhir,
        "grade": grade,
        "status": status
    })

    print(f"\nNilai mahasiswa {mahasiswa['nama']} berhasil ditambahkan.")
    tampilkan_rekap_mahasiswa(mahasiswa)


#Menghitung nilai akhir, grade, dan status kelulusan
def hitung_nilai(nilai_tugas, nilai_uts, nilai_uas):
    nilai_akhir = (
        (nilai_tugas * 0.3)
        + (nilai_uts * 0.35)
        + (nilai_uas * 0.35)
    )

    if nilai_akhir >= 85:
        grade = "A"
    elif nilai_akhir >= 70:
        grade = "B"
    elif nilai_akhir >= 55:
        grade = "C"
    else:
        grade = "D"

    if grade == "A" or grade == "B" or grade == "C":
        status = "Lulus"
    else:
        status = "Tidak Lulus"

    return nilai_akhir, grade, status


data_mahasiswa.extend([
    {
        "nim": "26083010011",
        "nama": "Ahmad Zahid Al Abror",
        "nilai_tugas": 91.0,
        "daftar_nilai_tugas": [90.0, 92.0],
        "nilai_uts": 92.0,
        "nilai_uas": 94.0,
        "nilai_akhir": 92.4,
        "grade": "A",
        "status": "Lulus"
    },
    {
        "nim": "26083010054",
        "nama": "Dhirgami Bagas Izzah Azzam Alaudin",
        "nilai_tugas": 91.0,
        "daftar_nilai_tugas": [89.0, 93.0],
        "nilai_uts": 90.0,
        "nilai_uas": 94.0,
        "nilai_akhir": 91.7,
        "grade": "A",
        "status": "Lulus"
    }
])


def tampilkan_data_mahasiswa():
    """Menampilkan seluruh mahasiswa yang sudah terdaftar."""
    if not data_mahasiswa:
        print("\nBelum ada mahasiswa yang terdaftar.")
        return

    lebar_nama = max(30, max(len(mahasiswa["nama"]) for mahasiswa in data_mahasiswa))
    lebar_kolom = (5, 18, lebar_nama, len("Status Nilai"))
    pemisah = " | "
    lebar_tabel = sum(lebar_kolom) + len(pemisah) * (len(lebar_kolom) - 1)

    print("\n=== DAFTAR MAHASISWA TERDAFTAR ===")
    print("-" * lebar_tabel)
    judul_kolom = ("No.", "NIM/NPM", "Nama Mahasiswa", "Status Nilai")
    print(pemisah.join(
        f"{judul:<{lebar}}" for judul, lebar in zip(judul_kolom, lebar_kolom)
    ))
    print("-" * lebar_tabel)

    mahasiswa_urut = sorted(data_mahasiswa, key=lambda mahasiswa: int(mahasiswa["nim"]))
    for nomor, mahasiswa in enumerate(mahasiswa_urut, start=1):
        status_nilai = "Sudah ada" if "nilai_akhir" in mahasiswa else "Belum ada"
        nilai_kolom = (str(nomor), mahasiswa["nim"], mahasiswa["nama"], status_nilai)
        print(pemisah.join(
            f"{nilai:<{lebar}}" for nilai, lebar in zip(nilai_kolom, lebar_kolom)
        ))

    print("-" * lebar_tabel)
    print(f"Jumlah mahasiswa terdaftar: {len(data_mahasiswa)}")



def rekap_nilai_mahasiswa():
    if not data_mahasiswa:
        print("\nBelum ada mahasiswa terdaftar.")
        return

    lebar_nama = max(22, max(len(mahasiswa["nama"]) for mahasiswa in data_mahasiswa))
    lebar_status = max(
        len("Status"),
        max(len(mahasiswa.get("status", "-")) for mahasiswa in data_mahasiswa)
    )
    lebar_kolom = (4, 15, lebar_nama, 10, 8, 8, 14, 8, lebar_status)
    pemisah = " | "
    lebar_tabel = sum(lebar_kolom) + len(pemisah) * (len(lebar_kolom) - 1)

    print("\n========== REKAPITULASI NILAI MAHASISWA ==========")
    print("-" * lebar_tabel)

    judul_kolom = (
        "No", "NPM", "Nama", "Tugas", "UTS",
        "UAS", "Nilai Akhir", "Grade", "Status"
    )
    print(pemisah.join(
        f"{judul:<{lebar}}" for judul, lebar in zip(judul_kolom, lebar_kolom)
    ))

    print("-" * lebar_tabel)

    mahasiswa_urut = sorted(data_mahasiswa, key=lambda mahasiswa: int(mahasiswa["nim"]))
    for nomor, mahasiswa in enumerate(mahasiswa_urut, start=1):

        if "nilai_akhir" in mahasiswa:
            tugas = f"{mahasiswa['nilai_tugas']:.2f}"
            uts = f"{mahasiswa['nilai_uts']:.2f}"
            uas = f"{mahasiswa['nilai_uas']:.2f}"
            akhir = f"{mahasiswa['nilai_akhir']:.2f}"
            grade = mahasiswa["grade"]
            status = mahasiswa["status"]
        else:
            tugas = uts = uas = akhir = grade = status = "-"

        nilai_kolom = (
            str(nomor), mahasiswa["nim"], mahasiswa["nama"],
            tugas, uts, uas, akhir, grade, status
        )
        print(pemisah.join(
            f"{nilai:<{lebar}}" for nilai, lebar in zip(nilai_kolom, lebar_kolom)
        ))

    print("-" * lebar_tabel)
    print(f"Jumlah mahasiswa: {len(data_mahasiswa)}")



def tampilkan_rekap_mahasiswa(mahasiswa):
    print("\nNIM: ", mahasiswa["nim"])
    print("Nama Mahasiswa: ", mahasiswa["nama"])

    if "nilai_akhir" not in mahasiswa:
        print("Nilai belum ditambahkan.")
        return

    nilai_tugas = mahasiswa["nilai_tugas"]
    nilai_uts = mahasiswa["nilai_uts"]
    nilai_uas = mahasiswa["nilai_uas"]

    print(f"Rata-rata Nilai Tugas: {nilai_tugas:.2f}")
    if "daftar_nilai_tugas" in mahasiswa:
        for nomor, nilai in enumerate(mahasiswa["daftar_nilai_tugas"], start=1):
            print(f"Nilai Tugas {nomor}: {nilai:.2f}")
    print(f"Nilai UTS: {nilai_uts:.2f}")
    print(f"Nilai UAS: {nilai_uas:.2f}")
    print(f"\nNilai Akhir: {mahasiswa['nilai_akhir']:.2f}")

    nilai_min = min(nilai_tugas, nilai_uts, nilai_uas)
    print("Nilai Minimum: ", nilai_min)
    nilai_max = max(nilai_tugas, nilai_uts, nilai_uas)
    print("Nilai Maximum: ", nilai_max)
    nilai_mean = round((nilai_tugas + nilai_uts + nilai_uas) / 3, 2)
    print(f"Nilai Rata-rata: {nilai_mean:.2f}")

    print("Grade: ", mahasiswa["grade"])
    print("Status Kelulusan: ", mahasiswa["status"])


def edit_data_mahasiswa():
    if not data_mahasiswa:
        print("\nBelum ada data mahasiswa untuk diedit.")
        return

    print("\n=== EDIT DATA MAHASISWA ===")
    print("Daftar mahasiswa:")
    for mahasiswa in data_mahasiswa:
        print(f"NIM: {mahasiswa['nim']} | Nama: {mahasiswa['nama']}")

    while True:
        nim = input("\nMasukkan NIM mahasiswa yang ingin diedit: ").strip()
        mahasiswa = next(
            (item for item in data_mahasiswa if item["nim"] == nim),
            None
        )
        if mahasiswa is not None:
            break
        print("NIM tidak ditemukan. Pilih NIM yang sudah terdaftar.")

    tampilkan_rekap_mahasiswa(mahasiswa)
    print("\nPilih data yang ingin diedit:")
    print("1. Nama")
    print("2. NIM")
    print("3. Nilai")
    print("4. Batal")
    pilihan = input("Pilihan (1-4): ").strip()

    if pilihan == "1":
        while True:
            nama_baru = input("Masukkan nama baru: ").strip()
            if nama_baru:
                break
            print("Nama mahasiswa tidak boleh kosong.")

        if konfirmasi_perubahan(
            f"ubah nama {mahasiswa['nama']} menjadi {nama_baru}"
        ):
            mahasiswa["nama"] = nama_baru
            print("Data mahasiswa berhasil diperbarui.")
            tampilkan_rekap_mahasiswa(mahasiswa)
        else:
            print("Perubahan dibatalkan.")
    elif pilihan == "2":
        while True:
            nim_baru = input("Masukkan NIM baru: ").strip()
            if (
                not nim_baru
                or not all("0" <= digit <= "9" for digit in nim_baru)
                or len(nim_baru) > 11
            ):
                print("NIM hanya boleh berisi angka, maksimal 11 digit.")
            elif any(
                item is not mahasiswa and item["nim"] == nim_baru
                for item in data_mahasiswa
            ):
                print("NIM tersebut sudah digunakan mahasiswa lain.")
            else:
                break

        if konfirmasi_perubahan(
            f"ubah NIM {mahasiswa['nim']} menjadi {nim_baru}"
        ):
            mahasiswa["nim"] = nim_baru
            print("Data mahasiswa berhasil diperbarui.")
            tampilkan_rekap_mahasiswa(mahasiswa)
        else:
            print("Perubahan dibatalkan.")
    elif pilihan == "3":
        if "nilai_akhir" not in mahasiswa:
            print("Nilai mahasiswa belum ditambahkan.")
            return

        print("\nPilih nilai yang ingin diedit:")
        print("1. Nilai Tugas")
        print("2. Nilai UTS")
        print("3. Nilai UAS")
        print("4. Batal")
        pilihan_nilai = input("Pilihan (1-4): ").strip()
        if pilihan_nilai == "1":
            daftar_nilai_lama = mahasiswa.get("daftar_nilai_tugas")
            if not daftar_nilai_lama:
                print("Rincian nilai tugas tidak tersedia untuk diedit.")
                return

            print("\nNilai tugas saat ini:")
            for nomor, nilai_lama in enumerate(daftar_nilai_lama, start=1):
                print(f"Nilai Tugas {nomor}: {nilai_lama:.2f}")

            daftar_nilai_baru = []
            for nomor in range(1, len(daftar_nilai_lama) + 1):
                while True:
                    try:
                        nilai = float(
                            input(f"Masukkan nilai tugas {nomor} yang baru (0-100): ")
                        )
                        if 0 <= nilai <= 100:
                            daftar_nilai_baru.append(nilai)
                            break
                        print("Nilai harus berada di antara 0-100.")
                    except ValueError:
                        print("Input harus berupa angka.")

            rata_rata_baru = round(
                sum(daftar_nilai_baru) / len(daftar_nilai_baru), 2
            )
            konfirmasi = (
                f"ubah daftar nilai tugas {daftar_nilai_lama} menjadi "
                f"{daftar_nilai_baru} (rata-rata menjadi {rata_rata_baru:.2f})"
            )
        elif pilihan_nilai in ("2", "3"):
            kolom, label = {
                "2": ("nilai_uts", "Nilai UTS"),
                "3": ("nilai_uas", "Nilai UAS")
            }[pilihan_nilai]
            nilai_lama = mahasiswa[kolom]
            print(f"\n{label} saat ini: {nilai_lama:.2f}")

            while True:
                try:
                    nilai_baru = float(
                        input(f"Masukkan {label} baru (0-100): ")
                    )
                    if 0 <= nilai_baru <= 100:
                        break
                    print("Nilai harus berada di antara 0-100.")
                except ValueError:
                    print("Input harus berupa angka.")
            konfirmasi = f"ubah {label} dari {nilai_lama} menjadi {nilai_baru}"
        elif pilihan_nilai == "4":
            return
        else:
            print("Pilihan nilai tidak valid.")
            return

        if konfirmasi_perubahan(konfirmasi):
            if pilihan_nilai == "1":
                mahasiswa["daftar_nilai_tugas"] = daftar_nilai_baru
                mahasiswa["nilai_tugas"] = rata_rata_baru
            else:
                mahasiswa[kolom] = nilai_baru
            (
                mahasiswa["nilai_akhir"],
                mahasiswa["grade"],
                mahasiswa["status"]
            ) = hitung_nilai(
                mahasiswa["nilai_tugas"],
                mahasiswa["nilai_uts"],
                mahasiswa["nilai_uas"]
            )
            print("Nilai mahasiswa berhasil diperbarui.")
            tampilkan_rekap_mahasiswa(mahasiswa)
        else:
            print("Perubahan dibatalkan.")
    elif pilihan != "4":
        print("Pilihan tidak valid.")


def konfirmasi_perubahan(deskripsi):
    while True:
        pilihan = input(f"\nKonfirmasi {deskripsi}? (y/n): ").strip().lower()
        if pilihan in ("y", "n"):
            return pilihan == "y"
        print("Masukkan y untuk menyimpan atau n untuk membatalkan.")


if __name__ == "__main__":
    while True:
        print("\n=== MENU UTAMA ===")
        print("1. Daftar Nama Mahasiswa")
        print("2. Tambah Mahasiswa")
        print("3. Tambah Nilai Mahasiswa")
        print("4. Edit Data Mahasiswa")
        print("5. Rekapitulasi Nilai Mahasiswa")
        print("6. Keluar")

        pilihan = input("Pilih menu (1-6): ").strip()
        if pilihan == "1":
            tampilkan_data_mahasiswa()
        elif pilihan == "2":
            tambah_mahasiswa()
        elif pilihan == "3":
            tambah_nilai_mahasiswa()
        elif pilihan == "4":
            edit_data_mahasiswa()
        elif pilihan == "5":
            rekap_nilai_mahasiswa()
        elif pilihan == "6":
            print("Program selesai.")
            break
        else:
            print("Pilihan tidak valid. Masukkan angka 1-6.")
