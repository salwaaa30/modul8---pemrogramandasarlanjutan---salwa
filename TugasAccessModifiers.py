class Student:
    def __init__(self, name, grade):
        self.name = name
        self.__grade = grade

    @property
    def grade(self):
        return self.__grade

    @grade.setter
    def grade(self, new_grade):
        if 0 <= new_grade <= 100:
            self.__grade = new_grade
        else:
            raise ValueError("Nilai harus antara 0 hingga 100")

    def display_student(self):
        return f"Nama: {self.name}, Nilai: {self.__grade}"

class GraduateStudent(Student):
    def __init__(self, name, grade, thesis_title):
        super().__init__(name, grade)
        self.thesis_title = thesis_title

    def display_student(self):
        return f"Nama: {self.name}, Nilai: {self.grade}, Tesis: {self.thesis_title}"

# Bagian interaktif dengan pengguna
while True:
    jenis_mahasiswa = input("Masukkan jenis mahasiswa (student/graduatestudent): ")

    if jenis_mahasiswa.lower() == "student":
        nama = input("Masukkan nama siswa: ")
        nilai = int(input("Masukkan nilai siswa: "))
        siswa = Student(nama, nilai)
        print(siswa.display_student())

    elif jenis_mahasiswa.lower() == "graduatestudent":
        nama = input("Masukkan nama mahasiswa S2: ")
        nilai = int(input("Masukkan nilai mahasiswa S2: "))
        tesis = input("Masukkan judul tesis: ")
        mahasiswa = GraduateStudent(nama, nilai, tesis)
        print(mahasiswa.display_student())

    else:
        print("Jenis mahasiswa tidak valid. Silakan pilih student atau graduatestudent.")

    lanjut = input("Ingin memasukkan data mahasiswa lagi? (ya/tidak): ")
    if lanjut.lower() != "ya":
        break
