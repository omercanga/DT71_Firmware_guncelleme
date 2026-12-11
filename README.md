# DT71 Mini Digital Tweezers — gayriresmi firmware / unofficial firmware (1.15u1)

## Türkçe

Miniware DT71 için **resmi olmayan** bir firmware yamasıdır. Kaynak kodu olmadığından orijinal APP 1.15
binary'si üzerine küçük yamalar uygulanır. Miniware ile ilgisi yoktur; kullanım riski size aittir.

> ⬇️ **İndir / Download: [son sürüm / latest release](https://github.com/omercanga/DT71_Firmware_guncelleme/releases/latest)**
>
> 🇬🇧 **English version: [see below](#english)**

## Özellikler

| Sürüm | Değişiklik |
|------|-----------|
| **1.15u1** ✅ test edildi | Açılışta **Vx (voltaj)** modu (orijinal: Rx) |
|        | Rx modunda **R < 16 Ω** → ekran ters renk, üstte `KISA DEVRE!`, altta ohm değeri (dikeyde ortalı) |
|        | Açılış ekranında `DT71 1.15u1` yazar (orijinalden ayırt etmek için) |

Buzzer donanımı olmadığı için kısa devre uyarısı görseldir.

## Yükleme (DFU)

Dosya: [Releases](https://github.com/omercanga/DT71_Firmware_guncelleme/releases/latest) sayfasındaki `DT71_APP115_<sürüm>.hex` (repoda: [`DT71APP115_KisaDevre/DT71APP115K.hex`](DT71APP115_KisaDevre/DT71APP115K.hex))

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

---

## English

An **unofficial** firmware patch for the Miniware DT71 Mini Digital Tweezers. No source code is available, so
small patches are applied directly to the stock APP 1.15 binary. Not affiliated with Miniware. **Use at your own
risk.**

### Features

| Version | Change |
|---------|--------|
| **1.15u1** ✅ tested | Starts in **Vx (voltage)** mode at power-on (stock: Rx) |
|        | In Rx mode, **R < 16 Ω** → inverted display, `KISA DEVRE!` ("short circuit") on the top line, the resistance value below (vertically centered) |
|        | Boot screen shows `DT71 1.15u1` so you can tell it apart from the stock firmware |

The DT71 has no buzzer, so the short-circuit indicator is visual only.

### Flashing (DFU)

File: `DT71_APP115_<version>.hex` from [Releases](https://github.com/omercanga/DT71_Firmware_guncelleme/releases/latest) (in the repository: [`DT71APP115_KisaDevre/DT71APP115K.hex`](DT71APP115_KisaDevre/DT71APP115K.hex))

1. Connect the DT71 in DFU mode (it shows up as a USB drive containing `CAL.INI`).
2. Copy the `.hex` file to the drive. `.RDY` = success, `.ERR` = failure.
3. On `.ERR`, delete the `.ERR` file and **copy the same file again** (the first attempt often fails).
4. **Flash only one file per DFU session.** To flash another file, unplug and enter DFU mode again;
   later files in the same session may report `.RDY` without actually being written.

On macOS use Terminal instead of Finder:

```bash
cp -X DT71APP115K.hex /Volumes/<DFU_DRIVE>/DT71U1.HEX
```

**Revert:** flash the stock [`DT71APP115/DT71APP115.hex`](DT71APP115/DT71APP115.hex) the same way.
`CAL.INI` (calibration) is not affected, but back it up first anyway.

### Known behaviour

- When the tweezer tips are closed (even with a wire clamped between them) the device shows `- - -`. This is the
  same on the stock firmware and comes from the hardware / measurement circuit; the short-circuit screen works when
  the open tips are bridged (wire, in-circuit measurement).

### Development

How the patches are built and notes on the firmware internals: [`tools/README.md`](tools/README.md),
[`DT71_Firmware_Istekler_ve_Arastirma.md`](DT71_Firmware_Istekler_ve_Arastirma.md) (Turkish).
For a new release bump `VERSION` in `tools/build.py` (`1.15u2` …, max. 11 characters).
The DFU rejects images extending past `0x0801DB20`; `build.py` checks this.

### License

The original work in this repository (tools, stub, documentation, patches) is [MIT](LICENSE) licensed.
Miniware's original firmware, calibration tools and manuals are not covered; see the *Scope* section in
[`LICENSE`](LICENSE).
