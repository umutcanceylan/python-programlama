#Format parametresi
a=2
b=3
c=5

print(a,b,c, "Sayılarının toplamı:",  a+b+c," 'dur")

print ("{}{}{} sayılarının toplamı {}dir." .format(a,b,c,a+b+c))

vize=int(input("Vize notunuzu girin:"))
final=int(input("Final notunu girin:"))
print("1.Sınav notunuz:{} 2. Sınav notunuz:{} Sonucunuz:{}".format(vize,final, vize+final))