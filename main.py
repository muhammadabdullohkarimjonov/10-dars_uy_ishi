
# 1. Talaba ma’lumotlari
# namedtuple yordamida Student nomli tuzilma yarating:
# maydonlar: name, age, score
# 5 ta talaba obyektini yarating
# faqat balli 80 dan katta bo‘lgan talabalarni chiqaring

from collections import namedtuple

Student = namedtuple("Student", ["name", "age", "score"])
students = [
    Student("Toxir", 19, 90),
    Student("Sobir", 21, 55),
    Student("Bakir", 22, 75),
    Student("Yusuf", 20, 80),
    Student("Aziz", 19, 65)
]
reytinglar = [res for res in students if res.score > 80]
for student in reytinglar:
    print(f"Ism: {student.name}, Yosh: {student.age}, Ball: {student.score}")

# 2. Mahsulotlar tahlili
# Product nomli namedtuple yarating:
# name, price, quantity
# mahsulotlar ro‘yxatini tuzing
# umumiy qiymati (price * quantity) 100 000 dan katta mahsulotlarni chiqaring

from collections import namedtuple
Product = namedtuple("Product", ["name", "price", "quantity"])
products = [
    Product("Televizor", 2_000_000, 10),
    Product("Planshet", 3_000_000, 7),
    Product("Zaryadnik_tel", 90_000, 1),
    Product("naushnik", 50_000, 1)
]
result = [res for res in products if res.price * res.quantity > 100_000]

for res in result:
    obshiy = res.price * res.quantity
    print(f"Nom: {res.name}, Narx: {res.price}, Soni: {res.quantity} ")


# 3. Faqat juft sonlar iteratori
# 1 dan 20 gacha faqat juft sonlarni qaytaradigan iterator klass yarating.
class JuftSonlar:
    def __init__(self):
        self.num = 2

    def __iter__(self):
        return self
    def __next__(self):
        if self.num <= 20:
            res = self.num
            self.num += 2
            return res
        raise StopIteration
for i in JuftSonlar():
    print(i)

# 4. Teskari iterator
# Ro‘yxatni oxiridan boshiga qarab aylanuvchi iterator yarating.

class TeskariIterator:
    def __init__(self, num):
        self.num = num
        self.index = len(num) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index >= 0:
            value = self.num[self.index]
            self.index -= 1
            return value
        raise StopIteration
numbers = [1, 2, 3, 4, 5]
for i in TeskariIterator(numbers):
    print(i)

# 5. Iterator + shart
# Ro‘yxatdan faqat 5 dan katta sonlarni qaytaradigan iterator yozing.
class kattaIterator:
    def __init__(self, num):
        self.num = num
        self.index = len(num) - 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.index > 5:
            value = self.num[self.index]
            self.index -= 1
            return value
        raise StopIteration
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
for i in kattaIterator(numbers):
    print(i)

# 8. Oddiy generator
# `numbers()` nomli generator yozing, u 1 dan 10 gacha bo‘lgan sonlarni `yield` qilsin.
def numbers():
    for i in range(1, 11):
        yield i

for num in numbers():
    print(num)

# 9. Juft sonlar generatori
# 1 dan 50 gacha bo‘lgan **faqat juft** sonlarni qaytaruvchi generator yozing.
numbers = (num for num in range(0, 50+1, 2))
for num in numbers:
    print(num)

# 10. Range o‘rniga generator
# `my_range(start, end)` generator yozing (`end` kirmaydi).
def my_range(start, end):
    res = start
    while res < end:
        yield res
        res += 1
for i in my_range(4, 9):
    print(i)

# 11. Kvadratlar generatori
# 1 dan N gacha bo‘lgan sonlarning **kvadratini** qaytaruvchi generator yozing.
n = int(input("Son kiriting: "))
kvadrat_sonlar = (num ** 2 for num in range(1, n+1))
for num in kvadrat_sonlar:
    print(num)

# 12. Bo‘linadigan sonlar
# 1 dan 100 gacha bo‘lgan, **3 va 5 ga bo‘linadigan** sonlarni generator orqali chiqaring.
def bolish_5_3():
    for num in range(1, 101):
        if num % 3 == 0 and num % 5 == 0:
            yield num

for i in bolish_5_3():
    print(i)

# 13. Stringdan unli harflar
# Berilgan matndan faqat **unli harflarni** (`a, e, i, o, u`) `yield` qiluvchi generator yozing.
def unli_harflar(texts: str):
    for text in texts.lower():
        if text in "auieo":
            yield text
matn = "Hello World"
for i in unli_harflar(matn):
    print(i)

# 14. Listdan musbat sonlar
# List ichidan faqat **musbat sonlarni** qaytaruvchi generator yozing.
def musbat_sonlar(nums):
    for num in nums:
        if num > 0:
            yield num

nums = [-1, 2, -3, 4, -5, 6]
for i in musbat_sonlar(nums):
    print(i)

# 15. Toq sonlar
# 1 dan 15 gacha bo‘lgan faqat toq sonlar uchun {son: son} dict generator yozing.
toq_sonlar = {num: num for num in range(1, 16) if  num % 2 != 0}
print(toq_sonlar)

# 16. Bo‘linish sharti
# 1 dan 50 gacha bo‘lgan, 3 ga bo‘linadigan sonlar uchun {son: son*2} dict generator yozing.
res = {num: num * 2 for num in  range(1, 51) if num % 3 == 0}
print(res)







