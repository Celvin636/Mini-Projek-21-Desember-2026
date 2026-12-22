class Hewan_Mitologi:
    def __init__(self, nama, jenis):
        self.nama = nama
        self.jenis = jenis

    def jenis_hewan_mitologi(self):
        print(f"{self.nama} berjenis {self.jenis}")

    def info(self):
        print(f"Nama: {self.nama}, Jenis: {self.jenis}")

class Naga(Hewan_Mitologi):
    def __init__(self, nama, jenis, warna_sisik="Merah bercampur Emas"):
        super().__init__(nama, jenis)
        self.warna_sisik = warna_sisik

    def suara(self):
        print(f"{self.nama} bersuara Roarr!")

    def Breath(self):
        print(f"{self.nama} Menyemburkan Api Luas!")  

class Griffin(Hewan_Mitologi):
    def __init__(self, nama, jenis, warna_bulu="Cokelat keemasan"):
        super().__init__(nama, jenis)
        self.warna_bulu = warna_bulu

    def suara(self):
        print(f"{self.nama} bersuara Pekikan Tajam!")

    def Dive_Attack(self):
        print(f"{self.nama} Menyerang Dari Udara!")

class Kitsune(Hewan_Mitologi):
    def __init__(self, nama, jenis, warna_bulu="Oranye keemasan"):
        super().__init__(nama, jenis)
        self.warna_bulu = warna_bulu

    def suara(self):
        print(f"{self.nama} bersuara Lolongan Halus!")

    def shapeshifting(self):
        print(f"{self.nama} sedang berubah wujud!")

Morax = Naga("Morax", "Naga", "Merah bercampur Emas")
Vryn = Griffin("Vryn", "Griffin", "Cokelat keemasan")
Kitsune = Kitsune("Kitsune", "Kitsune", "Oranye keemasan")

print("===== Informasi Hewan Mitologi =====\n")
print(f"Nama: {Morax.nama}")
Morax.jenis_hewan_mitologi()
Morax.suara()
print(f"{Morax.nama} memiliki warna sisik {Morax.warna_sisik}")
Morax.Breath()

print("-" * 50)

print(f"Nama: {Vryn.nama}")
Vryn.jenis_hewan_mitologi()
Vryn.suara()
print(f"{Vryn.nama} memiliki warna bulu {Vryn.warna_bulu}")
Vryn.Dive_Attack()

print("-" * 50)

print(f"Nama: {Kitsune.nama}")
Kitsune.jenis_hewan_mitologi()
Kitsune.suara()
print(f"{Kitsune.nama} memiliki warna bulu {Kitsune.warna_bulu}")
Kitsune.shapeshifting()