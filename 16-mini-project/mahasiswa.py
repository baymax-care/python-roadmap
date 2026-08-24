"""
===========================================
            MINI PROJECT
        Module : Mahasiswa
===========================================
"""

class Mahasiswa:

    def __init__(self, nama, umur, jurusan, nilai):
        self.nama = nama
        self.umur = umur
        self.jurusan = jurusan
        self.nilai = nilai

    def tampilkan_data(self):

        print(f"Nama    : {self.nama}")
        print(f"Umur    : {self.umur}")
        print(f"Jurusan : {self.jurusan}")
        print(f"Nilai    : {self.nilai}")

    def to_dict(self):

        return{
            "nama": self.nama,
            "umur": self.umur,
            "jurusan": self.jurusan,
            "nilai": self.nilai
        }
