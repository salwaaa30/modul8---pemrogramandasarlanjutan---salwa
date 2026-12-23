class Mahasiswa:
    def __init__(self, nama, nilai):
        self._nilai = nilai      # Protected
        self.__jurusan = "TI"    # Private

mahasiswa1 = Mahasiswa("Rina", 90)
print(mahasiswa1._nilai)          # Akses protected (bisa dilakukan)
# print(mahasiswa1.__jurusan)     # Akses private (tidak bisa dilakukan)
print(mahasiswa1._Mahasiswa__jurusan) # Bisa diakses via name mangling
