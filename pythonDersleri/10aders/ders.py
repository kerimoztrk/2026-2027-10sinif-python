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


# not1=55
# katilim= True
# print(not1>=50 and katilim) #True (not1 50 den büyük ve katılım True olduğu için true döner)
# print(not1<50 and  katilim) #False (not1 50 den küçük olduğu için false döner)
# print(not katilim)#False (katılım True olduğu için false döner)

# ucretsizKargo=True
# indirimYuzde10=False

# print(ucretsizKargo and indirimYuzde10) #False 

# print(ucretsizKargo or indirimYuzde10) #True

# print(not ucretsizKargo) #false


# yas=20

# print(yas>18 and yas <65) #true
# print(yas<18 or  yas>65)#false
# print(not(yas>18))  #false



#kimlik operatörleri //iki nesnesin aynı olup olmadığını kontrol etme amacı vardır

#is : iki nesne aynı mı 
#is not : iki nesne farklı mı ?


# liste1= [1,2,3]
# liste2= [1,2,3]
# liste3=liste1

# print(liste1 is liste2)
# print(liste1 is liste3)
# print(liste2 is not liste3)


# isim1="Ali"
# isim2="Ali"
# isim3="Veli"
# sayi1=1
# sayi2=1

# print(isim1 is isim2) #True (Stringler optimize edilmiştir)
# print(isim1 is isim3) #False(farklı içerik)
# print(isim1 is not isim3) #True
# print(sayi1 is sayi2) #True Pythonda aynı küçük sayılar için bellek paylaşımı yapılır.



# parola uzunluğuna göre işlem yapan program

# parola= input("Parolanız:")

# toplamUzunluk=len(parola)

# if toplamUzunluk<6:
#     print("Parolanızın een az altı karakter içermesi gerekir")
# else:
#     print("Hoşgeldiniz")


#boya göre yorum yapan program

# boy=int(input("Boyunuzu cm olarak giriniz: "))

# if boy<160:
#     print("Boyunuz minyon")

# elif boy<180:
#     print("Boyunuz normal")

# elif boy<200:
#     print("Boyunuz Uzun")

# else:
#     print("boyunuz çok uzun")




# HATA TÜRLERİ (Söz dizimi hatası, çalışma zamanı hatası, mantıksal hata,istisna (exception)))


#söz dizimi hatası (syntax error) : programın yazım kurallarına uymaması durumunda oluşur. Örneğin, parantezlerin eksik olması, iki nokta üst üste (:) unutulması gibi durumlar söz dizimi hatasıdır.

#print("Merhaba dünya"       bu halde olması söz dizimi hatasıdır. parantez kapatılmadığı için hata verir.
    


#çalışma zamanı hatası (runtime error) : programın çalışması sırasında oluşan hatalardır. Örneğin, bir değişkenin tanımlanmadan kullanılması, bir dosyanın bulunamaması gibi durumlar çalışma zamanı hatasıdır.

#sayi=int("merhaba")


#mantıksal hata (logical error) : programın çalışması sırasında oluşan hatalardır. Örneğin, bir değişkenin yanlış bir değer alması, bir döngünün yanlış bir şekilde çalışması gibi durumlar mantıksal hatadır.

# vize=40
# final=60

# ortalama=(vize+final)/2
# print("Ortalama:", ortalama)

#bu kodda formul aslında doğru fakat vize ve final 
# notlarının ağırlıkları farklı olduğu için ortalama 
# yanlış hesaplanmıştır. Mantıksal hata oluşmuştur.
# vize notu 0.4 final notu 0.6 ağırlığında olmalıdır.


#4. ististna Exception hataları

# sayi1=10

# sayi2= 0

# print(sayi1/sayi2)


#hata türleri tablosu

# 1) syntaxError (söz dizimi hatası) : programın yazım 
# kurallarına uymaması durumunda oluşur. Örneğin, parantezlerin 
# eksik olması, iki nokta üst üste (:) unutulması gibi durumlar 
# söz dizimi hatasıdır.



# 2) valueError (değer hatası) : bir fonksiyona yanlış bir değer
#  verilmesi durumunda oluşur. Örneğin, bir sayıyı string olarak 
# vermek gibi durumlar değer hatasıdır.


# 3)TypeError (tip hatası) : bir fonksiyona yanlış bir tip 
# verilmesi durumunda oluşur. Örneğin, bir sayıyı string olarak
#  vermek gibi durumlar tip hatasıdır.


# 4)NameError (isim hatası) : bir değişkenin tanımlanmadan 
# kullanılması durumunda oluşur. Örneğin, bir değişkenin 
# tanımlanmadan kullanılması gibi durumlar isim hatasıdır.


# 5)zeroDivisionError (sıfıra bölme hatası) : bir sayının sıfıra 
# bölünmesi durumunda oluşur. Örneğin, bir sayıyı sıfıra bölmek 
# gibi durumlar sıfıra bölme hatasıdır.


#Koşullu ifadeler (if /  Else )


#sifre kontrolu

# sifre=input("lütfen şifreyi giriniz: ")

# if sifre == "abcd" or sifre =="ABCD":
#     print("Girilen şifre doğrudur.Giriş yapılıyuorr" )
# else:
#     print("şifre  yanlıştır.")


#başkent ve ülke tahmini ( Türkiye için)

# baskent=input("Bir şehir giriniz: ")

# ulke= input("Ulke giriniz: ")


# if baskent =="Ankara" and ulke=="Türkiye":
#     print("Doğru cevap")

# else:print("Yanlıştır.")


#SAYİ TAHMİN Kodu

# sayi= int(input("Bir sayı giriniz: "))


# if sayi == 7:
#     print("emirhanın tuttugu sayıyı doğru tahmin ettin")
# elif sayi==9:
#     print("ibrahimin tuttgu sayıyı dpru tahmin ettin")

# else:
#     print("Yanlış tahmin ettin")



#sınav notları ve ortalama hesaplamaa

# sinav1= float(input("1.sınav notunu giriniz: "))
# sinav2= float(input("2.sınav notunu giriniz: "))
# sinav3= float(input("3.sınav notunu giriniz: "))

# ortalama= (sinav1+sinav2+sinav3)/3

# print("Sınavların ortalamaları:  ", ortalama)

# print(" ")

# if 0<ortalama<50:
#     sonuc="Sonuç Rezalet"
# elif 50<= ortalama <70:
#     sonuc="Sonuç Ortalama"
# elif 70<= ortalama<=84:
#     sonuc="Sonuc iyi"
# else:
#     sonuc="Sonuc Mükkemmel"

# print(sonuc)


#koşullu ifadeler
#restoran menü seçimi



# print("10 a Eğitim Restoranı")
# print()
# print("-----------------------")
# print("1- Ana Yemek")
# print("2- Çorbalar")
# print("3- Tatlılar")
# print("4- Pizzalar")
# print("5- İçecekler")
# print("-----------------------")
# print()

# menuSecim=input("Lütfen Detayını Görmek istediğiniz Menü Numarasını Giriniz")


# if menuSecim == "1":
#     print("\n------------- Ana Yemekler -------------")
#     print("1- Köri Soslu Tavuk")
#     print("2- Tavuk Pilav")
#     print("3- Fasulye Pilav")
#     print("4- Fırında Somon")
#     print("5- Patlıcan Musakka")

# elif menuSecim =="2":
#     print("1- Mercimek Çorbası")
#     print("2- Ezogelin Çorbası")
#     print("3- İşkembe Çorbası")
#     print("4- Şehriye Çorbası")
#     print("5- Yoğurt Çorbası")

# elif menuSecim =="3":
#         print("1- Baklava")
#         print("2- Şekerpare")
#         print("3- Sütlac")
#         print("4- Kazandibi")
#         print("5- Tavuk Göğsu ")


# elif menuSecim =="4":
#         print("1- Margarita")
#         print("2- Karışık")
#         print("3- Sucuklu")
#         print("4- Tavuklu ")
#         print("5- Ananaslı ")

# elif menuSecim =="5":
#         print("1- Kola Zero")
#         print("2- Ayran")
#         print("3- Fanta")
#         print("4- Sprite")
#         print("5- Su ")
#         print("6 Redbull")


#iki ürün fiyat hesaplama


urun1= float(input("1.ürünün fiyatını giriniz:"))
urun2= float(input("2.urun fiyatını giriniz: "))

toplam=urun1+urun2

odenecekTutar=toplam

if toplam>=200:
    indirim=urun2*25/100
    odenecekTutar -=indirim

print("Ödemeniz gereken ücret =",odenecekTutar," TL")
