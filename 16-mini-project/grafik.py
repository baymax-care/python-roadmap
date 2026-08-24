"""
===========================================
            MINI PROJECT
           Module : Grafik
===========================================
"""

import matplotlib.pyplot as plt


def tampilkan_grafik(database):

    if len(database) == 0:

        print("Belum ada data mahasiswa sama sekali")
        return

    nama = [mahasiswa.nama for mahasiswa in database]

    nilai = [mahasiswa.nilai for mahasiswa in database]

    plt.bar(nama, nilai)

    plt.title("Nilai Mahasiswa")
    plt.xlabel("Nama")
    plt.ylabel("Nilai")

    plt.show()