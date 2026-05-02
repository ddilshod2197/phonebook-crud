class TelefonRaqamlarKitobi:
    def __init__(self):
        self.raqamlar = {}

    def qo'sh(self, ism, telefon):
        if ism in self.raqamlar:
            print("Bu ismga telefon raqami mavjud.")
        else:
            self.raqamlar[ism] = telefon
            print(f"{ism}ning telefon raqami qo'shildi.")

    def o'chir(self, ism):
        if ism in self.raqamlar:
            del self.raqamlar[ism]
            print(f"{ism}ning telefon raqami o'chirildi.")
        else:
            print("Bu ismga telefon raqami mavjud emas.")

    def o'zgartir(self, ism, telefon):
        if ism in self.raqamlar:
            self.raqamlar[ism] = telefon
            print(f"{ism}ning telefon raqami o'zgartirildi.")
        else:
            print("Bu ismga telefon raqami mavjud emas.")

    def ko'rish(self, ism=None):
        if ism:
            if ism in self.raqamlar:
                print(f"{ism}ning telefon raqami: {self.raqamlar[ism]}")
            else:
                print("Bu ismga telefon raqami mavjud emas.")
        else:
            for ism, telefon in self.raqamlar.items():
                print(f"{ism}ning telefon raqami: {telefon}")


kitob = TelefonRaqamlarKitobi()

while True:
    print("1. Qo'sh")
    print("2. O'chir")
    print("3. O'zgartir")
    print("4. Ko'rish")
    print("5. Chiqish")
    amal = input("Istalgan amalni tanlang: ")

    if amal == "1":
        ism = input("Ismni kiriting: ")
        telefon = input("Telefon raqamni kiriting: ")
        kitob.qo'sh(ism, telefon)
    elif amal == "2":
        ism = input("Ismni kiriting: ")
        kitob.o'chir(ism)
    elif amal == "3":
        ism = input("Ismni kiriting: ")
        telefon = input("Yangi telefon raqamni kiriting: ")
        kitob.o'zgartir(ism, telefon)
    elif amal == "4":
        ism = input("Ismni kiriting (bo'sh qoldirsa barcha ma'lumotlar ko'rsatiladi): ")
        kitob.ko'rish(ism)
    elif amal == "5":
        break
    else:
        print("Istalgan amalni tanlang.")
```

Bu kodda biz telefon raqamlar kitobini dictionary sifatida yaratib, CRUD amallarini bajaramiz. Kitobga qo'shish, o'chirish, o'zgartirish va ko'rish amallari mavjud. Kitobga qo'shish uchun ism va telefon raqami kiritiladi, o'chirish uchun ism kiritiladi, o'zgartirish uchun ism va yangi telefon raqami kiritiladi, ko'rish uchun ism kiritiladi (bo'sh qoldirsa barcha ma'lumotlar ko'rsatiladi).
