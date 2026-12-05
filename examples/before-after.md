# Before / After (illustrative)

These are made-up but typical situations, written to show what each rule changes. They are not recorded benchmarks.

## Rule 1: is it needed?

Request: "Add a dark mode button."

- **Without the rules:** adds a theme library, a settings page, and a new storage layer.
- **With the rules:** sees the app already has color variables, adds one button that switches them. About 10 lines.

## Rule 3: match the size of the ask

Request: a 2-3 line change (the author's own experience).

- **Without the rules:** often comes back as 15-17 lines: extra helper functions, comments, and error handling nobody asked for.
- **With the rules:** about 3 lines. If more is really needed, it says why and waits for a yes.

## Rule 4: touch only what is needed

Request: "Put this button under the title."

- **Without the rules:** moves other buttons, renames things, reformats the file, and something that worked breaks.
- **With the rules:** adds the button there and touches nothing else.

Request: "Make the title bigger."

- **Without the rules:** rewrites the whole stylesheet "for consistency", and the menu spacing breaks.
- **With the rules:** changes the one font-size value.

## Rule 5: verify

Request: "Fix the save button."

- **Without the rules:** "Fixed! The save button now works."
- **With the rules:** "Fixed. I clicked Save, reloaded, and the data was still there. I could not test it on a phone; please try once."

---

# Önce / Sonra (örnek)

Uydurma ama tipik durumlar; kuralların neyi değiştirdiğini göstermek için. Ölçülmüş sonuç değildir.

- **Kural 1:** "Karanlık mod butonu ekle." → Kualsız: tema kütüphanesi + ayar sayfası. Kurallı: mevcut renk değişkenlerini değiştiren tek buton.
- **Kural 3:** 2-3 satırlık istek → Kualsız: çoğu zaman 15-17 satır (yardımcı fonksiyon, yorum, hata yakalama). Kurallı: yaklaşık 3 satır; fazlası gerekiyorsa nedenini söyler ve "evet" bekler. (Yazarın kendi gözlemi.)
- **Kural 4:** "Başlığı büyüt." → Kualsız: tüm stil dosyası baştan yazılır, menü bozulur. Kurallı: tek bir font-size değeri değişir.
- **Kural 5:** "Kaydet butonunu düzelt." → Kualsız: "Düzeldi!" Kurallı: "Düzeldi. Kaydet'e bastım, sayfayı yeniledim, veri duruyor. Telefonda deneyemedim, bir kez dene."

## Gerçek test / Real test (2026-12-05)

Not an illustration: a real run on the author's own browser game (single HTML file, ~1800 lines). Request: three tiny tweaks. / Gerçek bir çalıştırma: yazarın kendi tarayıcı oyunu (tek HTML dosyası, ~1800 satır), üç küçük istek.

- **Asked / İstenen:** (1) change the gold counter color, (2) add a small "v1.0" under the credit line on the menu, (3) widen the gap between tower cards a little.
- **Changed / Değişen:** 3 edits, 3 lines (two CSS values, one new HTML line). Nothing else touched: no moved blocks, no reformatting, no new library.
- **Not checked / Kontrol edilmedi:** the game was not opened and played after the edit, so the visual result is unverified.
- **Undo / Geri alma:** the previous version of the page is kept, so it can be restored in one step.
