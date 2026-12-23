# Modul 8 — Enkapsulasi dalam Python

Kumpulan contoh program praktikum untuk mempelajari **enkapsulasi** dalam pemrograman berorientasi objek (OOP) menggunakan Python. Contoh-contoh di folder ini memperlihatkan cara mengelompokkan data dan perilaku dalam class, membatasi akses atribut melalui konvensi penamaan, serta memvalidasi data dengan property.

Materi ini cocok untuk pemula yang sudah mengenal dasar Python seperti variabel, fungsi, kondisi, dan perulangan.

## Tujuan pembelajaran

Setelah mempelajari contoh-contoh ini, diharapkan Anda dapat:

- memahami hubungan antara class, objek, atribut, method, dan `self`;
- membedakan atribut public, protected, dan private dalam konvensi Python;
- menjelaskan **name mangling** pada atribut dengan dua garis bawah di depan;
- menggunakan `@property` sebagai getter dan setter dengan validasi;
- memahami contoh penerapan enkapsulasi pada data mahasiswa dan rekening bank;
- mengenali pewarisan (`inheritance`) dan penggantian method (`overriding`).

## Daftar program

| File | Materi |
|---|---|
| `KonsepEnkapsulasi.py` | Contoh awal class `Mahasiswa`, atribut public dan protected, serta method untuk menampilkan nilai. |
| `AccessModifiers.py` | Perbandingan atribut public, protected (`_`), dan private (`__`), termasuk akses melalui method. |
| `SingleDoubleUnderscore.py` | Perbedaan satu dan dua garis bawah serta contoh name mangling. |
| `PropertyDecorators.py` | Getter dan setter dengan `@property`; nilai mahasiswa dibatasi dari 0 sampai 100. |
| `StudiKasusEnkapsulasi.py` | Property untuk membaca dan mengubah nomor telepon dengan validasi 12 digit. |
| `LatihanAccessModifiers.py` | Simulasi rekening bank dengan saldo, deposit, penarikan, dan menu interaktif. |
| `TugasAccessModifiers.py` | Class `Student` dan `GraduateStudent`, property nilai, pewarisan, dan overriding. |

## Konsep utama

### Class dan objek

**Class** adalah cetak biru. **Objek** adalah sesuatu yang dibuat dari cetak biru tersebut. Misalnya, `Mahasiswa` adalah class dan `mahasiswa1 = Mahasiswa("Rina", 90)` membuat objek.

- **Atribut** menyimpan data objek, contohnya `nama` dan `nilai`.
- **Method** adalah fungsi di dalam class yang mendeskripsikan perilaku objek.
- `self` merujuk pada objek yang sedang bekerja.
- `__init__` dijalankan ketika objek dibuat dan biasanya mengisi data awal.

### Tingkat akses atribut di Python

Python menggunakan konvensi penamaan, bukan pengunci akses seperti pada beberapa bahasa pemrograman lain:

- `nama` — **public**, boleh diakses langsung dari luar class.
- `_nilai` — **protected** menurut konvensi; garis bawah mengisyaratkan bahwa atribut sebaiknya dianggap sebagai detail internal. Python tetap mengizinkan akses langsung.
- `__jurusan` — nama atribut mengalami **name mangling**, sehingga akses langsung dengan nama tersebut biasanya tidak berhasil dari luar class. Ini membantu menghindari akses atau benturan nama yang tidak disengaja, tetapi bukan mekanisme keamanan.

Untuk atribut internal, class dapat menyediakan method atau property sebagai cara akses yang lebih terkontrol. Hindari mengakses nama hasil name mangling seperti `_Mahasiswa__jurusan` dalam kode sehari-hari.

### Property dan validasi

`@property` memungkinkan method getter dipakai seperti atribut, misalnya `objek.nilai`. Setter ditulis dengan `@nilai.setter` dan dijalankan saat nilai diberikan, misalnya `objek.nilai = 95`.

Dengan setter, aturan perubahan data—seperti nilai harus berada dalam rentang 0–100—dapat diletakkan di satu tempat. Jika aturan dilanggar, contoh di modul menggunakan `ValueError`.

### Pewarisan dan overriding

Pada `GraduateStudent(Student)`, `GraduateStudent` mewarisi perilaku `Student`. Pemanggilan `super().__init__(...)` menjalankan inisialisasi dari class induk. `GraduateStudent` menambahkan judul tesis dan mengganti (`override`) method `display_student()` agar informasinya turut ditampilkan.

## Menjalankan program

Pastikan Python sudah terpasang, lalu buka terminal di folder ini. Contoh menjalankan program:

```powershell
python .\KonsepEnkapsulasi.py
```

Ganti nama file sesuai contoh yang ingin dipelajari. File `LatihanAccessModifiers.py` dan `TugasAccessModifiers.py` meminta input dari terminal. File lain menampilkan hasil contoh secara langsung.

Tidak ada paket tambahan yang diperlukan untuk menjalankan contoh-contoh ini; semuanya menggunakan fitur bawaan Python.

## Urutan belajar yang disarankan

1. `KonsepEnkapsulasi.py` — mulai dengan class, objek, atribut, dan method.
2. `AccessModifiers.py` dan `SingleDoubleUnderscore.py` — pelajari konvensi akses dan name mangling.
3. `PropertyDecorators.py` — pahami getter, setter, dan validasi.
4. `StudiKasusEnkapsulasi.py` — lihat validasi pada nomor telepon.
5. `LatihanAccessModifiers.py` — ikuti alur transaksi rekening melalui input dan perulangan.
6. `TugasAccessModifiers.py` — pelajari property bersama pewarisan dan overriding.

## Catatan saat bereksperimen

- Nomor telepon sebaiknya disimpan sebagai teks (`str`), bukan angka, agar angka `0` di awal tidak hilang.
- Beberapa constructor menyimpan nilai awal langsung ke atribut internal, sehingga setter tidak otomatis dijalankan untuk nilai awal. Karena itu, validasi yang hanya ada di setter belum tentu memvalidasi data saat objek pertama kali dibuat.
- Input yang tidak dapat dikonversi ke `int` atau `float`, atau transaksi yang melanggar aturan, dapat menghasilkan `ValueError`. Contoh-contoh ini ditujukan untuk belajar dan belum menangani semua kesalahan input.

Silakan jalankan setiap file dan ubah nilai atau inputnya untuk mengamati bagaimana program bekerja.
