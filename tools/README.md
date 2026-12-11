# Patch araçları / Patch tools

*English: requirements are Python 3, `pip install capstone` (disassembly only) and Apple clang / LLVM (Thumb-2 assembler). Build with the commands below; `build.py` applies all patches to the stock APP 1.15 image, verifies the original bytes and the DFU size limit, and writes the `.hex`/`.bin`.*

Gereksinim: Python 3, `pip install capstone` (yalnızca disassembly için), Apple clang / LLVM (Thumb-2 assembler).

```bash
cd tools
clang --target=thumbv7em-none-eabi -mfloat-abi=hard -c stub.s -o stub.o
python3 build.py .. ../DT71APP115_KisaDevre      # DT71APP115K.hex / .bin üretir
python3 fwdis.py ../DT71APP115_KisaDevre/DT71APP115K.bin dis 0801daa0 0801dafc   # kontrol
```

- `fwdis.py`  – Thumb disassembly (`dis <başlangıç> <bitiş>`) ve literal referans arama (`refs <adres>`)
- `annot.py`  – disassembly çıktısında PC-relatif `ldr` literal değerlerini/stringlerini gösterir
- `hexpatch.py` – Intel HEX okuma/yazma, kayıt checksum'ları
- `stub.s`    – kısa devre uyarısı kodu (0x0801DAA0'a yerleşir)
- `build.py`  – orijinal APP115 + tüm patch'leri uygular, hex/bin üretir (orijinal baytları assert ile doğrular)
