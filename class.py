class PersegiPanjang:
    def __init__(self, panjang, lebar):
        self.panjang = panjang
        self.lebar = lebar

    def Keliling(self):
        return 2 * (self.panjang + self.lebar)
    
    def Luas(self):
        return self.panjang * self.lebar
    
    def __str__(self):
        return f"Persegi panjang, panjang {self.panjang} cm, dan lebar {self.lebar} cm"
    
try:
    panjang_input = int(input("Masukkan Panjang (cm): "))
    lebar_input = int(input("Masukkan Lebar (cm): "))

    pp = PersegiPanjang(panjang_input, lebar_input)
    print("Keliling:", pp.Keliling(), "cm")
    print("Luas:", pp.Luas(), "cm^2")

except ValueError:
    print("Input harus berupa angka.")
