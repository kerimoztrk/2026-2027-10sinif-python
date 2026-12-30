# print("hello World") 


"""
haftanın konusu değişken ve sabit tanımlama
""" 



"""
# üç tane çift tırnak arasına yorum satırı çoklu
# satır
# olarak
# yazılır
# diyebilirz
# """

# '''
# Üç tane
# tek tırnak 
# koyarak yazı yazmak
# çoklu sayırı yorum satırı olarak nitelendir
# '''

#Bu 
#
# print(4+5+65+5523+23124)

# sayi= 5 #Bu bir tamsayi (integer) değişken tanımlamasıdır.

# # SAYİ=5
# # Sayi=5

# sayi1= -5.0 #float (ondalıklı sayi) değişken tanımlamasıdır.

# print(type(sayi))
# print(type(sayi1))

#12metin= "metin" şeklinde bir değişken hatalıdır
#değişkenlerin başona herhangi bir sayı gelemez
#değişkenler büyük küçük harf duyarlıdır.
#proogramlama dilindee kullanılan özel karakterler değişken ismlerndirmesinde kullanılamaz.
#değişkenin başına ve ortasına boşluk ifadesi konulamaz.
#ogrenci adi= "ali" şeklinde birb  ifade hatalı değişken isimlendirmesidir.

# metin= "Bu bir metin değişkenidir 1"

# Metin= "Bu da farklı bir değişkendir 2"

# meTin= "Bu da farklı bir değişkendir 3"

# METİN= "Bu da farklı bir değişkendir 4"

# print(Metin)

#doğru isimlendirmeleri örnek olarak yazalım

# telefon= "1234567890"
# print(telefon)

# _bilgisayar= "bilgisayar değişkeni"

# mikrodalga123= "mikrodalga değişkeni"

# camasir-makinesi= "çamaşır makinesi değişkeni"


# #degisken isimlendirme alışkanlıkları

# sise-gecirilmis-et=1 #kebab-case olarak adlandırma. değişken isimlendirmede kelimeler arasına tire işareti konulması

# pazartesiGunuKahvaltisi=1 #camelCase olarak adlandırma. değişken isimlendirmede kelimeler arasına tire işareti konulması

# pazartesi_gunu_kahvaltisi=1 #snake_case olarak adlandırma. değişken isimlendirmede kelimeler arasına tire işareti konulması

# PazartesiGunuKahvaltisi=1 #PascalCase olarak adlandırma. değişken isimlendirmede kelimeler arasına tire işareti konulması

# PAZARTESİGUNUKAHVALTISI=1 #UPPERCASE olarak adlandırma. değişken isimlendirmede kelimeler arasına tire işareti konulması

#for=1234
#if=123132 #bunlar özel karaktrlerlerdir ve değişken isimlendirmede kullanılamazlar

#veri tipleri int, float, str, bool
# yas = 25 # integer (tamsayı) değişken tanımlaması (int)

# sicaklik = 25.1 # float (ondalıklı sayı) değişken tanımlaması (float)

# metinKarakterleri= "Biliyorum sana giden yollar kapalı" # string (metin) değişken tanımlaması (str)

# print(type(yas))
# print(type(sicaklik))
# print(type(metinKarakterleri))

# #menü örneği

# anaMenu= "Urfa kebap"
# tatli= "Baklava"
# icecek= "Ayran"

# print("Günün Menüsü")
# print(f"1- Ana Yemek: {anaMenu}")
# print(f"2- Tatlı: {tatli}")
# print(f"3- İçecek: {icecek}")
# print("Ana menü {} iceriği tatli{} ve içecek {} ile tamamlanmıştır.".format(anaMenu,tatli,icecek))


# a=5
# print(a)

# a = a+5 
# print(a)

# a +=5
# print(a)

# a -=5
# print(a)

# a *=5
# print(a)

# a/=5
# print(a)


# sayi1= 100
# sayi2= 2

# toplam= sayi1 + sayi2
# print("Toplam: ",toplam)

# cikarma= sayi1 - sayi2
# print("Çıkarma: ",cikarma)

# carpma= sayi1 * sayi2
# print("Çarpma: ",carpma)

# bolme= sayi1 / sayi2
# print("Bölme: ",bolme)

#üs alma işlemi için ** operatörü kullanılır

# taban=10
# us=4

# sonuc= taban ** us
# print("Sonuç: ",sonuc)


#negatif ve pozitif sayı işlemleri

# sayi=10

# negatif= -sayi
# pozitif=sayi

# print("negatif sayı: ",negatif)
# print("Pozitif sayı: ",pozitif)


# a=10
# b=5
# c=3

# sonuc=(a+b)*c-b**2
# print("sonuc: ",sonuc)


#ARİTMATİKSEL OPERATÖRLER


# sayi1=int(input("Birinci Sayıyı giriniz:"))
# sayi2=int(input("İkinci sayıyı giriniz:"))

# toplam=sayi1+sayi2
# fark=sayi1-sayi2
# carpim=sayi1*sayi2
# bolum=sayi1/sayi2
# mod=sayi1%sayi2

# print("Toplam: ", toplam)
# print("Fark: ",fark)
# print("Çarpım: ",carpim)
# print("Bölüm: ",bolum)
# print("mod: ",mod) # mod alma işlemi sayi1 in sayi2 ye bölündüğünde kalan değerini verir


#KARŞILAŞTIRMA OPERATÖRLERİ 

#==  # eşit mi
#!=  # eşit değil mi
#>   # büyük mü
#<   # küçük mü
#>=  # büyük eşit mi
#<=  # küçük eşit mi


# not1=70

# print(not1>=50) #true (50dennbüyükoldugu için true döner)

# print(not1==100)#false (100 e eşit olmadığı için false döner)

# print(not1<40)#false (40 dan küçük olmadığı için false döner)


# fiyat=200

# indirim= 150


# print(fiyat>indirim) #true ( fiyat indşiirmden büyük olduguğu için true döner)
# print(fiyat<=indirim) #false (fiyat indirimden küçük eşit olmadığı için false döner)
# print(fiyat!=indirim) #true (fiyat indirimden eşit olmadığı için true döner)


#mantıksal operatörler (and, or, not)

#and operatörü: iki koşulun da doğru olması durumunda true döner. Aksi takdirde false döner.

#or operatörü: iki koşuldan birinin doğru olması durumunda true döner. Aksi takdirde false döner.

#not operatörü: koşulun tersini döner. True ise false, false ise true döner.

# not1=55

# katilim= True

# print(not1>=50 and katilim) #True (not1 50 den büyük ve katılım True olduğu için true döner)
# print(not1<50 and katilim) #False (not1 50 den küçük olduğu için false döner)
# print(not katilimç) #False (katılım True olduğu için false döner)

# ucretsizKargo=True
# indirimYuzde10=False

# print(ucretsizKargo and indirimYuzde10) #False 

# print(ucretsizKargo or indirimYuzde10) #True


# yas=20

# print(yas>18 and yas <65) #true
# print(yas<18 or  yas>65)#false
# print(not(yas>18))  #false


#kimlik operatorleri

#is : iki nesne aynı mı ?
#is not :iki nesne farklı mı  ?


# liste1=[1,2,3]

# liste2=[1,2,3]

# liste3=liste1

# print(liste1 is liste2)

# print(liste1 is liste3)

# print(liste2 is not liste3)


# parola2="Merhaba"
# print(len(parola2)) #len fonksiyonu verinin kaç karakterden oluşugunu verir.
#parola uzunluguna göre işlem yapan program

# parola=input("Parolanız: ")

# toplamUzunluk= len(parola)

# if toplamUzunluk<6:
#     print("Parolanızın en az altı karakter içermesi gerekir")
# else:
#     print("Hoşgeldeniz")


#boya göre yorum  yapana prgram

# boy=int(input("Boyunuzu cm olarak giriniz"))

# if boy<160:
#     print("Boyunuz minyon")
# elif boy<180:
#     print("Boyunuz normal")
# elif boy<200:
#     print("Boyunuz uzunm")
# else:
#     print("Boyunuz çok uzun")



#  Hata Türleri

# 1-SytanxError: Yazım hatalarıdır. 
# Örn: print("Hello World"  # parantez kapatılmadığı için hata 
# verir

# print("Hello World"


# 2-Runtime Error (çalışma zamanı hataları) - 
# programın çalışması sırasında oluşan hatalardı.r 
# Örneğin bir değişkenin tanımlanmadan kullanılması, bir dosyanın
# bulunamamasıgibi durumlar çalışna zAMANI hatasıdır.


# sayi=int("Merhaba")


#MAntısal Hatalar (Logic Errors):

# programın çalışması sırasında oluşan hatalarıdır.
#  Örneğin, bir değişkenin yanlış değer alması, bir döngünün yanlış
# bir şekilde çalışması gibi durumlar mantıksal hatalardır..


# vize= 5
# final =90

# ortalama= (vize+final)/2

# print("ortalama: ", ortalama)


#hatasız versiyon

# dogruOrtalama=(vize * 0.4) +(final * 0.6)

# print("Doğru ortalama : ",dogruOrtalama)



# ZeroDivisionError: Bir sayının sıfıra bölünmesi durumunda 
# oluşan hatadır.


# sayi1= 10
# sayi2=0

# print(sayi1/sayi2)


#1) syntax error(söz dizimi hatası): programın yazım kurallarına
#uymaması durumunda oluşur. örneğin parantezlerin eksik 
# olması, iki nokta üst üste (:) unutulması gibi durumlarda olur.


#2) Value Error( değer hatası):bir fonksiyona yanlış bir değer
#  verilmesi durumunda oluşur. Örneğin bir sayıı string olarak
#vermek gibi durumlar değer hatasıdır.

#Type Error( tip hatası): bir fonksiyona yanlış bir tip verilmesi
#  durumunda oluşur. Örneğin bir sayıyı string olrak vermek gibi
#durumlardır.

#4)NameError (isim hatası): Birdğeişkenin tanımlamadan kullanılması
#  durumunda oluşur.


#5)ZeroDivisionError (sıfıra bölme hatası): Bir sayının sıfıra
#  bölünmesi durumunda oluşur . Bir sayı sıfıra bölünemez.


#koşullu ifadeler (if-elif-else)

#sifre kontrolü

# sifre = input("Lütfen şifreyi giriniz: ") 

# if sifre == "abcd" or sifre=="ABCD":
#     print("Girilen şifre doğrudur. Giriş yapılıyor.")
# else:
#     print("Şifre yanlıştır")


#BASKENT VE ÜLKE EŞLEŞTİRME KONTORLÜ

# baskent=input("Lütfen bir başkent şehri giriniz: ")
# ulke=input("Lütfen bir ulke  giriniz: ")


# if(baskent=="Ankara" and ulke=="Türkiye"):
#     print("veriler doğrı")
# else:
#     print("veriler yanlıştır.")


# sayi tahmini

# sayi=int(input("Bir sayı giriniz: "))

# if sayi==4:
#     print("Sayı doğru tahmin edildi")
# else:
#     print("SAyı yanlış tahmin edildi")



#sınav notu ve ortalama hesabı

# sinav1= float(input("1.sınav notunu giriniz: "))
# sinav2= float(input("2.sınav notunu giriniz: "))
# sinav3= float(input("3.sınav notunu giriniz: "))

# ortalama= (sinav1+sinav2+sinav3)/3


# print("Sınavlarının ortalaması = ",ortalama)


# if(0<ortalama<50):
#     sonuc="sonuc rezalet"
# elif(50<=ortalama<70):
#     sonuc="ortalama"
# elif(70<=ortalama<84):
#     sonuc="Sonuc iyi"
# else:
#     sonuc="Sonuc mükemmel"

# print(sonuc)

#koşullu ifadeler örnekleri 

#restoran Menü secimi


# print("10 A Eğitim Restoranı")
# print()
# print("-----------------------------")
# print("1- Ana Yemek")
# print("2- Çorbalar")
# print("3- Tatlılar")
# print("4- Pizzalar")
# print("5- İçecekler")
# print("-----------------------------")
# print()


# menuSecim=input("Lütfen detayını görüntülemek istediğiniz menü numarasını giriniz: ")


# if menuSecim=="1":
#     print("\n -------------- Ana Yemekler --------------")
#     print("1- Köri Soslu Tavuk")
#     print("2- Tavuklu Pilav")
#     print("3- Kuru Fasulye pilav")
#     print("4- Fırında Somon")
#     print("5- Mantı")
#     print("6- Kremalı Makarna")

# elif menuSecim=="2":
#     print("1- Mercimek Çorbası")
#     print("2- Ezogelin Çorbası")
#     print("3- Kelle Paça Çorbası")
#     print("4- Yoğurt Çorbası")
#     print("5- İşkemce Çorbası")

# elif menuSecim=="3":
#     print("1- Baklava")
#     print("2- Şekerpare")
#     print("3- Künefe")
#     print("4- Tavuk Göğsu")
#     print("5- Kazandibi")

# elif menuSecim=="4":
#     print("1- Karışık Pizza")
#     print("2- Mozeralle Peynirli Pizza")
#     print("3- Ananaslı Pizza")
#     print("4- Çikolatalı Pizza")
#     print("5- Bol Sucuklu Kavurmalı Peynirli Pizza (Super Mix)")

# elif menuSecim=="5":

#     print("1- Ayran")
#     print("2- Kola")
#     print("3- Fanta")
#     print("4- İceTea")
#     print("5- Su")
#     print("6- Çay")
#     print("7- Şalgam")

# else:
#     print("geçersiz giriş")

#iki ürün fiyar karşılaştırma orneği

urun1=float(input("1. ürünün fiyatını giriniz: "))

urun2=float(input("2. ürünün fiyatını giriniz: "))


toplam=urun1+urun2

odenecekTutar= toplam


if toplam>=1000:
    indirim=urun2*25/100
    odenecekTutar -= indirim

print("Ödemeniz Gereken Ücret=",odenecekTutar," TL")