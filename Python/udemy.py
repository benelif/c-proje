not1=float(input("birinci notu giriniz:"))
not2=float(input("ikinci notu giriniz:"))
not3=float(input("ücüncü notu giriniz:"))

ortalama=(not1 + not2 + not3)/3  

yuvarlanmis_ortalama=round(ortalama, 1)

print(f"ortalama: {yuvarlanmis_ortalama}")