"""
===========================================
            MINI PROJECT
        Module : Database
===========================================
"""

import json

FILE_DATABASE = "data_mahasiswa.json"

def simpan_data(database):

    data = []

    for mahasiswa in database:
        data.append(mahasiswa.to_dict())

    with open(FILE_DATABASE, "w") as file:
        json.dump(data, file, indent=4)

    print("Data berhasil disimpan")

def baca_data():

    try:

        with open(FILE_DATABASE, "r") as file:
            return json.load(file)

    except FileNotFoundError:

        return[]