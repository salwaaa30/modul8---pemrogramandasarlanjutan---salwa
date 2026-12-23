class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama         # Public
        self._nilai = nilai      # Protected
        self.__jurusan = "TI"    # Private

    def tampilkan_jurusan(self):
        return self.__jurusan

mahasiswa1 = Mahasiswa("Rina", 90)
print(mahasiswa1.nama)             # Public: Bisa diakses
print(mahasiswa1._nilai)           # Protected: Bisa diakses (tapi tidak dianjurkan)
# print(mahasiswa1.__jurusan)      # Private: Tidak bisa diakses
print(mahasiswa1.tampilkan_jurusan())  # Akses melalui method

