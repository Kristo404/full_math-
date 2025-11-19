import math

def rumus_pythagoras():
    print("hitung!")
    a = float(input("masukan nilai a: "))
    b = float(input("masukan nilai b: "))
    hasil = (a**2) + (b**2)
    c = hasil**0.5
    print("nilai c: ", c)


def persamaan_lingkaran():
    print('hitung persamaan lingkaran!')
    r = float(input('masukan nilai r: '))
    jari_jari = r**2
    print('x^2 + y^2:', jari_jari)

def persamaan_lingkaranv4():
    print('hitung persamaan lingkaran!')
    r = float(input('masukan nilai r: '))
    jari_jari = r ** 2
    print('(x-)', jari_jari)

def jari_jari_lingkaran_dalam_sebuah_garisv3():
    print('jari_jari_lingkaran_dalam_sebuah_garis!')
    C = int(input('masukan C: '))
    B = int(input('masukan B: '))
    A = int(input('masukan A: '))
    D = (A/2)**2 + (B/2)**2 - C
    akarv2 = math.sqrt(D)
    print('jari_jari:', akarv2)

def persamaan_lingkaran_berdasarkan_diameter():
    print('persamaan lingkaran berdasarkan diameter')
    x1 = float(input('masukan x1: '))   
    x2 = float(input('masukan x2: '))  
    y1 = float(input('masukan y1: '))  
    y2 = float(input('masukan y2: '))
    hasil = (x2 - x1)**2 + (y2-y1)**2   
    akar = hasil**0.5
    r = 0.5 * akar
    print('jari_jari:', r)


def persamaan_lingkaran_v2():
    print('hitung persamaan lingkaran v2!')
    a = float(input('masukan nilai a: '))
    b = float(input('masukan nilai b: '))
    c = float(input('masukan nilai c: '))
    z = (a**2) + (b**2)
    akar = z**0.5
    r = (c/akar)**2
    print('x^2 + y^2:', r)


while True:
     userInput = int(input(
          "pilih rumus yang akan dipakai: \n\n1.rumus pythagoras\n2.persamaan lingkaran\n3.persamaan lingkaran berdasarkan diameter\n4.persamaan lingkaran v2\n5.jari_jari_lingkaran_dalam_sebuah_garisv3\n\n0.keluar program\n\npilih nomor berapa: "))
     if(userInput == 1):
         rumus_pythagoras()
     elif(userInput == 2):
         persamaan_lingkaran()    
     elif(userInput == 3):
         persamaan_lingkaran_berdasarkan_diameter()
     elif(userInput == 4):
         persamaan_lingkaran_v2()
     elif(userInput == 5):
         jari_jari_lingkaran_dalam_sebuah_garisv3()
     else:
        break


    