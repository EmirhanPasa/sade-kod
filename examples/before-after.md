# Before / After (illustrative)

These are made-up but typical situations, written to show what each rule changes. They are not recorded benchmarks.

## Rule 1: is it needed?

Request: "Add a dark mode button."

- **Without the rules:** adds a theme library, a settings page, and a new storage layer.
- **With the rules:** sees the app already has color variables, adds one button that switches them. About 10 lines.

## Rule 4: touch only what is needed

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
- **Kural 4:** "Başlığı büyüt." → Kualsız: tüm stil dosyası baştan yazılır, menü bozulur. Kurallı: tek bir font-size değeri değişir.
- **Kural 5:** "Kaydet butonunu düzelt." → Kualsız: "Düzeldi!" Kurallı: "Düzeldi. Kaydet'e bastım, sayfayı yeniledim, veri duruyor. Telefonda deneyemedim, bir kez dene."
