class Pengguna:
    def __init__(self, nama, telepon):
        self.nama = nama
        self.__telepon = telepon    # Private

    @property
    def telepon(self):
        return self.__telepon       # Getter

    @telepon.setter
    def telepon(self, nomor_baru):
        if len(nomor_baru) == 12 and nomor_baru.isdigit():
            self.__telepon = nomor_baru
        else:
            raise ValueError("Nomor telepon harus terdiri dari 12 digit angka")

pengguna1 = Pengguna("Adi Muhamad", "085220621404")
print(pengguna1.telepon)            # Akses data telepon

pengguna1.telepon = "085220621444"  # Ubah data dengan validasi
print(pengguna1.telepon)
