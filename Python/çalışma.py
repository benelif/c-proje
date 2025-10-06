"""
sayi= int(input("lütfen bir tam sayi giriniz:"))

if sayi % 2 == 231 and sayi>20 :
   print("GİRDİGİNİZ SAYİ 20DEN BÜYÜK TEK BİR SAYİDİR.")
else:
   print("SAYİ İSTEDİGİNİZ KRİTERLERİ KARSİLAMİYOR.")   
"""

########################################################################


"""
#list örnek
sinav=[20, 30, 40]
ortalama= (sinav[0] + sinav[1]+  sinav[2] )/3
print(ortalama)

"""

##########################################################################



"""
baslangic=int(input("tamsayi giriniz."))
bitis=int(input("tamsayi giriniz."))

toplam=0
for sayi in range(baslangic,bitis):
    if sayi % 2 !=0:
        print(sayi)
        toplam=toplam + sayi

print("Tek sayilarin toplamı:", toplam)    

""" 

################################################################################################################



"""
isimler = ["Ali", "Ece", "Kaan", "Mete", "Batu", "Veli", "Ayşe"]
numaralar  = [145, 178, 164, 175, 185, 180, 134]

max_numara=0
max_ögrenci=""

for i in range(len(numaralar)):
    if numaralar[i]> max_numara:
       max_numara=numaralar[i]
       max_ögrenci=isimler[i]
print("en yüksek öğrenci numarasi:",max_numara, "notun sahibi öğrenci:", max_ögrenci)       



min_numara=10**3
min_ögrenci="" 

for j in range(len(numaralar)):
    if numaralar[j]< min_numara:
        min_numara=numaralar[j]
        min_ögrenci=isimler[j]
print("en düşük notu giriniz:", min_numara, "nota sahip ögrenci:", min_ögrenci )      

"""


###############################################################################################################

"""
cümle=input("LÜTFEN BİR CÜMLE GİRİNİZ:")
cümle=cümle.upper()
kelimeler=cümle.split()
kelimeler.reverse 
yeni_cümle=" ".join(kelimeler)
print(yeni_cümle)

"""
#####################################################################################################################

"""
cümle=input("Lütfen bir cümle giriniz:")
harf=input("Lütfen bir harf giriniz:")
harf=harf.lower()
kelimeler=cümle.split()
sayac=0
for kelime in kelimeler:
    if harf in kelime.lower():
        sayac= sayac+1 
print(sayac)        

"""
##########################################################################################################################

"""
import random

sicaklik_degerleri=[]
for i in range(7):
    rastgele_sicaklik=random.randint(1,35)
    sicaklik_degerleri.append(rastgele_sicaklik)

print(sicaklik_degerleri)
toplam=0
for deger in sicaklik_degerleri:
    toplam+=deger 

ortalama_sicaklik=toplam/len(sicaklik_degerleri)
print(ortalama_sicaklik)

"""


###########################################################################################################################3
"""
def cikar(x,y):
    return x-y

print(cikar(12,3))

def böl(x,y):
    if y==0:
        print("Bölme islemi yapilamaz.")
    else:
        return x/y
    
print(böl(9,9))

"""

###############################################################################################################################
"""
def agirlikli_ortalama_hesapla(mt1,mt2,f):
    ortalama = (mt1 * 0.20) + (mt2 * 0.35) + (f * 0.45)
    print("ortalama:", ortalama)
    if ortalama<50 or f<20:
        print("Bütünlemeye kaldiniz.")
    else:
        print("Gectiniz.")

agirlikli_ortalama_hesapla(50,70,90)

"""

###################################################################################################################################

"""
def cift_sayilari_döndür(sayilar):
    return [x for x in sayilar if x%2==0]
 
sayilar=[1,2,3,4,5,6,7,8,9,10]
sonuc=cift_sayilari_döndür(sayilar)
print(sonuc)

"""

######################################################################################################################################


def kar_filtrele(kelimeler):
        sonuc=[]
        for kelime in kelimeler:
                if "kar" in kelime:
                        sonuc.append(kelime)

        return sonuc
kelimeler=["karpuz","elma","kardan adam","kayak","kar yagisi","günesli hava"]
print (kar_filtrele(kelimeler))