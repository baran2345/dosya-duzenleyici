# dosya-duzenleyici
Dosyaları uzantılarına göre otomatik kategorize edip düzenleyen Python aracı.
# 📂 Otomatik Dosya Düzenleyici (File Organizer)

Karışık klasörlerdeki (özellikle `İndirilenler` / `Downloads`) dosyaları uzantılarına göre otomatik olarak analiz eden ve ilgili kategori klasörlerine taşıyan Python tabanlı bir komut satırı aracıdır.

## ✨ Özellikler

* **Otomatik Kategorizasyon:** Dosya uzantılarını büyük/küçük harf duyarlılığı olmadan algılar ve uygun klasörlere ayırır.
* **Veri Kaybı Koruması (Çakışma Önleme):** Hedef klasörde aynı isimde başka bir dosya varsa üzerine yazmaz; dosya adının sonuna `_1`, `_2` gibi sayaçlar ekleyerek güvenli şekilde taşır.
* **Klasör Koruması:** Hedef dizindeki mevcut alt klasörlere dokunmaz, yalnızca dosyaları işler.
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
