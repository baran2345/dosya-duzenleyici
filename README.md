# 📂 Otomatik Dosya Düzenleyici (File Organizer)

Karışık klasörlerdeki (özellikle `İndirilenler` / `Downloads`) dosyaları uzantılarına göre analiz edip kategori klasörlerine ayıran ve istenildiğinde tek işlemle eski haline döndürebilen Python tabanlı bir komut satırı aracıdır.

## ✨ Özellikler

* **Otomatik Kategorizasyon:** Dosya uzantılarını büyük/küçük harf duyarlılığı olmadan algılar ve ilgili klasörlere taşır.
* **Tek Adımda Geri Al (Undo):** Düzenlenen klasördeki dosyaları kategori klasörlerinden çıkarıp tekrar ana dizine toplar ve boşalan kategori klasörlerini temizler.
* **Akıllı Güvenlik Filtresi:** `desktop.ini`, `thumbs.db`, `.DS_Store` gibi sistem dosyalarını, açık Office belgelerinin geçici kilit dosyalarını (`~$`) ve tarayıcıda devam eden yarım indirmeleri (`.crdownload`, `.part`, `.tmp`) pas geçer.
* **Veri Kaybı Koruması (Çakışma Önleme):** Hedef konumda aynı isimde bir dosya varsa üzerine yazmaz; dosya adının sonuna `_1`, `_2` ekleyerek güvenli şekilde taşır.
* **Sıfır Harici Bağımlılık:** Yalnızca Python'ın yerleşik `os` ve `shutil` kütüphanelerini kullanır; ek paket kurulumu gerektirmez.

## 🗂️ Desteklenen Kategoriler

| Hedef Klasör | Desteklenen Uzantılar |
| :--- | :--- |
| **Gorseller** | `.jpg`, `.jpeg`, `.png`, `.gif` |
| **Belgeler** | `.pdf`, `.docx`, `.txt`, `.xlsx` |
| **Arsivler** | `.zip`, `.rar`, `.7z` |
| **Kodlar** | `.py`, `.html`, `.css`, `.js` |
| **Diger** | Listede yer almayan diğer tüm uzantılar ve uzantısız dosyalar |

## 🚀 Kurulum ve Kullanım

1. Bilgisayarınızda **Python 3** yüklü olduğundan emin olun.
2. Bu repoyu bilgisayarınıza indirin veya klonlayın:
   ```bash
   git clone [https://github.com/kullanici-adin/dosya-duzenleyici.git](https://github.com/kullanici-adin/dosya-duzenleyici.git)
   cd dosya-duzenleyici
   ```
3. Programı çalıştırın:
   ```bash
   python duzenleyici.py
   ```
4. Açılan menüden yapmak istediğiniz işlemi (`1` veya `2`) seçin ve düzenlenecek klasörün tam yolunu yapıştırıp **Enter** tuşuna basın.

## 💻 Örnek Kullanım

**Klasör Düzenleme (Seçenek 1):**
```text
1 - Klasörü Düzenle
2 - Düzenlemeyi Geri Al
Yapmak istediğiniz işlemi seçin (1 veya 2): 1
Klasör yolunu girin: "C:\Users\Baran\Downloads"
Taşındı: ders_notlari.pdf -> Belgeler/ders_notlari.pdf
Taşındı: tatil.JPG -> Gorseller/tatil.JPG
Taşındı: ders_notlari.pdf -> Belgeler/ders_notlari_1.pdf
Taşındı: yedek.zip -> Arsivler/yedek.zip

İşlem tamam! Toplam 4 dosya düzenlendi.
```

**Düzenlemeyi Geri Alma (Seçenek 2):**
```text
1 - Klasörü Düzenle
2 - Düzenlemeyi Geri Al
Yapmak istediğiniz işlemi seçin (1 veya 2): 2
Klasör yolunu girin: "C:\Users\Baran\Downloads"
Geri alındı: Belgeler/ders_notlari.pdf -> ders_notlari.pdf
Geri alındı: Gorseller/tatil.JPG -> tatil.JPG

Geri alma tamamlandı! Toplam 2 dosya ana klasöre döndürüldü.
```
