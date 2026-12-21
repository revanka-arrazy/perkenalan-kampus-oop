# ==========================================
# PT. UDAR IDER - Sistem Pegawai Konstruksi
# Konsep: Inheritance / Pewarisan - Python
# ==========================================

# 1. KELAS INDUK (Parent Class)
class Pegawai:
    def __init__(self, nama, nik, gaji_pokok):
        self.nama = nama
        self.nik = nik
        self.perusahaan = "PT. UDAR IDER"
        self.gaji_pokok = gaji_pokok

    def absen(self):
        print(f"{self.nama} sudah absen di proyek {self.perusahaan}")

    def hitung_gaji(self):
        return self.gaji_pokok

    def tampilkan_data(self):
        print("--- Data Pegawai ---")
        print(f"Nama        : {self.nama}")
        print(f"NIK         : {self.nik}")
        print(f"Perusahaan  : {self.perusahaan}")
        print(f"Gaji Pokok  : Rp {self.gaji_pokok:,.0f}")

# 2. KELAS ANAK 1: Mandor (mewarisi Pegawai)
class Mandor(Pegawai):
    def __init__(self, nama, nik, gaji_pokok, jumlah_tukang):
        super().__init__(nama, nik, gaji_pokok)
        self.jumlah_tukang = jumlah_tukang
        self.tunjangan_mandor = 1500000

    # Override: gaji mandor = gaji pokok + tunjangan
    def hitung_gaji(self):
        return super().hitung_gaji() + self.tunjangan_mandor

    def perintah_kerja(self):
        print(f"{self.nama} memerintah {self.jumlah_tukang} tukang untuk mulai bekerja!")

    def tampilkan_data(self):
        super().tampilkan_data()
        print(f"Jabatan     : Mandor")
        print(f"Bawahan     : {self.jumlah_tukang} Tukang")
        print(f"Total Gaji  : Rp {self.hitung_gaji():,.0f}")

# 3. KELAS ANAK 2: Tukang (mewarisi Pegawai)
class Tukang(Pegawai):
    def __init__(self, nama, nik, gaji_pokok, keahlian, jam_lembur):
        super().__init__(nama, nik, gaji_pokok)
        self.keahlian = keahlian
        self.jam_lembur = jam_lembur
        self.upah_lembur_per_jam = 50000

    def hitung_gaji(self):
        return super().hitung_gaji() + (self.jam_lembur * self.upah_lembur_per_jam)

    def bekerja(self):
        print(f"{self.nama} sedang bekerja sebagai tukang {self.keahlian}")

    def tampilkan_data(self):
        super().tampilkan_data()
        print(f"Jabatan     : Tukang {self.keahlian}")
        print(f"Jam Lembur  : {self.jam_lembur} jam")
        print(f"Total Gaji  : Rp {self.hitung_gaji():,.0f}")

# 4. KELAS ANAK 3: Engineer Sipil (mewarisi Pegawai)
class EngineerSipil(Pegawai):
    def __init__(self, nama, nik, gaji_pokok, proyek):
        super().__init__(nama, nik, gaji_pokok)
        self.proyek = proyek
        self.tunjangan_proyek = 2500000

    def hitung_gaji(self):
        return super().hitung_gaji() + self.tunjangan_proyek

    def cek_desain(self):
        print(f"{self.nama} sedang mengecek desain struktur proyek {self.proyek}")

    def tampilkan_data(self):
        super().tampilkan_data()
        print(f"Jabatan     : Engineer Sipil")
        print(f"Proyek      : {self.proyek}")
        print(f"Total Gaji  : Rp {self.hitung_gaji():,.0f}")

# 5. PROGRAM UTAMA
if __name__ == "__main__":
    print("=== SISTEM PEGAWAI PT. UDAR IDER ===\n")

    mandor1 = Mandor("Budi Santoso", "UDR001", 6000000, 10)
    tukang1 = Tukang("Andi Wijaya", "UDR002", 3500000, "Bata & Plester", 5)
    engineer1 = EngineerSipil("Sari Dewi", "UDR003", 8000000, "Gedung 3 Lantai Bayah")

    mandor1.absen()
    mandor1.perintah_kerja()
    mandor1.tampilkan_data()
    print("")

    tukang1.absen()
    tukang1.bekerja()
    tukang1.tampilkan_data()
    print("")

    engineer1.absen()
    engineer1.cek_desain()
    engineer1.tampilkan_data()