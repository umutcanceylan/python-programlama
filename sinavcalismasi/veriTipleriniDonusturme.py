#Veri tiplerini dönüştürme:

a = '10'
b = '20'
print (a+b)  #Yazıyı yan yana yazar, toplama yapmaz.
print (int(a)+ int(b)) #Toplama fonksiyonu çalışır.

#Kullanıcı tarafından girilsin?
sayi1 = int(input("1. Sayıyı giriniz:"))
sayi2 = int(input("2. Sayıyı giriniz:"))
print ("Sayılarınızın toplamı:", sayi1+sayi2, "'dur")