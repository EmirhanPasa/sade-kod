# Before and After

The following examples illustrate the rules. The field observations below report separate past runs.

- **Rule 1.** For a dark mode button, reuse the existing color variables instead of adding a theme library.
- **Rule 2.** Before changing Save, check which handler the button calls. If the required destination is still unclear and changes the result, ask one short question.
- **Rule 3.** For an average of nonempty numeric input, a function definition and one return statement suffice in Python. Check the result first, then count the code lines. If the request explicitly requires a custom error for empty input, add the check and exercise that path.
- **Rule 4.** Put the button under the title. Preserve edits already in the file and undo only your insertion if it can be separated safely.
- **Rule 5.** Example report: “Save persisted after reload. A simulated write failure showed an error and preserved the last saved value. The phone check was not run.”

# Önce ve Sonra

Aşağıdaki örnekler kuralları açıklar. Saha gözlemleri geçmişteki ayrı çalıştırmaları anlatır.

- **Kural 1.** Karanlık mod düğmesi için tema kütüphanesi eklemek yerine mevcut renk değişkenlerini kullan.
- **Kural 2.** Kaydet düğmesini değiştirmeden önce düğmenin hangi işlevi çağırdığını incele. Hedef hâlâ belirsizse ve sonucu değiştiriyorsa tek kısa soru sor.
- **Kural 3.** Boş olmayan sayısal girdinin ortalaması için Python’da bir işlev tanımı ve bir dönüş satırı yeterli. Önce sonucu doğrula, sonra kod satırlarını say. Boş liste için özel hata açıkça isteniyorsa kontrolü ekle ve bu durumu dene.
- **Kural 4.** Düğmeyi başlığın altına koy. Dosyadaki mevcut düzenlemeleri koru. Güvenle ayrılabiliyorsa yalnız kendi eklemeni geri al.
- **Kural 5.** Örnek rapor: “Kaydettikten sonra sayfayı yeniledim ve veri duruyordu. Yazma hatasını simüle ettiğimde hata gösterildi ve önceki kayıt korundu. Telefon kontrolü çalıştırılmadı.”

The field observations retain their original scope. A saved copy provides a recovery option. Before restoring it, check whether newer edits would be lost and stop if they cannot be separated safely.

Saha gözlemleri özgün kapsamlarıyla korunmuştur. Saklanan kopya bir kurtarma seçeneğidir. Kopyayı geri yüklemeden önce daha yeni düzenlemelerin silinip silinmeyeceğini kontrol et. Güvenle ayrıştırılamıyorsa işlemi durdur.

## Saha gözlemi / Field observation (2026-12-05)

Not an illustration: a real run on the author's own browser game (single HTML file, ~1800 lines). Request: three tiny tweaks. / Gerçek bir çalıştırma: yazarın kendi tarayıcı oyunu (tek HTML dosyası, ~1800 satır), üç küçük istek.

- **Asked / İstenen:** (1) change the gold counter color, (2) add a small "v1.0" under the credit line on the menu, (3) widen the gap between tower cards a little.
- **Changed / Değişen:** 3 edits, 3 lines (two CSS values, one new HTML line). Nothing else touched: no moved blocks, no reformatting, no new library.
- **Not checked / Kontrol edilmedi:** the game was not opened and played after the edit, so the visual result is unverified.
- **Undo / Geri alma:** the previous version of the page is kept, so it can be restored in one step.

## Saha gözlemi 2 / Field observation 2 (2026-12-05): Karanlık Sığınak

A second real run, on a larger single-file game (~1.6 MB HTML/JS). Several small requests in one session, each handled with the five rules. / İkinci gerçek çalıştırma: daha büyük, tek dosyalık bir oyun (~1,6 MB). Aynı oturumda birkaç küçük istek, her biri beş kuralla yapıldı.

| Request / İstek | Changed / Değişen | Checked / Kontrol |
|---|---|---|
| Weapon attachments (magazine, scope, laser) / Silah ek parçaları | ~12 lines | headless run: buy, stats, save persists |
| Hidden stash on some maps / Haritalarda gizli depo | 4 lines | spawn rate ~50%, opens, loot drops |
| Climbing pose looked wrong / Merdiven pozu bozuktu | 2 small edits | 14 enemy types, both facings |
| Door drawn behind zombies / Kapı zombinin arkasında çiziliyordu | ~6 lines | barricade breaks, zombie passes through frame |

What the rules caught / Kuralların yakaladığı:
- **Rule 5:** first fix for the climbing pose went into the wrong code path (a different drawing routine than the boss actually used). Looking at the real result, not just "no error", showed it. / Merdiven pozu için ilk düzeltme yanlış çizim koduna gitmişti. Sadece "hata yok" demek yerine sonuca bakınca fark edildi.
- **Rule 4:** an optimization attempt (cheaper background draw) gave no speedup in measurement, so it was reverted instead of kept. / Bir optimizasyon denemesi ölçümde hız kazandırmadı, tutulmadı, geri alındı.
- **Rule 3:** each request stayed small; a new car section was outside the requested scope and was left for a separate decision. / Yeni araba bölümü istenen kapsamın dışındaydı ve ayrı bir karara bırakıldı.

Not checked / Kontrol edilmedi: real-phone play-through and frame rate (only a desktop headless browser was used). No comparison run without the rules, so this is an observation, not a benchmark. / Gerçek telefonda oynama ve kare hızı. Kurallar olmadan karşılaştırma yapılmadı: bu bir gözlem, ölçüm değil.

Undo / Geri alma: each step had a dated backup file next to the project and the publish history keeps every version. / Her adımın tarihli yedeği proje klasöründe, yayın geçmişi her sürümü tutuyor.
