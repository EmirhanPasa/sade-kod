# Sade Kod

Yapay zekanın yazdığı kodu küçük, basit ve çalışır tutan 5 kısa kural (yaklaşık 4,2 KB). Kod bilmeyip yapay zekayla bir şeyler üreten insanlar için.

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

### Hızlı kurulum (yaklaşık 10 saniye)

Bunları terminalde çalıştır. Yalnız skill kopyalanır, başka bir şey değişmez. Hedef klasör zaten varsa önce kenara al.

**macOS / Linux**

```bash
git clone https://github.com/EmirhanPasa/sade-kod && cd sade-kod
# Claude Code
mkdir -p ~/.claude/skills/sade-kod && cp -r skill/SKILL.md skill/references ~/.claude/skills/sade-kod/
# Codex
mkdir -p ~/.agents/skills/sade-kod && cp -r skill/SKILL.md skill/references ~/.agents/skills/sade-kod/
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/EmirhanPasa/sade-kod; cd sade-kod
# Claude Code
$d = "$env:USERPROFILE\.claude\skills\sade-kod"; New-Item -ItemType Directory -Force $d | Out-Null
Copy-Item skill\SKILL.md, skill\references -Destination $d -Recurse -Force
# Codex
$d = "$env:USERPROFILE\.agents\skills\sade-kod"; New-Item -ItemType Directory -Force $d | Out-Null
Copy-Item skill\SKILL.md, skill\references -Destination $d -Recurse -Force
```

Bu komutlar İngilizce skill'i kurar. Türkçe skill için `skill/SKILL.tr.md` dosyasını `SKILL.md` adıyla kopyala.

**Cursor:** `.cursor/rules/sade-kod.mdc` dosyasını projende aynı yola kopyala.

## Örnekler

[`skill/references/before-after.md`](skill/references/before-after.md)

Güvendiğin bir Python adayını yalıtılmış bir ortamda değerlendirmek için `python examples/test_simplicity.py average aday.py` çalıştır. Senaryolar `average`, `average-empty`, `divide` ve `divide-zero`. Betik aday kodunu çalıştırır, davranış sözleşmesini kontrol eder ve geçen adayın kod satırlarını sayar.

## Saha kanıtı

Yazarın kendi tarayıcı oyunlarında gerçek çalıştırmalar. Ölçüm değil, gözlem. Tam notlar [`skill/references/before-after.md`](skill/references/before-after.md) dosyasında.

*Karanlık Sığınak* (tek dosyalık HTML/JS oyun, yaklaşık 1,6 MB), aynı oturumda birkaç küçük istek:

| İstek | Değişen | Kontrol |
|---|---|---|
| Silah ek parçaları (şarjör, dürbün, lazer) | ~12 satır | başsız çalıştırma: satın alma, istatistik, kayıt kalıcı |
| Bazı haritalarda gizli depo | 4 satır | çıkma oranı ~%50, açılıyor, ganimet düşüyor |
| Merdiven pozu bozuktu | 2 küçük düzenleme | 14 düşman türü, iki yön |
| Kapı zombinin arkasında çiziliyordu | ~6 satır | barikat kırılıyor, zombi kareden geçiyor |

Kuralların yakaladığı:
- **Kural 5:** merdiven pozu için ilk düzeltme yanlış kod yoluna gitmişti. Sadece "hata yok" demek yerine gerçek sonuca bakınca fark edildi.
- **Kural 4:** bir optimizasyon ölçümde hız kazandırmadı, tutulmadı, geri alındı.
- **Kural 3:** yeni araba bölümü isteğin dışındaydı ve ayrı bir karara bırakıldı.

Kontrol edilmedi: gerçek telefonda oynama ve kare hızı. Kurallar olmadan karşılaştırma yapılmadı, yani bu bir gözlem, ölçüm değil.

## Durum

Yeni proje (Aralık 2026). Kod geçmişi olmayan, vardiyalı çalışan biri yazdı; yapay zekayla uygulama ve oyun yapıyor ve bu kurallara kendisi ihtiyaç duydu. Yıldız, kullanıcı ya da katkıcı iddiası yok. Geri bildirim ve PR'lar açık, özellikle kod bilmeyenlerden: hangi kural işe yaradı, hangisi yolunu kesti?

## Kaynak

Fikir ve yapım: Emirhan Gülümser. LLM ile kod yazarken sık görülen hatalara dair yaygın tavsiyelerden (önce düşün, basit kal, cerrah gibi değiştir) ve Andrej Karpathy'nin yaygınlaştırdığı fikirlerden esinlenildi.

## Lisans

Community sürümü ücretsizdir ve [MIT lisansı](LICENSE) ile açık kaynak olarak dağıtılır.
