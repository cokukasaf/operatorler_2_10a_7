import random

operatorler=("+","-","*","/","//","**")

operator=random.sample(operatorler,3)
soru=str(random.randint(1,10)),operator[0],str(random.randint(1,10)),operator[1],str(random.randint(1,10))

ayirici=""

soru=ayirici.join(soru)

print(soru)

print(type(soru))
print(soru)
cevap=int(input("cevabınızı giriniz"))
sonuc=eval(soru)
print(soru)

if sonuc==cevap:
    print("tebrikler doğru cevap")
else: (f"yanlış cevap , doğru cevap {sonuc} olacaktı.")