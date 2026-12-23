class Mahasiswa:
    def __init__(self, nama, nilai):
        self.__nilai = nilai      # Private

    @property
    def nilai(self):
        return self.__nilai       # Getter

    @nilai.setter
    def nilai(self, nilai_baru):
        if 0 <= nilai_baru <= 100:
            self.__nilai = nilai_baru
        else:
            raise ValueError("Nilai harus di antara 0 dan 100")

mahasiswa1 = Mahasiswa("Rina", 90)
print(mahasiswa1.nilai)            # Mengakses nilai (getter)
mahasiswa1.nilai = 95              # Mengubah nilai (setter)
print(mahasiswa1.nilai)
