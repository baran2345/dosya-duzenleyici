import os
import shutil


def uzanti_bul(dosya_adi):
    if "." not in dosya_adi:
        return ""
    else:
        parcalar = dosya_adi.split(".")
        uzanti = "." + parcalar[-1].lower()
        return uzanti


def atlanacak_mi(dosya_adi):
    sistem_dosyalari = ["desktop.ini", "thumbs.db", ".ds_store"]
    gecici_uzantilar = [".crdownload", ".part", ".tmp", ".download", ".opdownload"]

    if dosya_adi.lower() in sistem_dosyalari:
        return True

    if dosya_adi.startswith("~$"):
        return True

    if uzanti_bul(dosya_adi) in gecici_uzantilar:
        return True

    return False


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
    yeni_yol = os.path.join(hedef_klasor, dosya_adi)

    if not os.path.exists(yeni_yol):
        return yeni_yol

    uzanti = uzanti_bul(dosya_adi)
    if uzanti == "":
        isim = dosya_adi
    else:
        isim = dosya_adi[:-len(uzanti)]

    sayac = 1
    while True:
        yeni_ad = f"{isim}_{sayac}{uzanti}"
        yeni_yol = os.path.join(hedef_klasor, yeni_ad)
        if not os.path.exists(yeni_yol):
            return yeni_yol
        sayac += 1


def klasoru_duzenle(klasor_yolu):
    if not os.path.exists(klasor_yolu):
        print("Hata: Belirtilen klasör bulunamadı!")
        return

    tasinan_sayisi = 0

    for oge in os.listdir(klasor_yolu):
        tam_yol = os.path.join(klasor_yolu, oge)

        if os.path.isfile(tam_yol):
            if atlanacak_mi(oge):
                continue

            hedef_adi = hedef_klasor_bul(oge)
            hedef_klasor_yolu = os.path.join(klasor_yolu, hedef_adi)

            os.makedirs(hedef_klasor_yolu, exist_ok=True)

            yeni_yol = benzersiz_yol_bul(hedef_klasor_yolu, oge)

            shutil.move(tam_yol, yeni_yol)

            son_dosya_adi = os.path.basename(yeni_yol)
            print(f"Taşındı: {oge} -> {hedef_adi}/{son_dosya_adi}")
            tasinan_sayisi += 1

    print(f"\nİşlem tamam! Toplam {tasinan_sayisi} dosya düzenlendi.")


girilen_yol = input("Düzenlenecek klasörün yolunu girin: ").strip().strip('"')
klasoru_duzenle(girilen_yol)
