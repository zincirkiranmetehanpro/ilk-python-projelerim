puan = 74
if puan >= 85:#if burada eğerk anlamı katar. Eğer puan >= 85 ise
    print("Notun: A")#Terminale "Notun: A" yazdir.
elif 85 > puan >= 70:#elif eğerki puanin üsteki değilde buysa anlamı katar.İstediğin kadar elif kullanabilirsin.
    print("Notun: B")
elif 70 > puan >= 50:#yine ayni anlam elif üstteki değilde bu ise demektir.İstediğin kadar elif kullanabilirsin unutma!!
    print("Notun: C")
else:#else, yukarıdakilerden hiçbiri değilse kullanilir. son olarak bu kullanılır her zaman.
    print("Notun: C")#Yukarıdakilerden hiçbiri değilse "Notun: C"

print("\t-hepiniz seçmelere hoşgeldiniz".upper())
print("\t-seçmelere katilma şartlari şunlardir:\n\t-kural 1: boyunuz 170 ile 180 arasinda olmalidir.\n\t-kural 2: kilonuz 70 ile 80 arasinda olmalidir.".upper())
print("\t-kural 3: doğum yiliniz 2011 ile 2013 arasinda olmalidir.\n\t-kural 4: Notunuz 50den yukari olmalidir".upper())
print(80 * "-")
uygun_doğum_yillari = [2011,2012,2013]
uygun_boy_araliği = range(170,180)
uygun_kilo_araliği = range(70,80)
boy = 175
kilo = 69
doğum_yili = 2013
aldiği_not = 56
if aldiği_not >= 50:
    print("\t-Aldiğin Not: C, birde fiziksel özelliklerine bakalim".upper())
    if boy in uygun_boy_araliği and kilo in uygun_kilo_araliği and doğum_yili in uygun_doğum_yillari:
         print("\t-Seçmeye katilmaya hak kazandiniz".upper())
    elif boy in uygun_boy_araliği and 60 <= kilo <= 70 and doğum_yili in uygun_doğum_yillari:
         print("\t-seçmelere katilmaya hak kazandiniz fakat takima alinmada performansizin göz önüne alinacak".upper())
    else:
         print("\t-We're sorry, we can't work with you.".title())