#Membuat aplikasi mengolah data nilai mahasiswa menggunakan Python
#list
data_mahasiswa = []

#Input data mahasiswa
def tambah_mahasiswa():
    print("\n=== INPUT DATA MAHASISWA ===")

    nim = input("Masukkan NIM mahasiswa: ").strip
    nama = input("Masukkan nama mahasiswa: ").strip()

    if nim == "" or nama == "":
        print("NIM dan nama tidak boleh kosong!")
        return

    nilai=[]
    jenis_nilai = ["Tugas", "UTS", "UAS"]
    
    for jenis in jenis_nilai:
        while True:
            try:
                angka = float(input(f"Masukkan nilai {jenis}: "))
                if angka < 0 or angka > 100:
                    print("Nilai harus berada di antara 0-100!")
                    continue
                nilai.append(angka)
                break
            except ValueError:
                print("Input harus berupa angka!")
                continue

#Menghitung nilai akhir, grade, dan status kelulusan
def hitung_nilai(nilai_tugas, nilai_uts, nilai_uas):
    nilai_akhir = (nilai_tugas * 0.3) + (nilai_uts * 0.35) + (nilai_uas * 0.35)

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

#Menhitung nilai mahasiswa
nilai_akhir, grade, status = hitung_nilai(nilai[0], nilai[1], nilai[2])

#Menyimpan data kedalam list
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

print("\nData Mahasiswa berhasil ditambahkan!")

def tampilkan_data_mahasiswa():
    if len
#Proses perhitungan nilai akhir
nilai_akhir = (nilai_tugas * 0.3) + (nilai_uts * 0.35) + (nilai_uas * 0.35)
print("\nNilai Akhir: ", nilai_akhir)

#Proses menghitung nilai min, max, dan mean dari nilai tugas, UTS, dan UAS
nilai_min = min(nilai_tugas, nilai_uts, nilai_uas)
print("Nilai Minimum: ", nilai_min)
nilai_max = max(nilai_tugas, nilai_uts, nilai_uas)
print("Nilai Maximum: ", nilai_max)
nilai_mean = (nilai_tugas + nilai_uts + nilai_uas) / 3
print("Nilai Rata-rata: ", nilai_mean)

#Menentukan grade berdasarkan nilai akhir
if nilai_akhir >= 85:
    grade = "A"
elif nilai_akhir >= 70:
    grade = "B"
elif nilai_akhir >= 55:
    grade = "C"
else:
    grade = "D"

print("Grade: ", grade)

#Menentukan status kelulusan berdasarkan grade
if grade == "A" or grade == "B" or grade == "C":
    status = "Lulus"
else:
    status = "Tidak Lulus"

print("Status Kelulusan: ", status)

