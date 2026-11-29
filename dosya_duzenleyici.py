import os      
import shutil 

def uzanti_bul(dosya_adi):
    if "." not in dosya_adi:
        return ""
    else:
        parcalar = dosya_adi.split(".")      
        uzanti = "." + parcalar[-1].lower()  
        return uzanti


def hedef_klasor_bul(dosya_adi):
    uzanti = uzanti_bul(dosya_adi)

    gorseller = [".jpg", ".jpeg", ".png", ".gif"]
    belgeler = [".pdf", ".docx", ".txt", ".xlsx"]
    arsivler = [".zip", ".rar", ".7z"]
    kodlar = [".py", ".html", ".css", ".js"]

    if uzanti in gorseller:
        return "Gorseller"
    elif uzanti in belgeler:
        return "Belgeler"
    elif uzanti in arsivler:
        return "Arsivler"
    elif uzanti in kodlar:
        return "Kodlar"
    else:
        return "Diger"


def benzersiz_yol_bul(hedef_klasor, dosya_adi):
    # Dosyanın hedef klasörde alacağı ilk tam adresi oluşturur (Örn: C:\Downloads\Belgeler\odev.pdf)
    yeni_yol = os.path.join(hedef_klasor, dosya_adi)

    # Hedef klasörde bu isimde bir dosya YOKSA çakışma yoktur; bu adresi doğrudan geri döndürür
    if not os.path.exists(yeni_yol):
        return yeni_yol

    # İçeride aynı isimde dosya VARSA, ismin sonuna _1, _2 eklemek için adı ve uzantıyı ayırır
    uzanti = uzanti_bul(dosya_adi)
    if uzanti == "":
        isim = dosya_adi
    else:
        # Uzantı uzunluğu kadar sondan kesip saf dosya adını alır ("odev.pdf" -> "odev")
        isim = dosya_adi[:-len(uzanti)]

    # Boş bir isim bulana kadar 1'den başlayarak sayacı artırıp dener (odev_1.pdf, odev_2.pdf...)
    sayac = 1
    while True:
        yeni_ad = f"{isim}_{sayac}{uzanti}"
        yeni_yol = os.path.join(hedef_klasor, yeni_ad)
        if not os.path.exists(yeni_yol):  # Üretilen yeni isim klasörde yoksa kullanıma uygundur
            return yeni_yol
        sayac += 1


def klasoru_duzenle(klasor_yolu):
    # Kullanıcı olmayan veya hatalı bir yol girdiyse işlemi en baştan durdurur
    if not os.path.exists(klasor_yolu):
        print("Hata: Belirtilen klasör bulunamadı!")
        return

    tasinan_sayisi = 0

    # os.listdir(klasor_yolu) -> Klasörün içindeki tüm dosya ve alt klasör adlarını liste olarak verir
    for oge in os.listdir(klasor_yolu):
        # Klasör yolu ile dosya adını birleştirip tam adres yapar ("C:\Downloads" + "odev.pdf")
        tam_yol = os.path.join(klasor_yolu, oge)

        # Sadece DOSYA olanları işleme alır; içerideki mevcut klasörlere dokunmaz
        if os.path.isfile(tam_yol):
            hedef_adi = hedef_klasor_bul(oge)                         # Hangi klasöre gideceğini bulur ("Belgeler")
            hedef_klasor_yolu = os.path.join(klasor_yolu, hedef_adi)  # Hedef klasörün tam adresini oluşturur

            # Hedef klasör bilgisayarda yoksa oluşturur; zaten varsa hata vermeden geçer
            os.makedirs(hedef_klasor_yolu, exist_ok=True)

            # Aynı isimde dosya varsa üzerine yazmasın diye güvenli hedef adresini alır
            yeni_yol = benzersiz_yol_bul(hedef_klasor_yolu, oge)

            # Dosyayı eski yerinden (tam_yol) alıp yeni klasörüne (yeni_yol) taşır
            shutil.move(tam_yol, yeni_yol)

            # Uzun adresin içinden sadece en sondaki dosya adını kesip alır ("odev_1.pdf" gibi)
            son_dosya_adi = os.path.basename(yeni_yol)
            print(f"Taşındı: {oge} -> {hedef_adi}/{son_dosya_adi}")
            tasinan_sayisi += 1

    print(f"\nİşlem tamam! Toplam {tasinan_sayisi} dosya düzenlendi.")


# Kullanıcıdan yolu alır; baştaki/sondaki boşlukları ve Windows'un eklediği çift tırnakları temizler
girilen_yol = input("Düzenlenecek klasörün yolunu girin: ").strip().strip('"')
klasoru_duzenle(girilen_yol)