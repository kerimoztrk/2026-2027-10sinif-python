#Bu haftanın konusu değişken ve sabit tanımlama 


"""
Üç tane çift tırnak a rasına yorum sayırı coklu yorum satırı olarak yazılır
adadasasd
asdasdasd
"""

'''
3 tane tek tırnak arasına yorum sayırı coklu yorum satırı olarak yazılır
'''

# print("Hello World") #Bu satırın sonuna yorum eklenebilir
# print("Hello World")


# sayi= 5  # bu bir tamsayı (integer) değişkenidir.
# Sayi=1233

# print(sayi) # değişkenin değeri ekrana yazdırılır.

# sayi3= 5.0 # bu bir ondalıklı sayı (float) değişkenidir.

# ogrenci_no=1111
# ogrenciNo= 1111112312


# print(type(sayi))
# print(type(sayi3))


"""
12metin="metin" şeklinde bir değişken hatalı isimlendirilmiştir.
değişkenlerin başına herhangi bir sayi gelemez
degiskenler büyük küçük harf duyarlıdır. sayi=5 ile Sayi=5 aynı ifade değildir
programlama dilinde kullanılan özel karakterler kullanılamaz örneğin for class while if switch-case gibi ifadeler
değişkenin başına ve ortasına boşluk ifadesi konulamaz
ogrenci adi ="ali" şeklinde bir ifade hatalı değişken isimlendirmesidir.
"""


# metin = "Bu bir metin değişkenidir 1"
# Metin = "Bu da farklı bir değişkendir 2 "
# meTin = "Bu da farklı bir değişkendir 3"
# METİN= "Bu da farklı bir değişkendir 4 "

# print(METİN)


# #doğru isimlendirmeleri örnek olarak yazalım


# telefon="1234567890"

# _bilgisayar="bilgisayar değişkeni"

# mikrodalga123= "mikrodalga değişkeni"

# camasir-makinesi="çamaşır makinesi değişkeni"


#değişken isimlendirme alışkanları vardır

# sise-gecirilmis-et= 1  #kebap-case olarak adlandırılır. değişken isimlendirmede kelimeler arasına tire işareti konulmaz
# pazartesiGunuKahvaltisi= 1 #camelCase olarak adlandırılır. değişken isimlendirmede kelimeler arasına boşluk konulmaz ve kelimelerin ilk harfi büyük yazılır
# pazartesi_gunu_kahvaltisi= 1 #snake_case olarak adlandırılır. değişken isimlendirmede kelimeler arasına alt çizgi konulur
# Pazartesi_Gunu_Kahvaltisi= 1 #PascalCase olarak adlandırılır. değişken isimlendirmede kelimeler arasına boşluk konulmaz ve kelimelerin ilk harfi büyük yazılır
# PAZARTESİGUNUKAHVALTISI= 1 #UPPERCASE olarak adlandırılır. değişken isimlendirmede kelimeler arasına boşluk konulmaz ve kelimelerin tamamı büyük yazılır
# intOgrenciNumarası= 1 #HungarianCase olarak adlandırılır. değişken isimlendirmede kelimeler arasına boşluk konulmaz ve kelimelerin ilk harfi küçük yazılır ve değişkenin başına değişkenin tipini belirten bir ifade eklenir

# for =1234
# if=1234   # bunlar özel karakterler oldugu için bu isimle değişken tanımlanamaz
# None =1234


# yas = 25 #int veri tipindedir. sayısal veri türlerini ifade  eder

# sicaklık = 35.4 #float veri tipindedir. sayısal veri türlerini ifade  eder

# metin ="Bu bir metin değişkenidir" #str (string) veri tipindedir. metinsel veri türlerini ifade  eder

# pi= 3.14 # const (sabit) veri tipindedir. sayısal veri türlerini ifade  eder. pi sayısı matematikte sabit bir sayıdır ve değiştirilemez.

# print(type(yas))
# print(type(sicaklık))
# print(type(metin))
# print(type(pi))

#menu örneği

# ana_yemek= "Adana Kebap"
# tatli="sutlac"
# icecek="ayran"

# print("Günün MEnüsü")
# print(f"1- Ana Yemek: {ana_yemek}")
# print(f"2- Tatlı: {tatli}")
# print(f"3- İçecek: {icecek}")

#kullanıcıdan yaş alıp 5 sene sonrasını hesaplama
# yas2=input("Yaşınızı giriniz")
# yas2_int=int(yas2)
# print("5 sene sonraki yaşı: ",yas2_int+5)



# a=5
# print(a)

# a= a+5

# print(a)

# a +=5

# print(a)


# a -=5

# print(a)


# a *=5 

# print(a)

# a /=5
# print(a)


#Aritmatiksel operatörler (-,+,*,%,/)


# sayi1=10
# sayi2=5

# toplam=sayi1+sayi2
# cikarma= sayi1-sayi2
# carpma= sayi1*sayi2
# bolme= sayi1/sayi2


# print("Toplam: ",toplam)
# print("Çıkarma: ",cikarma)
# print("Çarpma: ",carpma)
# print("Bölme: ",bolme)
# print("Mod: ",sayi1%sayi2) #mod alma işlemi sayi1 sayi2 ye bölündüğünde kalan sayıyı verir

# matematik= int(input("Bir matematik notu giriniz:"))
# fizik= int(input("Bir fizik notu giriniz: "))
# yazilim= int(input("Bir yazılım notu giriniz: "))

# ortalama= (matematik+fizik+yazilim)/3
# print("Ortalama: ",ortalama)


#üs alma işlemei

# taban=10
# us=2

# sonuc= taban**us
# print("Sonuç: ",sonuc)

#negatif ve poozitif sayi işlemleri

# sayi=10

# negatif=-sayi

# pozitif=sayi

# print("Negatif değer:",negatif)
# print("Pozitif değer:",pozitif)


# a=10
# b=5
# c=3

# sonuc= (a+b)*c-b**2/c
# print("sonuc:",sonuc)



# sayi1=int(input("Birinci Sayiyi giriniz:"))
# sayi2=int(input("İkinci Sayiyi giriniz:"))

# toplam=sayi1+sayi2
# fark= sayi1-sayi2
# carpim=sayi1*sayi2
# bolum=sayi1/sayi2
# mod=sayi1%sayi2

# print("Toplam:",toplam)
# print("Fark:",fark)
# print("Çarpım:",carpim)
# print("Bolüm:",bolum)
# print("Mod:",mod)

#karşılaştırma operatörleri (==,!=,>,<,>=,<=)

#==  # eşit mi
#!=  # eşit değil mi
#>   # büyük mü
#<   # küçük mü
#>=  # büyük eşit mi
#<=  # küçük eşit mi


# not1=70
# print(not1>=50) #true (50 den büyükolduğu için true döner)
# print(not1==100) #false (100 e eşit olmadığı için false döner)
# print(not1<40) #false (40 dan küçük olmadığı için false döner)

# fiyat=200
# indirim=150

# print(fiyat>indirim)#true (fiyat indirimden büyük olduğu için true döner)
# print(fiyat<=indirim)#false (fiyat indirimden küçük eşit olmadığı için false döner)
# print(fiyat!=indirim)#true (fiyat indirimden eşit olmadığı için true döner

#mantıksal operatörler (and, or, not)

#and  # ve her iki koşul doğru ise true döner
#or   # veya her iki koşuldan biri doğru ise true döner
#not  # değil (koşulun tersini döner)


not1=55
katilim= True
print(not1>=50 and katilim) #True (not1 50 den büyük ve katılım True olduğu için true döner)
print(not1<50 and  katilim) #False (not1 50 den küçük olduğu için false döner)
print(not katilim)#False (katılım True olduğu için false döner)