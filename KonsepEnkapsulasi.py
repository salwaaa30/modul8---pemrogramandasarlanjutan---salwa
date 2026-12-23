class Mahasiswa:
    def __init__(self, nama, nilai):
        self.nama = nama        # Public attribute
        self._nilai = nilai     # Protected attribute

    def tampilkan_nilai(self):
        return f"Nilai: {self._nilai}"

mahasiswa1 = Mahasiswa("Rina", 90)
print(mahasiswa1.nama)           # Bisa diakses, karena public
print(mahasiswa1.tampilkan_nilai())  # Akses ke protected melalui method
