import random

karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"

uzunluk = int(input("Şifre uzunluğunu girin: "))

sifre = ""

for i in range(uzunluk):
        sifre += random.choice(karakterler)
        print("Oluşturulan şifre: " + sifre)
