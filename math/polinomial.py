class Polinomial:
    def __init__(self, koefisien):
        self.koefisien = koefisien

    def derajat(self):
        return len(self.koefisien) - 1

    def tambah(self, polinomial_lain):
        derajat_maks = max(self.derajat(), polinomial_lain.derajat())
        hasil_koef = [0] * (derajat_maks + 1)
        for i in range(len(self.koefisien)):
            hasil_koef[i] += self.koefisien[i]
        for i in range(len(polinomial_lain.koefisien)):
            hasil_koef[i] += polinomial_lain.koefisien[i]
        return Polinomial(hasil_koef)

    def kurang(self, polinomial_lain):
        derajat_maks = max(self.derajat(), polinomial_lain.derajat())
        hasil_koef = [0] * (derajat_maks + 1)
        for i in range(len(self.koefisien)):
            hasil_koef[i] += self.koefisien[i]
        for i in range(len(polinomial_lain.koefisien)):
            hasil_koef[i] -= polinomial_lain.koefisien[i]
        return Polinomial(hasil_koef)

    def __str__(self):
        derajat = self.derajat()
        polinomial_str = ""
        for i in range(derajat, -1, -1):
            if self.koefisien[i] != 0:
                if i != derajat:
                    polinomial_str += " + " if self.koefisien[i] > 0 else " - "
                    polinomial_str += str(abs(self.koefisien[i]))
                else:
                    polinomial_str += str(self.koefisien[i])
                if i > 0:
                    polinomial_str += "x"
                if i > 1:
                    polinomial_str += "^" + str(i)
        return polinomial_str


# Contoh penggunaan
polinomial1 = Polinomial([2, -3, 1])  # 2x^2 - 3x + 1
polinomial2 = Polinomial([-1, 4, 2])  # -x^2 + 4x + 2

hasil_penjumlahan = polinomial1.tambah(polinomial2)
hasil_pengurangan = polinomial1.kurang(polinomial2)

print("Polinomial 1:", polinomial1)
print("Polinomial 2:", polinomial2)
print("Hasil Penjumlahan:", hasil_penjumlahan)
print("Hasil Pengurangan:", hasil_pengurangan)
