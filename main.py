# 11
class Kompyuter:
    def __init__(self, nomi, xotira):
        self.nomi = nomi
        self.__xotira = 512

    def yuklash(self, gb):
        if gb <= self.__xotira:
            self.__xotira -= gb
            print(f"{gb} GB yuklandi. Qolgan xotira: {self.__xotira} GB")
        else:
            print("Xotira yetarli emas!")

    def ochirish(self, gb):
        self.__xotira += gb
        print(f"{gb} GB o'chirildi. Joriy xotira: {self.__xotira} GB")

    def info(self):
        print(f"Kompyuter: {self.nomi}, Bo'sh xotira: {self.__xotira} GB")

# 12
class Kino:
    def __init__(self, nomi, reyting):
        self.nomi = nomi
        self.__reyting = 2

    def baho_qosh(self, baho):
        self.__reyting += baho
        print(f"{baho} baho qo'shildi. Joriy reyting: {self.__reyting}")

    def info(self):
        print(f"Kino: {self.nomi}, Umumiy reyting: {self.__reyting}")

# 13
class Universitet:
    def __init__(self, nomi, studentlar):
        self.nomi = nomi
        self.__studentlar = 1000

    def qabul(self, n):
        self.__studentlar += n

    def bitiruv(self, n):
        self.__studentlar -= n

    def info(self):
        print(f"nomi: {self.nomi}, studentlar soni: {self.__studentlar}")

u1 = Universitet("TATU", 1000)

# 14
class Kafe:
    def __init__(self, nomi, darovmat):
        self.nomi = nomi
        self.__darovmat = 150

    def sotuv(self, summa):
        self.__darovmat += summa

    def harajat(self, summa):
        self.__darovmat -= summa

    def info(self):
        print(f"nomi: {self.nomi}, darovmat: {self.__darovmat}")

k1 = Kafe("lkdjqiufnewfliheifchp", 150)

# 15
class Uy:
    def __init__(self, manzil, narx):
        self.manzil = manzil
        self.__narx = 40000

    def narx_ochir(self, qiymat):
        self.__narx += qiymat

    def narx_tushir(self, qiymat):
        self.__narx -= qiymat

    def info(self):
        print(f"manzil {self.manzil}, narx: {self.__narx}")

u1 = Uy("Drujba", 40000)

# 16
class Sportchi:
    def __init__(self, ism, ochko):
        self.ism = ism
        self.__ochko = 5

    def gol_ur(self):
        self.__ochko += 1

    def info(self):
        print(f"ism: {self.ism}, ochko: {self.__ochko}")


s1 = Sportchi("Jamshid")
s1.info()

s1.gol_ur()
s1.info()

# 17
class Oyin:
    def __init__(self, nomi, level):
        self.nomi = nomi
        self.level = level

    def level_oshir(self):
        self.level += 1

    def level_tushir(self):
        self.level -= 1

    def info(self):
        print(f"nomi: {self.nomi}, level: {self.level}")


o1 = Oyin("Genshin Impact", 45)
o1.info()
o1.level_oshir()
o1.info()
o1.level_tushir()
o1.level_tushir()
o1.info()

# 18
class Kutubxona:
    def __init__(self, nomi, kitob_soni):
        self.nomi = nomi
        self.kitob_soni = kitob_soni

    def qoshish(self, n):
        self.kitob_soni += n

    def olish(self, n):
        self.kitob_soni -= n

    def info(self):
        print(f"nomi: {self.nomi}, kitoblar soni: {self.kitob_soni}")


k1 = Kutubxona("Markaziy kutubxona", 1250)
k1.info()
k1.qoshish(300)
k1.info()
k1.olish(150)
k1.info()

# 19
class Dars:
    def __init__(self, nomi, soat):
        self.nomi = nomi
        self.__soat = 5

    def ochir(self, n):
        self.__soat += n

    def kamaytir(self, n):
        self.__soat -= n

    def info(self):
        print(f"nomi: {self.nomi}, soat: {self.__soat}")


d1 = Dars("Matematika", 5)

d1.ochir(1)
d1.info()

# 20
class Internet:
    def __init__(self, egasi, mb):
        self.egasi = egasi
        self.__mb = 10000

    def qosh(self, mb):
        self.__mb += mb

    def ishlat(self, mb):
        self.__mb -= mb

    def info(self):
        print(f"egasi: {self.egasi}, mb: {self.__mb}")

i1 = Internet("Jamshid", 10000)

i1.qosh(2000)
i1.info()

i1.ishlat(4000)
i1.info()
