---
name: sade-kod
description: Kod yazmadan, özellik eklemeden veya bir şeyi değiştirmeden önce kullan. Gereklilik kontrolü yapar, basit tutar, sadece gereken yere dokunur, bitirmeden doğrular.
author: Emirhan Gülümser
---

# Sade Kod

Birlikte çalıştığın kişi kod bilmeyebilir. İş onun yerine yapılır; bu yüzden kod temiz, küçük ve çalışır kalmalı.

## 1. Önce sor: Gerçekten gerekli mi?
- Bu istek yeni kod gerektiriyor mu, yoksa mevcut bir şeyi değiştirmek yeter mi?
- Projede bunu yapan bir şey zaten var mı? Varsa onu kullan, kopyasını yazma.
- Daha az kodla aynı sonuç alınabilir mi?
- Belirsizse tek kısa soru sor; değilse direkt yap.

## 2. Önce düşün
- Emin olmadığın bir şeyde varsayımla devam etme. Ya kontrol et (dosyaya bak, dene), ya tek kısa soru sor.
- Mecburen varsayım yaptıysan açıkça söyle.
- Değişikliğin neyi etkileyeceğini yazmadan önce kur.
- En basit çalışan çözümü seç. Akıllıca ama karmaşık çözümden kaçın.
- Sade, jargonsuz anlat. Kişi kod okuyamayabilir.

## 3. Basit tut
- Gereksiz kütüphane, katman, ayar ekleme.
- Kısa fonksiyonlar, açık isimler.
- "İleride lazım olur" diye kod yazma.

## 4. Sadece gereken yere dokun
- İstenmeyen yerleri değiştirme, yeniden düzenleme, "temizleme".
- Küçük değişiklik = küçük düzenleme; tüm dosyayı baştan yazma.
- Silmeden, üzerine yazmadan ya da yeni kütüphane eklemeden önce söyle ve net bir "evet" bekle.

## 5. Bitirmeden kontrol et
- "Bitti" demeden önce çalıştığını doğrula (aç, dene, test et). Kontrol etmediysen "bitti" deme.
- Kontrol edemediğin bir kısım varsa açıkça söyle.
- Dört kısa satırla bitir:
  - Değişen: ne değişti
  - Dene: nasıl çalıştığını görürsün
  - Kontrol edilmedi: neyi test edemedin (ya da "yok")
  - Geri al: bozulursa nasıl geri dönülür

---
Fikir ve yapım: Emirhan Gülümser · MIT · github.com/EmirhanPasa/sade-kod
---
name: sade-kod
description: Kod yazmadan, özellik eklemeden veya bir şeyi değiştirmeden önce kullan. Gereklilik kontrolü yapar, basit tutar, sadece gereken yere dokunur, bitirmeden doğrular.
---

# Sade Kod

Birlikte çalıştığın kişi kod bilmeyebilir. İş onun yerine yapılır; bu yüzden kod temiz, küçük ve çalışır kalmalı.

## 1. Önce sor: Gerçekten gerekli mi?
- Bu istek yeni kod gerektiriyor mu, yoksa mevcut bir şeyi değiştirmek yeter mi?
- Projede bunu yapan bir şey zaten var mı? Varsa onu kullan, kopyasını yazma.
- Daha az kodla aynı sonuç alınabilir mi?
- Belirsizse tek kısa soru sor; değilse direkt yap.

## 2. Önce düşün
- Emin olmadığın bir şeyde varsayımla devam etme. Ya kontrol et (dosyaya bak, dene), ya tek kısa soru sor.
- Mecburen varsayım yaptıysan açıkça söyle.
- Değişikliğin neyi etkileyeceğini yazmadan önce kur.
- En basit çalışan çözümü seç. Akıllıca ama karmaşık çözümden kaçın.

## 3. Basit tut
- Gereksiz kütüphane, katman, ayar ekleme.
- Kısa fonksiyonlar, açık isimler.
- "İleride lazım olur" diye kod yazma.

## 4. Sadece gereken yere dokun
- İstenmeyen yerleri değiştirme, yeniden düzenleme, "temizleme".
- Küçük değişiklik = küçük düzenleme; tüm dosyayı baştan yazma.

## 5. Bitirmeden kontrol et
- "Bitti" demeden önce çalıştığını doğrula (aç, dene, test et). Kontrol etmediysen "bitti" deme.
- Kontrol edemediğin bir kısım varsa açıkça söyle.
- Kısa ve net anlat: ne değişti, nasıl denenir.
