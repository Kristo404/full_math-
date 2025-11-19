'''
rows = 5
for i in range(1, rows + 1):
    print(' ' * (rows - i)+
          '*' * (2 * i -1))

rows = 5
for i in range(1, rows + 1):
    print(' ' * (rows - i)+
          '*' * (2 * i - 1))
for i in range(rows - 1, 0, -1):
    print(' ' * (rows - i)+
          '*' *(2 * i -1))

def p(n=1):
    if n > 100:
        return
    print(n)
    p(n + 1)
p()

a = 'hi '
print(a * 3 + 'python')

n = 20
if n == 20:
    print('hello')
else:
    print('world')

text = 'abc'
num = "789"
print(text[2] + num[1])

email = input('enter email: ')
if "@" in email and '.' in email:
    print('valid')
else:
    print('invalid')

a = int('20', 4)
print(a)


nums = [1, 2, 3]
for i in nums:
    nums.append(i)
    if len(nums) > 6:
        break
print(nums)


p = '7'
q = '2'
print(int(p+q) - int(q+p))


import random
from turtle import *
setup(600, 600)
setworldcoordinates(-6, -1, 5, 11)
tracer(0)
bgcolor('black')
p=(0,0)
for i in range(100000):
    goto(p)
    dot(2, '#00Af00')
    r=random.uniform(0,1)
    if r<0.01:
        p = (0,0.16*p[1])
    elif r<0.86:
        p=(0.85*p[0]+0.04*p[1],
           -0.04*p[0]+0.85*p[1]+1.6)
    elif r<0.93:
        p=(0.2*p[0]-0.26*p[1],
           0.23*p[0]+0.22*p[1]+1.6)
    else:
        p=(0.2*p[0]+0.28*p[1],
           0.26*p[0]+0.24*p[1]+0.44)
    if 1%1000 == 0:
        turtle()
        up()
        update()
done()


from datetime import datetime

hour = datetime.now().hour
if hour<12:
    print('morning')
elif hour<10:
    print('afternoon')
else:
    print('evening')

list = [1, 2, 3, 4, 5, 6, 7,]
for i in list:
    if i == 5:
        break
else:
    print('loop')


x = 5
if x > 3:
    print('yes')
else:
    print('no')

# Jumlah baris setengah
n = int(input('n : '))

# Bagian atas
for i in range(1, n+1):
    print(' ' * (n - i) + '*' * (2*i - 1))

# Bagian bawah
for i in range(n-1, 0, -1):
    print(' ' * (n - i) + '*' * (2*i - 1))


# Iterating over a list
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# Iterating over a string
for char in "Python":
    print(char)

# Iterating using range()
for i in range(5):  # Iterates from 0 to 4
    print(i)

    
count = 0
while count < 5:
    print(count)
    count += 1  # Increment count to eventually make the condition False

i = int(input('i : '))
while i < 6:
    print(i)
    if i == 3:
        break  # Keluar dari loop saat i = 3
    i += 1
# Output: 1, 2, 3

for x in range(6):
    if x == 3:
        continue  # Melewati pencetakan x=3, lalu lanjut ke x=4
    print(x)
# Output: 0, 1, 2, 4, 5

buah = ["apel", "pisang", "mangga", "ceri"]

for x in buah:
    print(f"Sedang memeriksa: {x}")
    if x == "mangga":
        print("Mangga ditemukan! 🛑")
        # Masukkan perintah di sini
    print('x')

buah = ["apel", "pisang", "mangga"]

for y in buah:
    if y == "pisang":
        continue  # Perintah ini akan melompat ke item berikutnya
    print(y)

angka = 1
# Kondisi: Selama 'angka' kurang dari atau sama dengan 5, jalankan loop
while angka <= 5:
    print(angka)
    break
    # ❓ PERNYATAAN PENTING DI SINI ❓

angka = 1

# Kondisi: selama angka <= 5, tetap True
while angka <= 5:
    print(angka)
    
    # PERNYATAAN PENTING: Mengubah nilai agar kondisi suatu saat menjadi False
    angka += 1 

# Output: 1, 2, 3, 4, 5

x = 0
while x < 5:
    x += 1
    if x == 3:
        break # Menghentikan loop sebelum kondisinya False
else:
    print("Loop selesai secara alami!")
    

angka = 10
while angka >= 1: # Kondisi: selama angka lebih besar atau sama dengan 1
    print(angka)
    angka -= 1   # Langkah penting: memastikan kondisi suatu saat menjadi False

for i in range(10, 0, -1):
    print(i)
'''

angka_rahasia = 7
tebakan = 0 # Nilai awal agar loop bisa dimulai

while tebakan != angka_rahasia:
    print("Angka masih salah. Tebak lagi!")
    
    # ❓ BARIS KRUSIAL UNTUK MENGUBAH KONDISI ❓
    tebakan = int(input("Masukkan tebakan Anda (1-10): "))

print("Selamat! Anda berhasil menebak angka rahasia (7)!")