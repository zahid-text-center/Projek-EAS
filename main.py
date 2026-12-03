#Membuat aplikasi mengolah data nilai mahasiswa menggunakan Python
#list
data_mahasiswa = []

#Input data mahasiswa
def tambah_mahasiswa():
    print("\n=== INPUT DATA MAHASISWA ===")

    while True:
        nim = input("Masukkan NIM mahasiswa: ").strip()
        if nim and all("0" <= digit <= "9" for digit in nim):
            break
        print("NIM hanya boleh berisi angka")

    nama = input("Masukkan nama mahasiswa: ").strip()

    if nim == "" or nama == "":
        print("NIM dan nama tidak boleh kosong")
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
                continue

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
                continue

    nilai_akhir, grade, status = hitung_nilai(
        nilai[0], nilai[1], nilai[2]
    )

    mahasiswa = {
        "nim": nim,
        "nama": nama,
        "nilai_tugas": nilai[0],
        "nilai_uts": nilai[1],
        "nilai_uas": nilai[2],
        "nilai_akhir": nilai_akhir,
        "grade": grade,
        "status": status
    }

    data_mahasiswa.append(mahasiswa)

    print("\nData Mahasiswa berhasil ditambahkan")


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


def tampilkan_data_mahasiswa():
    if len(data_mahasiswa) == 0:
        print("\nBelum ada data mahasiswa.")
        return

    for mahasiswa in data_mahasiswa:
        nilai_tugas = mahasiswa["nilai_tugas"]
        nilai_uts = mahasiswa["nilai_uts"]
        nilai_uas = mahasiswa["nilai_uas"]

        print("\nNIM: ", mahasiswa["nim"])
        print("Nama: ", mahasiswa["nama"])

        nilai_akhir = mahasiswa["nilai_akhir"]
        print("\nNilai Akhir: ", nilai_akhir)

        nilai_min = min(nilai_tugas, nilai_uts, nilai_uas)
        print("Nilai Minimum: ", nilai_min)
        nilai_max = max(nilai_tugas, nilai_uts, nilai_uas)
        print("Nilai Maximum: ", nilai_max)
        nilai_mean = round((nilai_tugas + nilai_uts + nilai_uas) / 3, 2)
        print(f"Nilai Rata-rata: {nilai_mean:.2f}")

        print("Grade: ", mahasiswa["grade"])
        print("Status Kelulusan: ", mahasiswa["status"])


if __name__ == "__main__":
    while True:
        tambah_mahasiswa()
        tampilkan_data_mahasiswa()

        while True:
            pilihan = input(
                "\nIngin menghitung ulang nilai? (y/n): "
            ).strip().lower()
            if pilihan in ("y", "n"):
                break
            print("Masukkan y untuk menghitung ulang atau n untuk selesai.")

        if pilihan == "n":
            print("Program selesai.")
            break
