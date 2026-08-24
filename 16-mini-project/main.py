"""
===========================================
            MINI PROJECT
    STUDENT MANAGEMENT & ANALISIS
===========================================
"""
from analisis import analisis_nilai
from database import simpan_data
from grafik import tampilkan_grafik
from mahasiswa import Mahasiswa

database = []

while True:

    print("\n====STUDENT MANAGEMENT SYSTEM====")

    print("1. Tambah Mahasiswa")
    print("2. Lihat Mahasiswa")
    print("3. Cari Mahasiswa")
    print("4. Analisis Nilai")
    print("5. Tampilkan Grafik")
    print("6. Simpan Data")
    print("7. Keluar")

    pilihan = input("Pilih menu:")

    if pilihan == "1":

        try:

            nama = input("Nama :")
            umur = int(input("Umur :"))
            jurusan = input("Jurusan :")
            nilai = float(input("Nilai: "))

            if nilai < 0 or nilai > 100:
                raise ValueError("Nilai harus antara 0-100")

            mahasiswa = Mahasiswa(
                nama,
                umur,
                jurusan, 
                nilai
            )

            database.append(mahasiswa)

            print("Mahasiswa berhasil ditambahkan")

        except ValueError as error:

            print("Error: ", error)

    elif pilihan == "2":

        if len(database) == 0:

            print("Belum ada data")

        else:

            print("\n==== DATA MAHASISWA ====")

            for i, mahasiswa in enumerate(database, start=1):

                print(f"\nMahasiswa {i}")
                mahasiswa.tampilkan_data()

    elif pilihan == "3":

        keyword = input("Masukkan nama yang ingin dicari: ").lower()

        ditemukan = False

        for mahasiswa in database:

            if keyword in mahasiswa.nama.lower():

                print("\nData ditemukan:")
                mahasiswa.tampilkan_data()

                ditemukan = True

        if not ditemukan:

            print("Data Mahasiswa tidak ditemukan")  

    elif pilihan == "4":

        analisis_nilai(database)

    elif pilihan == "5":

        tampilkan_grafik(database)

    elif pilihan == "6":

        simpan_data(database)

    elif pilihan == "7":

        simpan_data(database)

        print("Program selesai")
        break

    else:

        print("Pilihan tidak valid")
