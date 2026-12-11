# DT71 Mini Digital Tweezers — gayriresmi firmware (1.15u1)

Miniware DT71 için **resmi olmayan** bir firmware yamasıdır. Kaynak kodu olmadığından orijinal APP 1.15
binary'si üzerine küçük yamalar uygulanır. Miniware ile ilgisi yoktur; kullanım riski size aittir.

> **Unofficial** patch for the Miniware DT71 tweezers (based on stock APP 1.15). Startup in voltage mode and a
> full-screen short-circuit indicator in resistance mode. Not affiliated with Miniware. Use at your own risk.

## Özellikler

| Sürüm | Değişiklik |
|------|-----------|
| **1.15u1** ✅ test edildi | Açılışta **Vx (voltaj)** modu (orijinal: Rx) |
|        | Rx modunda **R < 16 Ω** → ekran ters renk, üstte `KISA DEVRE!`, altta ohm değeri (dikeyde ortalı) |
|        | Açılış ekranında `DT71 1.15u1` yazar (orijinalden ayırt etmek için) |

Buzzer donanımı olmadığı için kısa devre uyarısı görseldir.

## Yükleme (DFU)

Dosya: [`DT71APP115_KisaDevre/DT71APP115K.hex`](DT71APP115_KisaDevre/DT71APP115K.hex)

1. Cihazı DFU modunda bilgisayara bağlayın (USB sürücü olarak görünür, içinde `CAL.INI` vardır).
2. `.hex` dosyasını sürücüye kopyalayın. Sonuç `.RDY` ise başarılı, `.ERR` ise başarısızdır.
3. `.ERR` olursa `.ERR` dosyasını silip **aynı dosyayı tekrar kopyalayın** (ilk deneme sık sık hata veriyor).
4. **Bir DFU oturumunda yalnızca tek dosya yükleyin.** Başka bir dosya denemek için cihazı çıkarıp tekrar DFU'ya alın.

macOS'ta Finder yerine Terminal kullanın:

```bash
cp -X DT71APP115K.hex /Volumes/<DFU_SÜRÜCÜSÜ>/DT71U1.HEX
```

**Geri dönüş:** orijinal [`DT71APP115/DT71APP115.hex`](DT71APP115/DT71APP115.hex) dosyasını aynı şekilde yükleyin.
`CAL.INI` (kalibrasyon) bu işlemlerden etkilenmez, yine de önce bir kopyasını alın.

## Bilinen durumlar

- Cımbız uçları birbirine kapatıldığında (araya tel sıkıştırılsa bile) cihaz `- - -` gösterir. Bu orijinal
  firmware'de de aynıdır ve donanım/ölçüm devresi kaynaklıdır; kısa devre ekranı açık uçlar arasındaki
  bağlantıda (kablo, devre üzerinde ölçüm) çalışır.

## Geliştirme

Yamaların nasıl üretildiği ve firmware iç yapısı: [`tools/README.md`](tools/README.md),
[`DT71_Firmware_Istekler_ve_Arastirma.md`](DT71_Firmware_Istekler_ve_Arastirma.md).
Yeni bir sürüm çıkarırken `tools/build.py` içindeki `VERSION` değerini artırın (`1.15u2` …, en fazla 11 karakter).
DFU, `0x0801DB20` adresini aşan imajları reddeder; `build.py` bunu kontrol eder.

## Lisans

Bu repodaki özgün çalışma (araçlar, stub, belgeler, yamalar) [MIT](LICENSE) lisanslıdır.
Miniware'e ait orijinal firmware, kalibrasyon araçları ve kılavuzlar bu lisansa dahil değildir; ayrıntılar
[`LICENSE`](LICENSE) dosyasındaki *Scope* bölümünde.
