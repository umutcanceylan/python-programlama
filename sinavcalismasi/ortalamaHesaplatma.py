#Not ortalaması hesaplatma, if-else ile geçti veya kaldı

vize = int(input("Vize notunuzu girin:"))
final= int(input("Final notunuzu girin:"))
ortalama = (vize*0.4+final*0.6)
print("Ortalamanız:", ortalama) 
if(ortalama>=60 and final>=60 and final<=100):
    print("Dersten geçtiniz, notunuz:", ortalama)
    
elif(ortalama<60):
    print("Dersten kaldınız, notunuz:",ortalama)
elif(ortalama>=60 and final<=60):
    print("Final notunuzun", final, "olması sebebiyle dersten kaldınız!!", "Ortalamanız:", ortalama)

elif(ortalama>=100):
    print("Ortalama 100'den küçük olmalı.")
   