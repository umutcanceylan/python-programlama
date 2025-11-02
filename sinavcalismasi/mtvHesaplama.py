#otomobilse 1-3 yaşında ise 1000, 4-7 yaşında ise 800, 7 den büyükse 500
#motorsiklet ise 1-3 yaşında ise 500, 4-7 yaşında ise 400, 7 den büyükse 300

aracTuru = input("Araç türünü giriniz: (Otomobil veya Motosiklet)")
aracYasi = int(input("Araç yaşı?"))

if (aracTuru=="Otomobil"):
    if(aracYasi>=1 and aracYasi<=3):
    
        print("Aracınızdan 1000 TL MTV alınacak!")

    elif(aracYasi>=4 and aracYasi<=7):
        print("Aracınızdan 800 TL MTV alınacak.")
    
    else: 
        print("Aracınız 7'den büyük olduğu için 500 TL MTV alınacak.")


if(aracTuru=="Motosiklet"):
    if(aracYasi>=1 and aracYasi<=3):
        print("Motosikletinizden 500 TL MTV alınacak.")
    elif(aracYasi>=4 and aracYasi<=7):
        print("Motosikletinizden 400 TL MTV alınacak.")
    else:
        print("Motosikletinizden 400 TL MTV alınacak.")