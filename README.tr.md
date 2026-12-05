# Sade Kod

Yapay zekanın yazdığı kodu küçük, basit ve çalışır tutan 5 kısa kural. Kod bilmeyip yapay zekayla bir şeyler üreten insanlar için.

**Fikir ve yapım: Emirhan Gülümser**

[English](README.md)

## Neden

Yapay zekaya bir şey yaptırınca genelde fazlasını ekler: gereksiz kütüphane, baştan yazılmış dosyalar, "belki lazım olur" özellikleri, ve test etmeden "bitti!". Kodu okuyamıyorsan bunu yakalayamazsın. Bu kurallar yapay zekaya bunu senin yerine yakalatır.

## 5 kural

1. **Önce sor: Gerçekten gerekli mi?** Çalışanı yeniden kullan ve isteği karşılayan en küçük değişikliği yap.
2. **Önce düşün.** İlgili davranışı kontrol et, sonucu etkileyen belirsizlik için tek kısa soru sor ve araç izinlerine uy.
3. **Basit tut.** Küçük isteğe küçük değişiklik yap. Gereksiz yardımcı işlev, katman veya bağımlılık ekleme. Davranış sözleşmesi, doğruluk, güvenlik, veri bütünlüğü veya doğru sonuç bildirimi gerektiriyorsa hata yönetimi ekle.
4. **Sadece gereken yere dokun.** Mevcut düzenlemeleri koru. Yetkilendirilmiş ve geri alınabilir değişikliklerde ilerle. Gerektiğinde yıkıcı işlem, önemli kapsam değişikliği veya yeni kütüphane için onay al.
5. **Bitirmeden kontrol et.** İstenen davranışı ve bozulabilecek en yakın mevcut davranışı doğrula. Değişiklikleri Değişen / Dene / Kontrol edilmedi / Geri al satırlarıyla raporla.

Tam metin: `skill/SKILL.tr.md`

## Kurulum

- **Otomatik skill.** Claude Code, kurulu skill’i kod değiştirme isteğine göre seçebilir. Tetiklenme ajanın kararına bağlıdır.
- **Manuel çağrı.** Claude Code’da belirli bir kod değişikliğinde kuralları yüklemek için `/sade-kod` komutunu kullan.
- **Proje kuralları.** Kod işlerinde sürekli proje talimatı istiyorsan aşağıdaki `CLAUDE.md`, `AGENTS.md` veya Cursor yolunu seç. Claude Code denetiminde sürekli proje kuralının sadelik ve raporlamaya etkisi skill çağrısına göre daha zayıf ve tutarsızdı.

Her ajan için tek kurulum yöntemi seç. Hedef dosyada mevcut talimatlar varsa onları koru ve beş kuralı bir Sade Kod başlığı altında ekle. Sade Kod bölümü zaten varsa yalnız o bölümü güncelle. Cursor’da mevcut kuralın YAML başlığını koru ve yalnız Sade Kod bölümünü güncelle. Skill için tek dil seç ve tek YAML başlığı kullan.

Örneğin `AGENTS.md` dosyanda derleme ve test komutları varsa bu talimatları yerinde bırak ve Sade Kod bölümünü altlarına ekle.

| Araç | Ne kopyalanır | Nereye |
|---|---|---|
| Claude Code (skill) | `skill/SKILL.tr.md` dosyasını `SKILL.md` adıyla ve `skill/references/` klasörüyle birlikte kopyala | `~/.claude/skills/sade-kod/` |
| Claude Code (tek proje) | `CLAUDE.md` | projenin ana klasörü |
| Codex ve `AGENTS.md` okuyan araçlar | `AGENTS.md` | projenin ana klasörü |
| Cursor | `.cursor/rules/sade-kod.mdc` | projende aynı yol |

## Örnekler

[`skill/references/before-after.md`](skill/references/before-after.md)

Güvendiğin bir Python adayını yalıtılmış bir ortamda değerlendirmek için `python examples/test_simplicity.py average aday.py` çalıştır. Senaryolar `average`, `average-empty`, `divide` ve `divide-zero`. Betik aday kodunu çalıştırır, davranış sözleşmesini kontrol eder ve geçen adayın kod satırlarını sayar.

## Durum

Yeni proje (Aralık 2026). Kod geçmişi olmayan, vardiyalı çalışan biri yazdı; yapay zekayla uygulama ve oyun yapıyor ve bu kurallara kendisi ihtiyaç duydu. Yıldız, kullanıcı ya da katkıcı iddiası yok. Geri bildirim ve PR'lar açık, özellikle kod bilmeyenlerden: hangi kural işe yaradı, hangisi yolunu kesti?

## Kaynak

Fikir ve yapım: Emirhan Gülümser. LLM ile kod yazarken sık görülen hatalara dair yaygın tavsiyelerden (önce düşün, basit kal, cerrah gibi değiştir) ve Andrej Karpathy'nin yaygınlaştırdığı fikirlerden esinlenildi.

## Lisans

Community sürümü ücretsizdir ve [MIT lisansı](LICENSE) ile açık kaynak olarak dağıtılır.
