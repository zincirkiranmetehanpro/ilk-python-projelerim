list = [1,2,3,1,2,3,1,3,3,23,2,3,5,645,65,46,4,6,45,645,6,456,45,]#burada bir liste oluşturduk
for integer in list:#burada for döngüsünü kullanarak listenin içindeki integerları sırasıyla döndürdük
    print(integer)#print fonksiyonu ile terminale yazdırdık,kodu çalıştırdık.

doctorlar = ["Max:","Alex:","Mahmut:"]#bir değişken oluşturduk ve içine stajyer isimleri atadık
notlari = ["1. Test: A","2. Test: B","3. Test: A"]#stajyerlerin aldıkları notları kurguladık ve notlari isimli başka bir değişkene atadık.
for stajer in doctorlar:#for döngüsü ile doctorlar değişkeninin içindeki stajyerleri sırasıyla ekrana yazdırdık.
    for notlar in notlari:#for döngüsü içinde bir daha for döngüsü kullanarak direkt bir kişiye 3 notuda girdik bu bunu tüm elemanlar için tekrarlattık.
        print(stajer,notlar)#print fonksiyonunu kullanarak kodumuzu çalıştırdık.
puan = range(85)#burada range kullanarak aralık belirledik
for x in puan:# tekrardan for döngüsü ile puan değişkeninin içindeki elemanları tekrarlayacagız
    if x % 5 == 0:#bilgisayara koşul sunduk x bizim belirlediğimiz integerdı dedikki; x'in 5'E bölümünden sonuç 0 çıkıyorsa yani tam bölünüyorsa
        continue# continue, yukarıdaki koşul sağlanıyorsa atlaşağıdakileri pas geç ve döngünün en başından devam et demenin yoludur.
    if x % 2 != 0:#bilgisayara tekrardan bir koşul sunduk
        continue#koşul sağlanıyorsa bunu atla dedik
    if x == 78:# eğer x 78e eşitlenirse 
        break# break diyerek bitir, dur diyoruz
    print(x)#print fonksiyonu ile kodu çalıştırıyoruz.
i = 1 # bir değişken oluşturduk ve buna 1 değerini atadık.
while True:#sonsuz bir döngü açtık bu sonsuza kadar gidecek bizim koydugumuz koşullar olmazsa
    if i % 2 == 0:#burada i tam sayı çıkarsa if koşulu çalışır ve
        i += 1#i ye 1 eklenir
        continue# koşul çalışırsa en başa döner ve bu kodların hiçbirini umursamaz. en başa döndüğünde artık 3 olmuştu.direkt en basa döndü 3ten devam etti ve
    print(i)
    i += 1# 3e 1 ekledi böylece döngümüz devam edebildi aksi taktirde sadece 1 yaacaktıı terminale
    if i == 1000:# i 1000'e eşit olana kadar devam et diyoruz
        break#i 1000'e eşit olduğunda döngüyü sonlandır diyoruz.