import random
sayi=random.randint(1,100)
print(sayi)
while True:
    tahmin=int(input("sayiyi tahmin edin"))
    if tahmin>sayi:
        print("sayıyı küçültün")
    elif tahmin<sayi:
        print("sayıyı büyültün")
    elif tahmin==sayi:
        print("sayı eşittir")
    break
