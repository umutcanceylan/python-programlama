#Verilen sayının tek veya çift olduğunu bulma
#Formül: Sayının modu alınır, sonuç 0 çıkarsa çift, 1 çıkarsa tek sayıdır.

sayi = int(input("Sayıyı giriniz:"))
if(sayi%2==0):
    print("Sayı çifttir", sayi)

else:
    print("Sayı tektir", sayi)