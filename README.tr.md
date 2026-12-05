# Sade Kod

Yapay zekanın yazdığı kodu küçük, basit ve çalışır tutan 5 kısa kural. Kod bilmeyip yapay zekayla bir şeyler üreten insanlar için.

**Fikir ve yapım: Emirhan Gülümser**

[English](README.md)

## Neden

Yapay zekaya bir şey yaptırınca genelde fazlasını ekler: gereksiz kütüphane, baştan yazılmış dosyalar, "belki lazım olur" özellikleri, ve test etmeden "bitti!". Kodu okuyamıyorsan bunu yakalayamazsın. Bu kurallar yapay zekaya bunu senin yerine yakalatır.

## 5 kural

1. **Önce sor: Gerçekten gerekli mi?** Olanı kullan. Mümkünse daha az kod.
2. **Önce düşün.** Tahminle ilerleme. Kontrol et ya da tek kısa soru sor. Sade anlat.
3. **Basit tut.** Fazladan kütüphane, katman, "ileride lazım olur" kodu yok. 3 satırlık istek, yaklaşık 3 satırlık değişiklik.
4. **Sadece gereken yere dokun.** Küçük değişiklik, küçük düzenleme. Habersiz baştan yazma yok. Silmeden ya da kütüphane eklemeden önce sor. "Şuraya koy" dersen sadece oraya koyar.
5. **Bitirmeden kontrol et.** Denenmeden "bitti" yok. Her işi dört satırla bitir: Değişen / Dene / Kontrol edilmedi / Geri al.

Tam metin: `skill/SKILL.tr.md`

## Kurulum

Aynı kurallar, her araç için bir dosya. Kullandığını kopyala.

| Araç | Ne kopyalanır | Nereye |
|---|---|---|
| Claude Code (skill) | `skill/SKILL.tr.md` (adını `SKILL.md` yap) | `~/.claude/skills/sade-kod/SKILL.md` |
| Claude Code (tek proje) | `CLAUDE.md` | projenin ana klasörü |
| Codex ve `AGENTS.md` okuyan araçlar | `AGENTS.md` | projenin ana klasörü |
| Cursor | `.cursor/rules/sade-kod.mdc` | projende aynı yol |

## Örnekler

[`examples/before-after.md`](examples/before-after.md)

## Durum

Yeni proje (Aralık 2026). Kod geçmişi olmayan, vardiyalı çalışan biri yazdı; yapay zekayla uygulama ve oyun yapıyor ve bu kurallara kendisi ihtiyaç duydu. Yıldız, kullanıcı ya da katkıcı iddiası yok. Geri bildirim ve PR'lar açık, özellikle kod bilmeyenlerden: hangi kural işe yaradı, hangisi yolunu kesti?

## Kaynak

Fikir ve yapım: Emirhan Gülümser. LLM ile kod yazarken sık görülen hatalara dair yaygın tavsiyelerden (önce düşün, basit kal, cerrah gibi değiştir) ve Andrej Karpathy'nin yaygınlaştırdığı fikirlerden esinlenildi.

## Lisans

MIT
