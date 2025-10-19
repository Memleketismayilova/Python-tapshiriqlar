# 1-dən 10-a qədər ədədlərin kvadratını çap edən proqram
for i in range(1, 11):
    print(i ** 2)

# 1-dən n-ə qədər olan cüt ədədləri çap et. n konsoldan daxil edilir.
n = int(input("n ədədini daxil edin: "))
print('1-dən n-ə qədər olan cüt ədədlər:')
for i in range(1, n + 1):
    if i % 2 == 0:
        print(i)

# Mənfi ədəd daxil edilənə qədər ədədləri toplayan proqram yaz.
cem = 0
while True:
    eded = int(input("Ədəd daxil edin: "))
    if eded < 0:
        break
    cem += eded

print("Daxil edilən ədədlərin cəmi:", cem)

# 1-dən 10-a qədər ədədləri yaz, amma 4 və 7-ni keç
for i in range(1, 11):
    if i == 4 or i == 7:
        continue
    print(i)

# İki ədədin cəmini, fərqini, hasilini, bölünməsini tapan funksiya yaz.
def emeliyyatlar(a, b):
    cem = a + b
    ferq = a - b
    hasil = a * b
    if b != 0:
        bolme = a / b
    else:
        bolme = "0-a bölmək olmaz!"

    print(f"Cəm: {cem}")
    print(f"Fərq: {ferq}")
    print(f"Hasil: {hasil}")
    print(f"Bölmə: {bolme}")

a = float(input("Birinci ədədi daxil edin: "))
b = float(input("İkinci ədədi daxil edin: "))

emeliyyatlar(a, b)

# Verilən ədədin cüt olub-olmadığını yoxlayan funksiya
def cut(eded):
    if eded % 2 == 0:
        print("cüt ədəddir.")
    else:
        print("tək ədəddir.")
n = int(input("Ədədi daxil edin: "))
cut(n)

