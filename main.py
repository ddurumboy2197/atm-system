class ATM:
    def __init__(self):
        self.balans = 0

    def pul_yuklash(self, summa):
        self.balans += summa
        print(f"Pul yuklash muvaffaqiyatli amalga oshirildi. Balans: {self.balans}")

    def pul_chiqarish(self, summa):
        if summa > self.balans:
            print("Pul balansingiz yetarli emas.")
        else:
            self.balans -= summa
            print(f"Pul chiqarish muvaffaqiyatli amalga oshirildi. Balans: {self.balans}")

    def balansni_ko'rsatish(self):
        print(f"Pul balansingiz: {self.balans}")


atm = ATM()

while True:
    print("1. Pul yuklash")
    print("2. Pul chiqarish")
    print("3. Balansni ko'rsatish")
    print("4. Chiqish")
    ch = input("Izoh: ")

    if ch == "1":
        summa = float(input("Pul yuklash summasini kiriting: "))
        atm.pul_yuklash(summa)
    elif ch == "2":
        summa = float(input("Pul chiqarish summasini kiriting: "))
        atm.pul_chiqarish(summa)
    elif ch == "3":
        atm.balansni_ko'rsatish()
    elif ch == "4":
        break
    else:
        print("Izoh: Xato tanlov.")
```

Bu kodda biz ATM tizimini yaratib, unga pul yuklash, chiqarish va balansni ko'rsatish funksiyalarini qo'shib, ularni ishga tushiramiz. Funksiyalar quyidagilar:

- `pul_yuklash(summa)`: Pul yuklash funksiyasi, unga pul yuklash summasini olib, balansga qo'shadi.
- `pul_chiqarish(summa)`: Pul chiqarish funksiyasi, unga pul chiqarish summasini olib, balansdan olib tashlaydi.
- `balansni_ko'rsatish()`: Balansni ko'rsatish funksiyasi, balansni ekranga chiqaradi.

Kodda biz bu funksiyalarni ishga tushirish uchun while tsiklini ishlatib, quyidagilarni amalga oshiramiz:

- Menyu chiqarib, foydalanuvchidan tanlovni so'rayamiz.
- Tanlovga qarab, funksiyani ishga tushiramiz.
- Funksiya ishladi yoki yo'qligini tekshiramiz.
- Foydalanuvchi chiqishni tanlasa, tsikl tugaydi.
