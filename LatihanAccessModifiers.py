class BankAccount:
    def __init__(self, owner_name, balance):
        self.owner_name = owner_name
        self.__balance = balance

    @property
    def balance(self):
        return self.__balance

    @balance.setter
    def balance(self, amount):
        if amount >= 0:
            self.__balance = amount
        else:
            raise ValueError("Saldo tidak boleh negatif")

    def deposit(self, amount):
        if amount > 0:
            self.__balance += amount
        else:
            raise ValueError("Jumlah deposit harus positif")

    def withdraw(self, amount):
        if 0 <= amount <= self.__balance:
            self.__balance -= amount
        else:
            raise ValueError("Penarikan melebihi saldo atau jumlah tidak valid")

# Bagian interaktif dengan pengguna
nama_pemilik = input("Masukkan nama pemilik rekening: ")
saldo_awal = float(input("Masukkan saldo awal: "))

rekening = BankAccount(nama_pemilik, saldo_awal)
print(f"Saldo awal {nama_pemilik}: {rekening.balance}")

while True:
    pilihan = input("Pilih aksi (deposit/withdraw/keluar): ")
    if pilihan.lower() == "deposit":
        jumlah_deposit = float(input("Masukkan jumlah yang ingin didepositkan: "))
        rekening.deposit(jumlah_deposit)
        print(f"Saldo setelah deposit: {rekening.balance}")
    elif pilihan.lower() == "withdraw":
        jumlah_tarik = float(input("Masukkan jumlah yang ingin ditarik: "))
        rekening.withdraw(jumlah_tarik)
        print(f"Saldo setelah penarikan: {rekening.balance}")
    elif pilihan.lower() == "keluar":
        break
    else:
        print("Pilihan tidak valid. Silakan pilih deposit, withdraw, atau keluar.")
