"""
===========================================
            MINI PROJECT
        Module : Analisis
===========================================
"""

import numpy as np


def analisis_nilai(database):

    if len(database) == 0:

        print("Belum ada data mahasiswa sama sekali")
        return

    nilai = np.array([mahasiswa.nilai for mahasiswa in database])

    print("\n ==== ANALISIS NILAI ====")

    print("Rata-rata    :", np.mean(nilai))
    print("Nilai tertinggi :", np.max(nilai))
    print("Nilai terendah  :", np.min(nilai))